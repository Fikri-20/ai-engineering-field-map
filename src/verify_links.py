#!/usr/bin/env python3
"""Check the map's links against the live web.

  python3 src/verify_links.py arxiv     every arXiv id on the map: does the title match?
  python3 src/verify_links.py urls      every source URL, deep link and non-arXiv paper link: does it answer?

Results are cached in .verify_cache.json next to this file; delete it to re-check.
"""
import html
import json
import re
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CACHE = HERE / ".verify_cache.json"
cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def curl(url, *extra, timeout=30):
    return subprocess.run(["curl", "-sL", "-m", str(timeout), "-A", UA, *extra, url], capture_output=True, text=True).stdout


def arxiv():
    import build_map
    rows = []
    for key, p in build_map.papers.items():
        hit = re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", p["u"])
        if hit:
            rows.append((key, p["t"], p["y"], p.get("m"), hit.group(1)))
    ids = [r[4] for r in rows if "ax:" + r[4] not in cache]
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for i in range(0, len(ids), 40):
        chunk = ids[i:i + 40]
        xml = curl("https://export.arxiv.org/api/query?id_list=" + ",".join(chunk) + "&max_results=100", timeout=60)
        if "<feed" not in xml:  # "Rate exceeded.": fall back to the abstract pages, one at a time
            break
        for e in ET.fromstring(xml).findall("a:entry", ns):
            aid = re.sub(r"v\d+$", "", e.find("a:id", ns).text.rsplit("/", 1)[-1])
            cache["ax:" + aid] = dict(t=" ".join(e.find("a:title", ns).text.split()), a=[x.find("a:name", ns).text for x in e.findall("a:author", ns)][:3],
                                      d=e.find("a:published", ns).text[:7])
        CACHE.write_text(json.dumps(cache, indent=1))
        time.sleep(3)
    for aid in [x for x in ids if "ax:" + x not in cache]:
        page = curl("https://arxiv.org/abs/" + aid)
        meta = lambda name: [html.unescape(x) for x in re.findall(rf'<meta name="citation_{name}" content="([^"]*)"', page)]  # noqa: E731
        if meta("title") and meta("date"):
            cache["ax:" + aid] = dict(t=" ".join(meta("title")[0].split()), a=meta("author")[:3], d=meta("date")[0][:7].replace("/", "-"))
            CACHE.write_text(json.dumps(cache, indent=1))
        time.sleep(3)
    bad = 0
    for key, title, year, month, aid in rows:
        got = cache.get("ax:" + aid)
        if not got:
            print(f"MISSING  {key}  {aid}"); bad += 1; continue
        a, b = norm(title), norm(got["t"])
        mine = f"{year}-{month:02d}" if month else str(year)
        if a != b and not (a in b or b in a):
            print(f"TITLE    {key}  {aid}\n   mine: {title}\n   real: {got['t']}  ({', '.join(got['a'])}; {got['d']})"); bad += 1
        elif not got["d"].startswith(mine):
            print(f"date     {key}  {aid}  mine {mine}  real {got['d']}")
    print(f"{len(rows)} arXiv ids checked ({len(build_map.papers) - len(rows)} papers are not on arXiv), {bad} problems")


def urls():
    import build_map
    import lib_skills
    import lib_industry
    import lib_products
    rows = [(s["id"], s["url"]) for s in build_map.sources]
    rows += [(f"{t['id']}:{r[0]}", r[3]) for t in build_map.topics for r in t["res"] if len(r) > 3]
    rows += [("paper:" + k, p["u"]) for k, p in build_map.papers.items() if not re.search(r"arxiv\.org/abs/\d{4}\.\d{4,5}", p["u"])]
    rows += [(f"skill:{sk['id']}", u) for sk in lib_skills.SKILLS for _, u in sk["resources"]]
    rows += [(f"proj:{pr['id']}", u) for pr in lib_skills.PROJECTS for _, u in pr["refs"]]
    rows += [("ind:shift", sh["source"][1]) for k in ("pace", "outpace") for sh in lib_industry.SHIFTS[k]]
    rows += [(f"ind:{r['id']}", u) for r in lib_industry.ROLES for _, u in r["sources"]]
    rows += [("ind:bench", b["url"]) for b in lib_industry.BENCHMARKS]
    rows += [("ind:feed", u) for _, items in lib_industry.SIGNAL_DIET for _, u, _ in items]
    rows += [(f"prod:{p['id']}", p["url"]) for p in lib_products.PRODUCTS]
    rows += [(f"prod-td:{p['id']}", u) for p in lib_products.PRODUCTS for _, u in p["teardowns"]]
    todo = [x for x in dict.fromkeys(rows) if "u:" + x[1] not in cache]

    def head(x):
        sid, url = x
        out = subprocess.run(["curl", "-sL", "-m", "25", "-A", UA, "-o", "/dev/null", "-w", "%{http_code} %{url_effective}", url], capture_output=True, text=True).stdout
        return sid, url, out
    with ThreadPoolExecutor(12) as ex:
        for sid, url, out in ex.map(head, todo):
            cache["u:" + url] = out
    CACHE.write_text(json.dumps(cache, indent=1))
    bad = 0
    for sid, url in dict.fromkeys(rows):
        out = cache["u:" + url]
        code = out.split(" ")[0]
        if code != "200":
            bad += 1
            note = {"403": "refuses scripts", "000": "no answer from this machine"}.get(code, "")
            print(f"{code}  {sid:26} {url}  {note}")
    print(f"{len(dict.fromkeys(rows))} links checked, {bad} did not return 200")


if __name__ == "__main__":
    {"arxiv": arxiv, "urls": urls}[sys.argv[1]]()
