#!/usr/bin/env python3
"""Fast v5 data check: runs the whole build in memory (writes nothing) and audits topic coverage.

  python3 src/check_data.py            counts + floor summary; ends with "N errors"
  python3 src/check_data.py --gaps     also list every topic below the floor and what it lacks
  python3 src/check_data.py --topic rag   show one topic's papers, courses, books and guides

Floor per topic (the v5 standard used across the Field Atlas family):
  3 papers (core + more), 1 course, 2 books, 3 guides (video / open / essay / feed), and a `now` note.
Errors: build failures, unknown ids, duplicate source URLs among NEW v5 sources.
Stdlib only; no network.
"""
import contextlib
import io
import json
import runpy
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
FLOOR = dict(papers=3, courses=1, books=2, guides=3)
GUIDE_TYPES = ("video", "open", "essay", "feed")


def build_in_memory():
    captured = {}
    orig = Path.write_text

    def fake(self, data, *a, **k):
        captured[self.name] = data
        return len(data)

    Path.write_text = fake
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            runpy.run_path(str(HERE / "build_map.py"), run_name="__main__")
    except SystemExit as e:
        if e.code not in (0, None):
            print("BUILD FAILED:\n" + str(e.code))
            sys.exit(1)
    finally:
        Path.write_text = orig
    html = captured.get("index.html")
    if not html:
        print("BUILD FAILED: no index.html produced\n" + buf.getvalue()[-2000:])
        sys.exit(1)
    i = html.index("const D = ") + len("const D = ")
    data, _ = json.JSONDecoder().raw_decode(html[i:].replace("<\\/", "</"))
    return data, buf.getvalue().strip().splitlines()[-1:]


def main():
    args = sys.argv[1:]
    D, last = build_in_memory()
    src = {s["id"]: s for s in D["sources"]}
    errors = []

    def kind(sid):
        ty = src.get(sid, {}).get("type")
        return "courses" if ty == "course" else "books" if ty == "book" else "guides" if ty in GUIDE_TYPES else None

    rows = []
    for t in D["topics"]:
        c = Counter(kind(r[0]) for r in t.get("res", []))
        for r in t.get("res", []):
            if r[0] not in src:
                errors.append(f"topic {t['id']}: res points to unknown source {r[0]}")
        row = dict(id=t["id"], dom=t["dom"], name=t["name"], papers=len(t.get("core", [])) + len(t.get("more", [])),
                   courses=c["courses"], books=c["books"], guides=c["guides"], now=bool((t.get("now") or "").strip()))
        row["lacks"] = [f"{k} {row[k]}/{v}" for k, v in FLOOR.items() if row[k] < v] + ([] if row["now"] else ["now"])
        rows.append(row)

    # new v5 sources must not duplicate an existing URL
    import lib_v5_books
    import lib_v5_courses
    import lib_v5_guides
    new_ids = {x["id"] for x in lib_v5_books.BOOKS + lib_v5_guides.GUIDES + lib_v5_courses.COURSES}
    by_url = {}
    for s in D["sources"]:
        u = (s.get("url") or "").rstrip("/").lower()
        if u:
            by_url.setdefault(u, []).append(s["id"])
    for u, ids in by_url.items():
        if len(ids) > 1 and new_ids.intersection(ids):
            errors.append(f"duplicate URL for sources {ids}: {u}")

    ty = Counter(s["type"] for s in D["sources"])
    below = [r for r in rows if r["lacks"]]
    print(last[0] if last else "")
    print(f"COUNTS topics={len(D['topics'])} papers={len(D['papers'])} pioneers={len(D['pioneers'])} "
          f"portraits={sum(1 for p in D['pioneers'] if p.get('photo'))} courses={ty['course']} books={ty['book']} "
          f"covers={sum(1 for s in D['sources'] if s['type'] == 'book' and s.get('cover'))} "
          f"guides={sum(ty[k] for k in GUIDE_TYPES)} now={sum(r['now'] for r in rows)}/{len(rows)}")
    print("FLOOR below: " + ", ".join(f"{k}<{v}: {sum(r[k] < v for r in rows)}" for k, v in FLOOR.items())
          + f", no now: {sum(not r['now'] for r in rows)}  -> {len(below)}/{len(rows)} topics below the floor")
    if "--gaps" in args:
        for r in below:
            print(f"  {r['id']:<16} {r['dom']:<7} {r['name'][:38]:<39} lacks: {', '.join(r['lacks'])}")
    if "--topic" in args:
        tid = args[args.index("--topic") + 1]
        t = next(x for x in D["topics"] if x["id"] == tid)
        print(json.dumps(dict(id=tid, name=t["name"], now=t.get("now"), core=t["core"], more=t["more"],
                              res=[[src.get(r[0], {}).get("type", "??")] + list(r) for r in t["res"]]), indent=1, ensure_ascii=False))
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
