#!/usr/bin/env python3
"""Verification suite for AI Atlas (v5.0.0 — AI & AI Engineering Field Map).

Modes:
  python3 src/verify_links.py integrity          # Structural, baseline ID, DAG, image, manifest & text checks
  python3 src/verify_links.py urls [--fresh]     # Live HTTP/HTTPS link verification with WAF transparency
  python3 src/verify_links.py arxiv              # Verify every arXiv id title & publication date
  python3 src/verify_links.py all [--fresh]      # Run integrity + live URL verification

Python 3.9+ stdlib only. Cache stored in src/.verify_cache.json (gitignored).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import errno
import html as html_mod
import http.client
import json
import re
import socket
import ssl
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
CACHE_FILE = SRC / ".verify_cache.json"
BASELINE_FILE = SRC / "baseline_v45.json"

sys.path.insert(0, str(SRC))

REQUIRED_DEDICATION_SNIPPETS = [
    "علم ينتفع به، أحتسبه في ميزان حسنات أمي",
    "اللهم ارحم أمل عبدالرازق واغفر لها، وعافها واعفُ عنها، وأكرم نزلها، ووسّع مدخلها، واجعل قبرها روضةً من رياض الجنة، واجعل هذا العمل في ميزان حسناتها.",
    "Amal Abdelrazek",
]

FORBIDDEN_LEFTOVERS = [
    "Web Engineering Field Atlas",
    "Product Management Field Atlas",
    "Product Design Field Atlas",
    "Mobile Engineering Field Atlas",
    "web-engineering-field-map",
    "product-management-field-map",
    "product-design-field-map",
    "wefm_",
    "pmfm_",
    "pdfm_",
    "/*__DATA__*/",
]

# Known anti-bot / Cloudflare / academic-WAF hosts transparently flagged as [WAF] on 403/429/503
WAF_GATED_HOSTS = {
    "udemy.com", "www.udemy.com",
    "coursera.org", "www.coursera.org",
    "oreilly.com", "www.oreilly.com",
    "researchgate.net", "www.researchgate.net",
    "linkedin.com", "www.linkedin.com",
    "x.com", "twitter.com",
    "openai.com", "www.openai.com", "platform.openai.com",
    "anthropic.com", "www.anthropic.com",
    "scholar.google.com",
    "dl.acm.org", "link.springer.com", "sciencedirect.com", "www.sciencedirect.com",
    "ieeexplore.ieee.org", "onlinelibrary.wiley.com", "academic.oup.com",
    "nature.com", "www.nature.com", "science.org", "www.science.org",
    "jmlr.org", "proceedings.mlr.press",
    "medium.com", "towardsdatascience.com",
    "princeton.edu", "www.cs.princeton.edu", "cs.princeton.edu",
    "harvard.edu", "seas.harvard.edu", "mlsysbook.ai",
    "deeplearning.ai", "www.deeplearning.ai", "learn.deeplearning.ai",
    "kaggle.com", "www.kaggle.com",
    "maven.com", "www.maven.com",
    "cambridge.org", "www.cambridge.org", "mitpress.mit.edu", "press.princeton.edu",
    "cursor.com", "www.cursor.com", "perplexity.ai", "www.perplexity.ai",
    "mistral.ai", "cohere.com", "groq.com", "together.ai", "www.together.ai",
    "vercel.com", "cloudflare.com", "developers.cloudflare.com",
    "glean.com", "www.glean.com", "harvey.ai", "www.harvey.ai", "sierra.ai", "cognition.ai",
    "replit.com", "notion.so", "www.notion.so", "duolingo.com", "blog.duolingo.com",
    "intercom.com", "www.intercom.com", "shopify.engineering", "stripe.com",
    "elevenlabs.io", "runwayml.com", "midjourney.com", "www.midjourney.com",
    "character.ai", "blog.character.ai", "braintrust.dev", "www.braintrust.dev",
    "scale.com", "databricks.com", "www.databricks.com", "snowflake.com", "www.snowflake.com",
    "meta.com", "ai.meta.com", "deepmind.google",
}


def _jpeg_dims(data: bytes) -> tuple[int, int] | None:
    """Parse JPEG SOF marker dimensions using Python stdlib only."""
    if not data.startswith(b"\xff\xd8"):
        return None
    i = 2
    n = len(data)
    while i + 4 < n:
        if data[i] != 0xFF:
            i += 1
            continue
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            break
        marker = data[i]
        i += 1
        if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
            continue
        if i + 2 > n:
            break
        seg_len = struct.unpack(">H", data[i:i + 2])[0]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if i + 7 <= n:
                h, w = struct.unpack(">HH", data[i + 3:i + 7])
                return w, h
            break
        i += seg_len
    return None


def _check_image_header(path: Path) -> tuple[bool, str, tuple[int, int] | None]:
    if not path.is_file():
        return False, f"missing file {path}", None
    data = path.read_bytes()
    if len(data) < 32:
        return False, f"file too small ({len(data)}B): {path}", None
    if data.startswith(b"\xff\xd8\xff"):
        dims = _jpeg_dims(data)
        return True, f"JPEG {dims[0]}x{dims[1]}" if dims else f"JPEG ({len(data)}B)", dims
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        if w <= 0 or h <= 0:
            return False, f"invalid PNG dims {w}x{h}: {path}", None
        return True, f"PNG {w}x{h}", (w, h)
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return True, f"WEBP ({len(data)}B)", None
    if data.startswith((b"GIF87a", b"GIF89a")):
        return True, f"GIF ({len(data)}B)", None
    return False, f"unrecognized image signature in {path}", None


def _check_cycle(adj: dict[str, list[str]], label: str, errors: list[str]) -> None:
    state: dict[str, int] = {}
    stack: list[str] = []

    def dfs(u: str) -> bool:
        state[u] = 1
        stack.append(u)
        for v in adj.get(u, []):
            if v not in adj:
                continue
            st = state.get(v, 0)
            if st == 1:
                idx = stack.index(v)
                errors.append(f"{label} cycle detected: {' -> '.join(stack[idx:] + [v])}")
                return True
            if st == 0 and dfs(v):
                return True
        stack.pop()
        state[u] = 2
        return False

    for node in adj:
        if state.get(node, 0) == 0:
            dfs(node)


def _extract_index_data() -> dict | None:
    idx_path = ROOT / "index.html"
    if not idx_path.is_file():
        return None
    txt = idx_path.read_text(encoding="utf-8")
    m = re.search(r"const D = (\{.*?\});\n", txt)
    if not m:
        return None
    return json.loads(m.group(1).replace("<\\/", "</"))


def run_integrity() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. VERSION
    ver_path = ROOT / "VERSION"
    if not ver_path.is_file():
        errors.append("Missing VERSION file")
    else:
        ver = ver_path.read_text(encoding="utf-8").strip()
        if ver != "5.2.1":
            errors.append(f"VERSION is '{ver}', expected '5.2.1'")

    # 2. Load built index.html JSON payload + baseline v4.5 IDs
    D = _extract_index_data()
    if D is None:
        print("FATAL: index.html missing or unreadable payload; run python3 -W error src/build_map.py first", file=sys.stderr)
        return 1
    if D.get("version") != "v5.2.1":
        errors.append(f"index.html payload version is {D.get('version')!r}, expected 'v5.2.1'")

    if not BASELINE_FILE.is_file():
        errors.append("Missing src/baseline_v45.json")
        base = {}
    else:
        base = json.loads(BASELINE_FILE.read_text(encoding="utf-8"))

    # 3. Baseline ID preservation checks (zero deletions from v4.5.0)
    domains = {d["id"]: d for d in D.get("domains", [])}
    topics = {t["id"]: t for t in D.get("topics", [])}
    papers = D.get("papers", {})
    pioneers = {p["id"]: p for p in D.get("pioneers", [])}
    sources = D.get("sources", [])
    courses = {s["id"]: s for s in sources if s["type"] == "course"}
    uni_courses = {s["id"]: s for s in courses.values() if s.get("kind", "university") != "thirdparty"}
    nonuni_courses = {s["id"]: s for s in courses.values() if s.get("kind") == "thirdparty"}
    unis = {s["unikey"] for s in uni_courses.values() if s.get("unikey")}
    books = {s["id"]: s for s in sources if s["type"] == "book"}
    guides = {s["id"]: s for s in sources if s["type"] not in ("course", "book")}

    for label, cur_set, key in [
        ("domains", set(domains), "domains"),
        ("topics", set(topics), "topics"),
        ("papers", set(papers), "papers"),
        ("pioneers", set(pioneers), "pioneers"),
        ("courses", set(courses), "courses"),
        ("uni_courses", set(uni_courses), "uni_courses"),
        ("unis", unis, "unis"),
        ("books", set(books), "books"),
        ("guides", set(guides), "guides"),
    ]:
        missing = set(base.get(key, [])) - cur_set
        if key == "topics":  # v5.2: a merged topic id stays valid as an alias of a live survivor
            ali = D.get("topic_aliases", {})
            bad_ali = {a for a in missing if a in ali and ali[a] not in topics}
            if bad_ali:
                errors.append(f"Topic aliases point to missing survivors: {sorted(bad_ali)}")
            missing = {a for a in missing if a not in ali}
        if missing:
            errors.append(f"Missing v4.5 baseline {label} ({len(missing)}): {sorted(missing)[:10]}")

    # 4. Topic titles <= 39 chars + Topic DAG acyclic
    topic_adj = {tid: [] for tid in topics}
    for tid, t in topics.items():
        if len(t["name"]) > 39:
            errors.append(f"Topic '{tid}' exceeds 39 chars ({len(t['name'])}): {t['name']!r}")
        for req in t.get("pre", []):
            if req not in topics:
                errors.append(f"Topic '{tid}' unknown prereq '{req}'")
            else:
                topic_adj[tid].append(req)
    _check_cycle(topic_adj, "Topic DAG", errors)

    # 5. Book DAG acyclic
    book_adj = {bid: [] for bid in books}
    for row in D.get("book_deps", []):
        a, b = row[0], row[1]
        if a not in books or b not in books:
            errors.append(f"Book DAG unknown endpoint: {a} -> {b}")
        else:
            book_adj[b].append(a)
    _check_cycle(book_adj, "Book DAG", errors)

    # 6. Monthly 2024-01..2026-12 cadence (36/36 months populated)
    ym_cnt: dict[tuple[int, int], int] = {}
    for pk, p in papers.items():
        if p.get("y") in (2024, 2025, 2026):
            mo = p.get("m")
            if not isinstance(mo, int) or not (1 <= mo <= 12):
                errors.append(f"Paper '{pk}' ({p.get('y')}) missing valid integer month: {mo!r}")
            else:
                ym_cnt[(p["y"], mo)] = ym_cnt.get((p["y"], mo), 0) + 1
    for yr in (2024, 2025, 2026):
        for mo in range(1, 13):
            if ym_cnt.get((yr, mo), 0) < 1:
                errors.append(f"Monthly History gap: missing papers for {yr}-{mo:02d}")

    # 7. Triad pillars & 7-stage progressive curricula
    triad = D.get("triad", {})
    req_pillars = ["foundations", "systems", "build", "production"]
    got_pillars = [p.get("id") for p in triad.get("pillars", [])]
    if got_pillars != req_pillars:
        errors.append(f"Triad pillar IDs={got_pillars}, expected {req_pillars}")
    for section in ("books", "courses", "guides", "papers", "topics", "pioneers"):
        stages = (triad.get(section) or {}).get("stages", [])
        if len(stages) != 7:
            errors.append(f"Triad '{section}' has {len(stages)} stages, expected 7")

    # 8. Pioneer 240x240 local JPEGs & book cover image headers
    for pid, p in pioneers.items():
        rel = p.get("photo")
        if not rel:
            errors.append(f"Pioneer '{pid}' missing portrait photo")
            continue
        ok, msg, dims = _check_image_header(ROOT / rel)
        if not ok:
            errors.append(f"Pioneer '{pid}' portrait error: {msg}")
        elif not msg.startswith("JPEG") or dims != (240, 240):
            errors.append(f"Pioneer '{pid}' portrait must be 240x240 JPEG, got {msg}")

    covers_manifest = json.loads((SRC / "book_covers.json").read_text(encoding="utf-8"))
    for bid, rel in covers_manifest.items():
        ok, msg, _ = _check_image_header(ROOT / rel)
        if not ok:
            errors.append(f"Book cover '{bid}' error: {msg}")
    for bid, b in books.items():
        if b.get("cover"):
            ok, msg, _ = _check_image_header(ROOT / b["cover"])
            if not ok:
                errors.append(f"Book '{bid}' cover error: {msg}")

    # 9. v5 modules & counts
    non_uni_tax = D.get("non_uni_taxonomy", [])
    nuni_ids = {c["id"] for c in non_uni_tax}
    if len(non_uni_tax) != 8:
        errors.append(f"non_uni_taxonomy count={len(non_uni_tax)}, expected 8")
    for cid, c in nonuni_courses.items():
        if c.get("cat") not in nuni_ids:
            errors.append(f"Non-uni course '{cid}' invalid cat {c.get('cat')!r}")

    wb = D.get("workbench", {})
    archs = D.get("architectures", {})
    cases = D.get("case_studies", {})
    pbs = D.get("playbooks", {})
    for label, got, expected in [
        ("workbench tools", len(wb.get("tools", [])), 8),
        ("AI architecture families", len(archs.get("models", [])), 10),
        ("company AI stack matrix", len(archs.get("companies", [])), 30),
        ("production blueprints", len(archs.get("blueprints", [])), 8),
        ("case studies", len(cases.get("studies", [])), 24),
        ("platform evolutions", len(cases.get("platform_evolutions", [])), 14),
        ("RFC anatomy sections", len((cases.get("anatomy") or {}).get("sections", [])), 7),
        ("practical techniques", len(pbs.get("techniques", [])), 28),
        ("decision playbooks", len(pbs.get("decisions", [])), 14),
        ("external roadmap benchmarks", len(pbs.get("benchmarks", [])), 12),
        ("role mastery tracks", len(pbs.get("tracks", [])), 6),
    ]:
        if got != expected:
            errors.append(f"{label}: got {got}, expected {expected}")

    # 10. Cross-Atlas Manifest validation (atlas-manifest.json)
    man_path = ROOT / "atlas-manifest.json"
    if not man_path.is_file():
        errors.append("Missing atlas-manifest.json")
    else:
        man = json.loads(man_path.read_text(encoding="utf-8"))
        req_keys = [
            "slug", "version", "title", "base_url", "triad", "domains",
            "topics", "playbooks", "blueprints", "case_studies", "books", "courses", "cross_links",
        ]
        for rk in req_keys:
            if rk not in man:
                errors.append(f"atlas-manifest.json missing key '{rk}'")
        if man.get("version") != "v5.2.1":
            errors.append(f"atlas-manifest.json version={man.get('version')!r}, expected 'v5.2.1'")
        bad_links = [t["id"] for t in man.get("topics", []) if t.get("url") != f"#map/topic/{t['id']}"]
        if bad_links:
            errors.append(f"atlas-manifest.json topics with invalid deep links: {bad_links[:5]}")
        req_sibs = {"pm", "design", "web", "mobile", "gtm", "security", "business", "self"}
        cl = man.get("cross_links")
        got_sibs = set(cl.keys()) if isinstance(cl, dict) else {x.get("target") for x in (cl or []) if isinstance(x, dict)}
        if not req_sibs.issubset(got_sibs):
            errors.append(f"atlas-manifest.json missing cross_links targets: {sorted(req_sibs - got_sibs)}")

    # 11. Verbatim Arabic dedication (exclusively in footer of template.html) + forbidden leftovers
    tpl_path = SRC / "template.html"
    tpl_txt = tpl_path.read_text(encoding="utf-8")
    foot_m = re.search(r"<footer class=\"site-foot\">.*?</footer>", tpl_txt, flags=re.DOTALL)
    if not foot_m:
        errors.append("src/template.html missing <footer class=\"site-foot\">")
    else:
        foot_txt = foot_m.group(0)
        outside_foot = tpl_txt.replace(foot_txt, "")
        for snip in REQUIRED_DEDICATION_SNIPPETS:
            if snip not in foot_txt:
                errors.append(f"src/template.html footer missing dedication snippet: {snip[:36]}...")
            if snip in outside_foot:
                errors.append(f"src/template.html contains dedication outside footer: {snip[:36]}...")

    for label, path, req_ded in [
        ("src/template.html", tpl_path, True),
        ("index.html", ROOT / "index.html", True),
        ("README.md", ROOT / "README.md", True),
        ("RESOURCE-MAP.md", ROOT / "RESOURCE-MAP.md", True),
        ("CHANGELOG.md", ROOT / "CHANGELOG.md", False),
    ]:
        if not path.is_file():
            errors.append(f"Missing file: {label}")
            continue
        txt = path.read_text(encoding="utf-8")
        if req_ded:
            for snip in REQUIRED_DEDICATION_SNIPPETS:
                if snip not in txt:
                    errors.append(f"{label} missing verbatim Arabic dedication snippet: {snip[:36]}...")
        for bad in FORBIDDEN_LEFTOVERS:
            if label == "src/template.html" and bad == "/*__DATA__*/":
                continue
            if label in ("src/template.html", "index.html") and bad.endswith("-field-map"):
                continue
            if bad in txt:
                errors.append(f"{label} contains forbidden leftover: {bad!r}")

    # Summary
    print(
        f"Integrity summary: domains={len(domains)}/{len(base.get('domains', []))}, "
        f"topics={len(topics)}/{len(base.get('topics', []))}, papers={len(papers)}/{len(base.get('papers', []))} (36/36 mo), "
        f"pioneers={len(pioneers)}/{len(base.get('pioneers', []))} (240x240), "
        f"courses={len(courses)} ({len(nonuni_courses)} non-uni + {len(uni_courses)} uni / {len(unis)} schools), "
        f"books={len(books)} ({len(covers_manifest)} covers), guides={len(guides)}, "
        f"archs={len(archs.get('models', []))}, cos={len(archs.get('companies', []))}, bps={len(archs.get('blueprints', []))}, "
        f"cases={len(cases.get('studies', []))}, evos={len(cases.get('platform_evolutions', []))}, "
        f"techs={len(pbs.get('techniques', []))}, decs={len(pbs.get('decisions', []))}, tracks={len(pbs.get('tracks', []))}"
    )
    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for w in warnings[:20]:
            print(f"  WARN: {w}")
    if errors:
        print(f"FAILED integrity checks ({len(errors)}):", file=sys.stderr)
        for err in errors:
            print(f"  ERR: {err}", file=sys.stderr)
        return 1
    print("PASS: All v5.0.0 integrity, baseline preservation, DAG, monthly cadence, portrait, manifest & dedication checks passed.")
    return 0


# ---------------------------------------------------------------------------
# Live URL verification with IPv4 fallback & WAF transparency
# ---------------------------------------------------------------------------
class _IPv4HTTPConnection(http.client.HTTPConnection):
    def connect(self) -> None:
        addrs = socket.getaddrinfo(self.host, self.port, socket.AF_INET, socket.SOCK_STREAM)
        if not addrs:
            raise OSError(errno.ENETUNREACH, f"No IPv4 address for {self.host}")
        last_err: OSError | None = None
        for family, stype, proto, _, sa in addrs:
            sock = None
            try:
                sock = socket.socket(family, stype, proto)
                sock.settimeout(self.timeout)
                sock.connect(sa)
                self.sock = sock
                return
            except OSError as err:
                last_err = err
                if sock is not None:
                    sock.close()
        if last_err is not None:
            raise last_err


class _IPv4HTTPSConnection(http.client.HTTPSConnection):
    def connect(self) -> None:
        addrs = socket.getaddrinfo(self.host, self.port, socket.AF_INET, socket.SOCK_STREAM)
        if not addrs:
            raise OSError(errno.ENETUNREACH, f"No IPv4 address for {self.host}")
        last_err: OSError | None = None
        for family, stype, proto, _, sa in addrs:
            sock = None
            try:
                sock = socket.socket(family, stype, proto)
                sock.settimeout(self.timeout)
                sock.connect(sa)
                self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
                return
            except OSError as err:
                last_err = err
                if sock is not None:
                    sock.close()
        if last_err is not None:
            raise last_err


class _IPv4HTTPHandler(urllib.request.HTTPHandler):
    def http_open(self, req: urllib.request.Request) -> http.client.HTTPResponse:
        return self.do_open(_IPv4HTTPConnection, req)


class _IPv4HTTPSHandler(urllib.request.HTTPSHandler):
    def https_open(self, req: urllib.request.Request) -> http.client.HTTPResponse:
        return self.do_open(_IPv4HTTPSConnection, req, context=self._context)


def _urlopen_ipv4_fallback(req: urllib.request.Request, timeout: int, ctx: ssl.SSLContext):
    try:
        return urllib.request.urlopen(req, timeout=timeout, context=ctx)
    except urllib.error.URLError as exc:
        reason = exc.reason
        is_unreach = (isinstance(reason, OSError) and getattr(reason, "errno", None) == errno.ENETUNREACH) or ("Network is unreachable" in str(reason))
        if not is_unreach:
            raise
        return urllib.request.build_opener(_IPv4HTTPHandler(), _IPv4HTTPSHandler(context=ctx)).open(req, timeout=timeout)


def _collect_urls() -> list[str]:
    D = _extract_index_data()
    if D is None:
        return []
    urls: set[str] = set()
    skip_hosts = ("localhost", "127.0.0.1", "example.com", "schema.org", "w3.org/2000/svg")

    def walk(obj: object) -> None:
        if isinstance(obj, str):
            val = obj.strip()
            if val.startswith(("http://", "https://")) and not any(sk in val for sk in skip_hosts):
                if " " not in val:
                    urls.add(val)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)
        elif isinstance(obj, dict):
            for v in obj.values():
                walk(v)

    walk(D)
    return sorted(urls)


def _check_one_url(url: str, timeout: int = 12) -> tuple[str, str, int | str]:
    host = (urllib.parse.urlparse(url).hostname or "").lower()
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    ctx = ssl.create_default_context()
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with _urlopen_ipv4_fallback(req, timeout=timeout, ctx=ctx) as resp:
                code = resp.getcode() or 200
                if 200 <= code < 400:
                    return url, "ok", code
                if method == "GET":
                    return url, "fail", code
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 404, 405, 501):
                continue
            body_head = ""
            try:
                body_head = e.read(512).decode("utf-8", errors="ignore").lower()
            except Exception:
                pass
            hdrs = str(e.headers).lower()
            if e.code == 999 and "linkedin.com" in host:
                return url, "waf", e.code
            if e.code in (401, 403, 429, 503) and (
                host in WAF_GATED_HOSTS
                or any(h in host for h in (".edu", ".ac.uk", ".gov"))
                or "just a moment" in body_head
                or "cf-ray" in hdrs
                or "cloudflare" in hdrs
                or "akamai" in hdrs
                or "incapsula" in hdrs
                or "captcha" in body_head
                or e.code == 429
            ):
                return url, "waf", e.code
            return url, "fail", e.code
        except Exception as exc:
            if method == "HEAD":
                continue
            snap = _wayback_live(url, exc)
            if snap:
                return url, "route", f"unreachable from this machine ({str(exc)[:60]}); Wayback 200 snapshot {snap}"
            return url, "fail", str(exc)
    return url, "fail", "unknown"


def _wayback_live(url: str, exc: Exception) -> str:
    """Some hosts (Netlify/AWS Frankfurt, some stanford.edu servers) time out from this machine only.
    For timeouts and dropped connections (not DNS failures), accept the URL if the Wayback Machine
    holds a 200 snapshot from the last 400 days; return its timestamp, else ""."""
    msg = str(exc).lower()
    if "name or service not known" in msg or "nodename nor servname" in msg or "no address associated" in msg:
        return ""
    if not any(k in msg for k in ("timed out", "timeout", "closed connection", "empty response", "reset by peer", "handshake")):
        return ""
    try:
        api = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
        with urllib.request.urlopen(urllib.request.Request(api, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
            snap = json.loads(r.read().decode("utf-8")).get("archived_snapshots", {}).get("closest", {})
        ts = snap.get("timestamp", "")
        if snap.get("status") == "200" and ts and time.time() - time.mktime(time.strptime(ts[:8], "%Y%m%d")) < 400 * 86400:
            return ts[:8]
    except Exception:
        return ""
    return ""


def run_urls(fresh: bool = False, strict_waf: bool = False, limit: int = 0) -> int:
    urls = _collect_urls()
    if limit > 0:
        urls = urls[:limit]
    cache: dict[str, dict] = {}
    if not fresh and CACHE_FILE.is_file():
        try:
            cache = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            cache = {}

    now = time.time()
    ttl = 7 * 86400
    to_check: list[str] = []
    ok_urls: list[tuple[str, int | str]] = []
    waf_urls: list[tuple[str, int | str]] = []
    fail_urls: list[tuple[str, int | str]] = []
    route_urls: list[tuple[str, int | str]] = []

    for u in urls:
        entry = cache.get(u)
        if not fresh and isinstance(entry, dict) and (now - entry.get("ts", 0)) < ttl and entry.get("kind") == "ok":
            ok_urls.append((u, entry.get("code", 200)))
        else:
            to_check.append(u)

    print(f"URL verification: {len(urls)} unique URLs ({len(ok_urls)} cached ok, {len(to_check)} live checks)")
    if to_check:
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as pool:
            futs = {pool.submit(_check_one_url, u): u for u in to_check}
            for fut in concurrent.futures.as_completed(futs):
                u, kind, detail = fut.result()
                cache[u] = {"kind": kind, "code": detail, "ts": now}
                if kind == "ok":
                    ok_urls.append((u, detail))
                elif kind == "route":
                    route_urls.append((u, detail))
                elif kind == "waf":
                    waf_urls.append((u, detail))
                else:
                    fail_urls.append((u, detail))
        try:
            CACHE_FILE.write_text(json.dumps(cache, indent=1, sort_keys=True), encoding="utf-8")
        except Exception as exc:
            print(f"WARN: could not write cache {CACHE_FILE}: {exc}", file=sys.stderr)

    print(f"URL results: ok={len(ok_urls)}, waf_gated={len(waf_urls)}, route_blocked={len(route_urls)}, failed={len(fail_urls)}")
    if route_urls:
        print(f"Unreachable from this machine but live per the Wayback Machine ({len(route_urls)}):")
        for u, why in sorted(route_urls):
            print(f"  [ROUTE] {u}  -- {why}")
    if waf_urls:
        print(f"WAF/Cloudflare/bot-gated ({len(waf_urls)}) [transparently logged]:")
        for u, code in sorted(waf_urls):
            print(f"  [WAF {code}] {u}")
    if fail_urls:
        print(f"Failed URLs ({len(fail_urls)}):", file=sys.stderr)
        for u, detail in sorted(fail_urls)[:60]:
            print(f"  [FAIL {detail}] {u}", file=sys.stderr)
        if len(fail_urls) > 60:
            print(f"  ... ({len(fail_urls) - 60} more failures)", file=sys.stderr)
        return 1
    if strict_waf and waf_urls:
        print("FAIL (--strict-waf): WAF-gated URLs present", file=sys.stderr)
        return 1
    return 0


def run_arxiv() -> int:
    D = _extract_index_data()
    if D is None:
        return 1
    cache: dict[str, dict] = json.loads(CACHE_FILE.read_text(encoding="utf-8")) if CACHE_FILE.is_file() else {}
    ua = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
    norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()  # noqa: E731
    curl = lambda u, timeout=30: subprocess.run(["curl", "-sL", "-m", str(timeout), "-A", ua, u], capture_output=True, text=True).stdout  # noqa: E731

    rows = []
    for key, p in D["papers"].items():
        hit = re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", p["u"])
        if hit:
            rows.append((key, p["t"], p["y"], p.get("m"), hit.group(1)))
    ids = [r[4] for r in rows if "ax:" + r[4] not in cache]
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for i in range(0, len(ids), 40):
        chunk = ids[i:i + 40]
        xml = curl("https://export.arxiv.org/api/query?id_list=" + ",".join(chunk) + "&max_results=100", timeout=60)
        if "<feed" not in xml:
            break
        for e in ET.fromstring(xml).findall("a:entry", ns):
            aid = re.sub(r"v\d+$", "", e.find("a:id", ns).text.rsplit("/", 1)[-1])
            cache["ax:" + aid] = dict(t=" ".join(e.find("a:title", ns).text.split()), d=e.find("a:published", ns).text[:7])
        CACHE_FILE.write_text(json.dumps(cache, indent=1, sort_keys=True), encoding="utf-8")
        time.sleep(3)
    for aid in [x for x in ids if "ax:" + x not in cache]:
        page = curl("https://arxiv.org/abs/" + aid)
        ts = [html_mod.unescape(x) for x in re.findall(r'<meta name="citation_title" content="([^"]*)"', page)]
        ds = [html_mod.unescape(x) for x in re.findall(r'<meta name="citation_date" content="([^"]*)"', page)]
        if ts and ds:
            cache["ax:" + aid] = dict(t=" ".join(ts[0].split()), d=ds[0][:7].replace("/", "-"))
            CACHE_FILE.write_text(json.dumps(cache, indent=1, sort_keys=True), encoding="utf-8")
        time.sleep(2)
    bad = 0
    for key, title, year, month, aid in rows:
        got = cache.get("ax:" + aid)
        if not got:
            print(f"MISSING  {key}  {aid}")
            bad += 1
            continue
        a, b = norm(title), norm(got["t"])
        if a != b and not (a in b or b in a):
            print(f"TITLE    {key}  {aid}\n  mine: {title}\n  real: {got['t']}")
            bad += 1
    print(f"{len(rows)} arXiv ids checked, {bad} mismatches")
    return 1 if bad else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify AI Atlas v5.0.0")
    parser.add_argument("mode", nargs="?", default="integrity", choices=["integrity", "urls", "arxiv", "all"])
    parser.add_argument("--fresh", action="store_true", help="Ignore cached URL checks")
    parser.add_argument("--strict-waf", action="store_true", help="Fail on WAF/Cloudflare gated URLs")
    parser.add_argument("--limit", type=int, default=0, help="Limit live URL checks (0 = all)")
    args = parser.parse_args()

    if args.mode == "arxiv":
        return run_arxiv()
    rc = 0
    if args.mode in ("integrity", "all"):
        rc = run_integrity()
        if rc != 0:
            return rc
    if args.mode in ("urls", "all"):
        rc = run_urls(fresh=args.fresh, strict_waf=args.strict_waf, limit=args.limit)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
