"""Hours to finish: two numbers for every source, a reading time for every paper, totals for routes.

Each source gets `h = [rec, full, conf]`:
  rec  - hours for the part its `stop` note recommends ("where to start and where to stop")
  full - hours for the whole resource, end to end
  conf - "m" measured (size found at a source), "d" derived (size found, conversion partly assumed),
         "e" estimate (no size found: the rules below)
plus `hb` (the arithmetic, one line) and `he` (evidence URL, may be "").
Feeds and trackers never finish: they get `h = None` and `ongoing = True`.

Researched values live in hours_research.json (fetched 2026-12-01, see BRIEF conventions below);
everything else falls back to the rules in this file. Conventions shared with the research:
  lecture video x1.5, type-along video x2, assignment 6/10/15 h by level, maths textbook 4 pp/h,
  technical book 7 pp/h, popular book 25 pp/h, code-along book 4 pp/h, platform-stated time x1.3
  (DeepLearning.AI short courses x2), notebook or chapter of a repo tutorial 1.5 h, puzzle 0.5 h.
Papers: a careful read is 3 pages an hour; the "core read" is the main body, capped at 10 pages.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_R = json.loads((HERE / "hours_research.json").read_text())
RESEARCH = _R["sources"]          # {source id: {full_h, rec_h, basis, evidence, confidence}}
PAPER_PAGES = _R["paper_pages"]   # {paper key: pages, from the arXiv record's comment field}

CONF = {"measured": "m", "derived": "d", "estimate": "e"}
PAPER_PP_H = 3          # careful read of a research paper, pages per hour
PAPER_CORE_PAGES = 10   # the main body most readers need
PAPER_DEFAULT_PAGES = 14  # when arXiv gives no count (median of a conference paper with refs)


def round_h(x):
    """<10 h -> nearest 0.5; 10-40 -> 1; 40-100 -> 5; >100 -> 10 (the brief's rounding)."""
    if x is None:
        return None
    if x < 10:
        return max(0.5, round(x * 2) / 2)
    if x < 40:
        return float(round(x))
    if x < 100:
        return float(5 * round(x / 5))
    return float(10 * round(x / 10))


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _rule_source(s):
    """Estimate for sources nobody researched: university courses without public videos, essays."""
    ty, lvl = s["type"], s.get("level") or 2
    if ty == "course":
        units = len(s.get("units") or [])
        per = {1: 7, 2: 9, 3: 11}[lvl]
        full = units * per if units else {1: 50, 2: 70, 3: 90}[lvl]
        stop = (s.get("stop") or "").lower()
        whole = re.search(r"\b(all of it|the whole|every lecture|end to end|all lectures)\b", stop)
        rec = full if whole else full * 0.4
        basis = (f"No public videos: {units} units × {per} h via notes & assignments" if units
                 else "No public videos: a typical 10-week course via notes & assignments")
        return rec, full, basis
    if ty == "essay":
        # titles mix publishers and works ("Anthropic · Effective context engineering · Manus · ..."),
        # so about half of the dot-separated pieces are works to read
        pieces = len([p for p in (s.get("full") or "").split(" · ") if p.strip()])
        parts = min(4, max(1, (pieces + 1) // 2))
        stop = s.get("stop") or ""
        steps = 1 + len(re.findall(r"\bthen\b", stop))
        rec = 1.5 * steps + (2 if re.search(r"\b(build|rebuild|run|implement|wire|ship)\b", stop, re.I) else 0)
        full = max(2.0 * parts, rec)
        return rec, full, f"{parts} guide{'s' if parts > 1 else ''} × 2 h read-and-try; the stop note is {steps} step{'s' if steps > 1 else ''}"
    # anything else with no research: a short tutorial or explainer
    full = {1: 4, 2: 8, 3: 12}[lvl]
    return full * 0.6, full, "Typical length for this format (no size published)"


def source_hours(s):
    """Return the fields to merge into a source dict."""
    if s["type"] == "feed":
        return dict(h=None, ongoing=True, hb="A living feed: dip in, there is no end", he="")
    r = RESEARCH.get(s["id"])
    if r and _num(r.get("full_h")):
        full = _num(r["full_h"])
        rec = _num(r.get("rec_h")) or full
        rec = min(rec, full)
        return dict(h=[round_h(rec), round_h(full), CONF.get(r.get("confidence"), "e")],
                    hb=(r.get("basis") or "")[:120], he=r.get("evidence") or "")
    rec, full, basis = _rule_source(s)
    return dict(h=[round_h(min(rec, full)), round_h(full), "e"], hb=basis, he="")


def paper_hours(key):
    """[core, full, conf, pages]: conf "d" when arXiv states the page count, else "e"."""
    pg = PAPER_PAGES.get(key)
    conf = "d" if pg else "e"
    pages = pg or PAPER_DEFAULT_PAGES
    full = pages / PAPER_PP_H
    core = min(pages, PAPER_CORE_PAGES) / PAPER_PP_H
    return [round_h(core), round_h(full), conf, pg or 0]


_RANGE = re.compile(r"(\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?)")


def _range(txt):
    m = _RANGE.search(txt or "")
    if not m:
        return None
    if m.group(1):
        return float(m.group(1)), float(m.group(2))
    v = float(m.group(3))
    return v, v


def route_hours(duration):
    """'10–14 weeks @ 8–10h/wk' -> [80, 140]; months count as 4.3 weeks."""
    if "@" not in (duration or ""):
        return None
    span, rate = duration.split("@", 1)
    w, r = _range(span), _range(rate)
    if not w or not r:
        return None
    k = 4.3 if "month" in span else 1.0
    return [round_h(w[0] * k * r[0]), round_h(w[1] * k * r[1])]


def exercise_hours(minutes):
    r = _range(minutes)
    return [round(r[0] / 60, 2), round(r[1] / 60, 2)] if r else None


def project_hours(hours):
    r = _range(hours)
    return [r[0], r[1]] if r else None
