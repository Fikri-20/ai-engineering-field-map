#!/usr/bin/env python3
"""Build the AI Engineering Field Map.

Reads
  src/map_data.py       domains, topics, eras, lineages, papers and guides
  src/papers.json       core papers dataset
  src/lib_papers.py     extended papers catalogue
  src/lib_courses.py    university & platform courses
  src/lib_books.py      books, playbooks, guides & tutorials
  src/lib_guides.py     videos, open courses, essays & feeds
  src/lib_apps.py       LLM application stack extensions
  src/lib_apps_v7.py    whole-field & frontier extensions
  src/lib_skills.py     skills & portfolio projects
  src/lib_industry.py   industry shifts, roles & benchmarks
  src/lib_products.py   AI product architecture teardowns
  src/usecases_data.py  real-world use cases & startup radar
  src/route_data.py     the Route: every topic ordered and labelled essential / nice / optional
and writes
  index.html            the interactive visual map (self-contained, works offline)
  RESOURCE-MAP.md       the full text version, for reading in the repo
  ROUTE.md              the learning Route as text

Run from anywhere:  python3 src/build_map.py
Check the links:    python3 src/verify_links.py arxiv | urls
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_data as m  # noqa: E402
import lib_books  # noqa: E402
import lib_courses  # noqa: E402
import lib_guides  # noqa: E402
import lib_papers  # noqa: E402
import route_data  # noqa: E402
import usecases_data as ucd  # noqa: E402
import lib_apps  # noqa: E402
import lib_apps_v7  # noqa: E402
import lib_skills  # noqa: E402
import lib_industry  # noqa: E402
import lib_products  # noqa: E402

# ---- v5 + v7: merge the enriched LLM Applications & whole-field layers --------
m.TOPICS.extend(lib_apps.TOPICS)
m.TOPICS.extend(lib_apps_v7.TOPICS)
_known = {t["id"] for t in m.TOPICS}
for _ed_map in (lib_apps.EDITS, lib_apps_v7.EDITS):
    for _tid, _ed in _ed_map.items():
        _t = next(t for t in m.TOPICS if t["id"] == _tid)
        for _slot in ("core", "more"):
            _t[_slot] += [k for k in _ed.get(_slot, []) if k not in _t[_slot]]
        _t["pre"] = list(_t["pre"]) + [q for q in _ed.get("pre", []) if q not in _t["pre"]]
        _t["res"] = list(_t["res"]) + list(_ed.get("res", []))
        if _ed.get("now"):
            _t["now"] = (_t["now"] + " " if _t["now"] else "") + _ed["now"]
_app = [t for t in m.TOPICS if t["dom"] == "app"]
_rank = {tid: i for i, tid in enumerate(lib_apps_v7.ORDER)}
_first = m.TOPICS.index(_app[0])
_rest = [t for t in m.TOPICS if t["dom"] != "app"]
_app.sort(key=lambda t: _rank.get(t["id"], len(_rank)))
m.TOPICS[:] = _rest[:_first] + _app + _rest[_first:]
lib_papers.V4_PAPERS += lib_apps.PAPERS + lib_apps_v7.PAPERS
lib_guides.GUIDES += lib_apps.GUIDES + lib_apps_v7.GUIDES
lib_books.BOOKS += lib_apps.BOOKS
lib_courses.COURSES += lib_apps.COURSES
_R = lambda row: route_data.R(*row)  # noqa: E731
for _rmap in (lib_apps.ROUTE, lib_apps_v7.ROUTE):
    for _sid, _rows in _rmap.items():
        next(st for st in route_data.STEPS if st["id"] == _sid)["rows"] += [_R(r) for r in _rows]
for _after, _st in list(lib_apps.NEW_STEPS) + list(lib_apps_v7.NEW_STEPS):
    _i = next(i for i, st in enumerate(route_data.STEPS) if st["id"] == _after)
    route_data.STEPS.insert(_i + 1, dict(_st, rows=[_R(r) for r in _st["rows"]]))

topics = m.TOPICS
by_id = {t["id"]: t for t in topics}
dom_by_id = {d["id"]: d for d in m.DOMAINS}
DOM_ORDER = ["ml", "dl", "lm", "llm", "ladder", "app", "x", "front"]
errors = []

# ---- papers: carried over + v3 + v4 ------------------------------------------
papers = json.loads((HERE / "papers.json").read_text())
papers.update(m.NEW_PAPERS)
for key, tid, slot, title, authors, year, month, ref, why in lib_papers.V4_PAPERS:
    if key in papers:
        errors.append(f"v4 paper key already used: {key}")
    if tid not in by_id:
        errors.append(f"v4 paper {key}: unknown topic {tid}")
        continue
    papers[key] = dict(t=title, a=authors, y=year, m=month, w=why,
                       u=f"https://arxiv.org/abs/{ref}" if re.fullmatch(r"\d{4}\.\d{4,5}", ref) else ref)
    if key not in by_id[tid]["core"] + by_id[tid]["more"]:
        by_id[tid][slot].append(key)
# Timeline labels for papers whose title does not shorten well on its own.
SHORT_MORE = {
    "shannon-1948": "Information theory", "svm-1995": "SVM", "calibration-2017": "Calibration", "reinforce-1992": "REINFORCE", "dqn-2013": "DQN",
    "backprop-1986": "Backprop", "lecun-1998": "LeNet", "glorot-2010": "Xavier init", "muon-2025": "Muon", "alexnet-2012": "AlexNet", "gan-2014": "GAN",
    "ldm-2021": "Latent diffusion", "flowmatching-2022": "Flow matching", "neg-sampling-2013": "word2vec (neg. sampling)", "matryoshka-2022": "Matryoshka",
    "seq2seq-2014": "seq2seq", "t5-2019": "T5", "tokenizer-fairness-2023": "Tokenizer unfairness", "dedup-2021": "Dedup", "phi-2023": "phi-1",
    "preln-2020": "Pre-LN", "rmsnorm-2019": "RMSNorm", "swiglu-2020": "SwiGLU", "mqa-2019": "Multi-query attention", "emergent-2022": "Emergent abilities",
    "mirage-2023": "Emergence a mirage?", "mixedprec-2017": "Mixed precision", "flan-2021": "FLAN", "agenticrl-2025": "Agentic RL survey", "swegym-2024": "SWE-Gym",
    "gkd-2023": "GKD", "distilbert-2019": "DistilBERT", "scaling-inference-2022": "Scaling inference", "speculative-2022": "Speculative decoding",
    "induction-2022": "Induction heads", "ioi-2022": "IOI circuit", "zeroshot-cot-2022": "Zero-shot CoT", "harnesscar-2026": "Harness as CAR",
    "nlharness-2026": "NL harnesses", "lastharness-2026": "The Last Harness", "termagents-2026": "Terminal agents", "externalization-2026": "Externalization",
    "gptswarm-2024": "GPTSwarm", "adas-2024": "ADAS", "outlines-2023": "Outlines", "hnsw-2016": "HNSW", "storm-2024": "STORM", "humaneval-2021": "HumanEval",
    "contamination-2023": "Test-set contamination", "llm-judge-2023": "MT-Bench · LLM judge", "validators-2024": "Who validates?", "judgebias-2023": "Judge bias",
    "hal-2025": "HAL", "metr-2025": "METR time horizons", "reliability-2026": "Agent reliability", "indirect-injection-2023": "Indirect injection",
    "camel-2025": "CaMeL", "gcg-2023": "GCG attack", "saltzer-1975": "Saltzer & Schroeder", "constclass-2025": "Constitutional classifiers",
    "alignfaking-2024": "Alignment faking", "hidden-debt-2015": "Hidden technical debt", "llava-2023": "LLaVA", "qwenomni-2025": "Qwen2.5-Omni", "llada-2025": "LLaDA",
}
SHORT = {**SHORT_MORE, **m.SHORT, **lib_papers.V4_SHORT, **lib_apps_v7.SHORT}

# ---- lineages: the v3 lines, extended, plus six frontier lines ---------------
EXTEND = {
    "reasoning": ["gspo-2025", "azr-2025", "cascade2-2026"],
    "context": ["contextrot-2025", "rlm-2025"],
    "agents": ["loopeng-2026"],
    "efficiency": ["mooncake-2024", "flashinfer-2025", "eagle3-2025", "fa4-2026", "specspec-2026"],
    "scaling": ["engram-2026", "deepseekv4-2026"],
    "ssm": ["gateddeltanet-2024", "titans-2024", "gateddeltanet2-2026", "qwen38next-2026"],
}
NEW_LINES = [
    ("interp", "The interpretability line", "From circuits drawn by hand to features found by dictionary learning, then whole computations traced.",
     ["circuits-2021", "superposition-2022", "monosemanticity-2023", "scalingmono-2024", "biology-2025", "circuittracing-2025", "mda-2026", "vlmcircuits-2026"]),
    ("diffusion", "The diffusion line", "Denoising learns images; then the same idea, made discrete and block-cached, learns text.",
     ["ddpm-2020", "scoresde-2020", "ldm-2021", "flowmatching-2022", "sedd-2023", "mdlm-2024", "llada-2025", "blockdiff-2025", "mercury-2025", "fastdllm-2025", "diffusiongemma-2026"]),
    ("evals", "The evaluation line", "From multiple-choice knowledge to hours-long interactive tasks: the benchmark keeps moving to where models still fail.",
     ["mmlu-2020", "humaneval-2021", "helm-2022", "swebench-2023", "gaia-2023", "tau-bench-2024", "frontiermath-2024", "metr-2025", "swebenchpro-2025", "terminalbench-2026", "arcagi3-2026", "ale-2026"]),
    ("memory-ttt", "Test-time learning & conditional memory", "Moving beyond static weights and quadratic KV caches: fast weights updated at test time and O(1) memory lookups.",
     ["titans-2024", "nestedlearning-2025", "ttte2e-2025", "engram-2026", "tttdiscover-2026", "inplacettt-2026"]),
    ("agentic-rl", "The agentic RL line", "Training the model inside real multi-turn tool and code environments instead of only prompting it.",
     ["swegym-2024", "swerl-2025", "ragen-2025", "kimik2-2025", "selfplayswerl-2025", "awm-2026", "ragen2-2026", "skillselfplay-2026"]),
    ("worldmodels", "World models & physical AI", "From representation prediction and video simulation to generalist robot foundation models.",
     ["jepa-2022", "rt2-2023", "genie-2024", "pi0-2024", "cosmos1-2025", "vjepa2-2025", "cosmos3-2026", "pi07-2026", "cosmosinteractive-2026"]),
]
when = lambda k: (papers[k]["y"], papers[k].get("m") or 0)  # noqa: E731
LINEAGES = []
for lid, name, desc, ks in list(m.LINEAGES) + NEW_LINES:
    ks = list(ks) + EXTEND.get(lid, [])
    errors += [f"lineage {lid}: unknown paper: {k}" for k in ks if k not in papers]
    LINEAGES.append((lid, name, desc, ks))

# ---- sources: one list, every type -------------------------------------------
sources = []
for s in m.SOURCES:
    if s["id"] not in lib_guides.META:
        errors.append(f"guide without META: {s['id']}")
        continue
    ty, grp, by, when_, level, pick = lib_guides.META[s["id"]]
    sources.append(dict(id=s["id"], type=ty, grp=grp, name=s["name"], full=s["full"], url=s["url"], what=s["what"], stop=s["stop"],
                        by=by, when=when_, level=level, pick=pick, isnew=False, free=True, covers=[]))
for g in lib_guides.GUIDES:
    sources.append(dict(g, free=True))

n_at = Counter(c["unikey"] for c in lib_courses.COURSES if c.get("kind", "university") == "university")
own = [u for u in lib_courses.UNIS if n_at[u] >= 3]  # a university with three or more courses gets its own section
course_groups = (
    [dict(id=u, name=lib_courses.UNIS[u][0], desc="", kind="university") for u in own]
    + [dict(id="r-" + rid, name=rname, desc="", kind="university") for rid, rname in lib_courses.REGIONS]
    + [dict(id=pid, name=pname, desc=pdesc, kind="thirdparty") for pid, pname, pdesc in lib_courses.PROVIDERS]
)
for c in lib_courses.COURSES:
    c = dict(c, free=c.get("free", True))
    if c.get("kind", "university") == "university":
        u = c["unikey"]
        uname, ushort, region = lib_courses.UNIS[u]
        c["grp"] = u if u in own else "r-" + region
        coded = c["code"] != ushort
        c["sec"] = coded and u not in own  # the card names the university when its section does not
        if not coded and u not in own:
            c["code"] = uname
    else:
        c["grp"] = c["prov"]
        c["sec"] = False
    sources.append(c)
_book_fmts = {x[0] for x in lib_books.FORMATS}
for b in lib_books.BOOKS:
    years = re.findall(r"\b(?:19|20)\d\d\b", b["when"])
    fmt = b.get("fmt", "book")
    if fmt not in _book_fmts:
        errors.append(f"book {b['id']}: unknown format {fmt}")
    sources.append(dict(b, fmt=fmt, full=b["title"], year=years[-1] if years else "", video=False))

src_by_id = {}
for s in sources:
    if s["id"] in src_by_id:
        errors.append(f"duplicate source id: {s['id']}")
    src_by_id[s["id"]] = s

types = []
for tid, tname, one, icon, groups in lib_guides.TYPES:
    gs = [dict(id=a, name=b, desc=c) for a, b, c in groups]
    if tid == "course":
        gs = course_groups
    if tid == "book":
        gs = [dict(id=a, name=b, desc=c) for a, b, c in lib_books.SHELVES]
    types.append(dict(id=tid, name=tname, one=one, icon=icon, groups=[g for g in gs if any(s["type"] == tid and s["grp"] == g["id"] for s in sources)]))
    gids = {g["id"] for g in gs}
    errors += [f"{s['id']}: unknown group {s['grp']} for type {tid}" for s in sources if s["type"] == tid and s["grp"] not in gids]
type_order = {t["id"]: i for i, t in enumerate(types)}
errors += [f"{s['id']}: unknown type {s['type']}" for s in sources if s["type"] not in type_order]

# ---- place the new sources on the map ----------------------------------------
for t in topics:
    t["res"] = [tuple(r) for r in t["res"]]
for s in sources:
    for cov in s.pop("covers", []):
        if cov[0] not in by_id:
            errors.append(f"{s['id']}: covers unknown topic {cov[0]}")
        elif not any(r[0] == s["id"] for r in by_id[cov[0]]["res"]):
            by_id[cov[0]]["res"].append((s["id"],) + tuple(cov[1:]))

# ---- checks: every reference must resolve ------------------------------------
for t in topics:
    errors += [f"{t['id']}: unknown topic in pre: {p}" for p in t["pre"] if p not in by_id]
    errors += [f"{t['id']}: unknown paper: {p}" for p in t["core"] + t["more"] if p not in papers]
    errors += [f"{t['id']}: unknown source: {r[0]}" for r in t["res"] if r[0] not in src_by_id]
errors += [f"start path: unknown book {b}" for _, b in lib_books.START_PATH if b not in src_by_id]
errors += [f"build path: unknown book {b}" for _, b in lib_books.BUILD_PATH if b not in src_by_id]
if errors:
    sys.exit("\n".join(errors))

for t in topics:  # within a topic, sources read in type order
    t["res"].sort(key=lambda r: type_order[src_by_id[r[0]]["type"]])

covered = {s["id"]: [t for t in topics if any(r[0] == s["id"] for r in t["res"])] for s in sources}
unplaced = [sid for sid, ts in covered.items() if not ts]
if unplaced:
    sys.exit("sources that no topic cites: " + ", ".join(unplaced))
for s in sources:  # a source's colour is the domain it covers most
    if not s.get("dom"):
        n = Counter(t["dom"] for t in covered[s["id"]])
        s["dom"] = max(DOM_ORDER, key=lambda d: (n[d], -DOM_ORDER.index(d)))

# Only the papers the map uses are published.
used = [k for t in topics for k in t["core"] + t["more"]]
papers = {k: papers[k] for k in dict.fromkeys(used)}
for lid, _, _, ks in LINEAGES:
    missing = [k for k in ks if k not in papers]
    if missing:
        sys.exit(f"lineage {lid}: papers not cited by any topic: {missing}")
LINEAGES = [(a, b, c, sorted(ks, key=when)) for a, b, c, ks in LINEAGES]

# Dependents (the inverse of pre).
for t in topics:
    t["post_"] = [u["id"] for u in topics if t["id"] in u["pre"]]

# Each paper is "homed" in the first topic that lists it as core, else as further.
home = {}
for key in ("core", "more"):
    for t in topics:
        for p in t[key]:
            home.setdefault(p, (t["id"], key == "core"))


def short(k):
    """A label for the timeline: an override, the title before its colon, or the key."""
    if k in SHORT:
        return SHORT[k]
    t = papers[k]["t"]
    head = t.split(":")[0].strip()
    if ":" in t and len(head) <= 24:
        return head
    if len(t) <= 22:
        return t
    return re.sub(r"-\d{4}$", "", k).replace("-", " ")


# Eight hues the palette validator passes in both themes; a ninth line onward reuses them dashed.
LINE_COLORS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]

data = dict(
    updated=m.UPDATED,
    domains=m.DOMAINS,
    types=types,
    sources=sources,
    startpath=[list(x) for x in lib_books.START_PATH],
    buildpath=[list(x) for x in lib_books.BUILD_PATH],
    book_formats=[list(x) for x in lib_books.FORMATS],
    topics=topics,
    papers=papers,
    home={k: [v[0], v[1]] for k, v in home.items()},
    short={k: short(k) for k in papers},
    lineages=[dict(id=a, name=b, desc=c, papers=d, color=LINE_COLORS[i % len(LINE_COLORS)], dash=i >= len(LINE_COLORS))
              for i, (a, b, c, d) in enumerate(LINEAGES)],
    eras=m.ERAS,
    events=m.EVENTS,
    ribbon=m.RIBBON,
    loops=[dict(name=a, steps=b, q=c) for a, b, c in m.LOOPS],
    weekdirs={int(d.name[1:3]): d.name for d in (HERE.parent / "curriculum").glob("w[0-9][0-9]-*") if d.is_dir()} if (HERE.parent / "curriculum").is_dir() else {},
    chdirs={d.name[:2]: d.name for d in (HERE.parent / "archive" / "challenges").glob("[0-9][0-9]-*") if d.is_dir()} if (HERE.parent / "archive" / "challenges").is_dir() else {},
)

# ---- what people build + the startup radar ------------------------------------
uc_bad = [f"{a['id']}: unknown stack topic {t}" for a in ucd.USECASES for t in a["stack"] if t not in by_id]
uc_bad += [f"build-first: unknown topic {t}" for _, _, ts in ucd.BUILD_FIRST for t in ts if t not in by_id]
uc_bad += [f"startup {s_['name']}: unknown topic {t}" for s_ in ucd.STARTUPS for t in s_["stack"] if t not in by_id]
uc_bad += [f"startup {s_['name']}: unknown group {s_['grp']}" for s_ in ucd.STARTUPS if s_["grp"] not in {g[0] for g in ucd.STARTUP_GROUPS}]
if uc_bad:
    sys.exit("\n".join(uc_bad))
data["usecases"] = dict(sources=ucd.UC_SOURCES, headlines=ucd.HEADLINES, areas=ucd.USECASES, mena=ucd.MENA,
                        build_first=[list(x) for x in ucd.BUILD_FIRST], radar_note=ucd.RADAR_NOTE,
                        startup_groups=ucd.STARTUP_GROUPS, startups=ucd.STARTUPS, themes=ucd.THEMES,
                        oss=ucd.OSS, follow=ucd.FOLLOW, skills=ucd.SKILLS)

# ---- v6: skills & projects, industry (pace & outpace), products --------------
v6_bad = []
_track_ids = {x[0] for x in lib_skills.SKILL_TRACKS}
_skill_ids = {s["id"] for s in lib_skills.SKILLS}
_tier_ids = {x[0] for x in lib_skills.PROJECT_TIERS}
_proj_ids = {p["id"] for p in lib_skills.PROJECTS}
_pcat_ids = {x[0] for x in lib_products.PRODUCT_CATEGORIES}
for _sk in lib_skills.SKILLS:
    if _sk["track"] not in _track_ids:
        v6_bad.append(f"skill {_sk['id']}: unknown track {_sk['track']}")
    if _sk["level"] not in lib_skills.SKILL_LEVELS:
        v6_bad.append(f"skill {_sk['id']}: unknown level {_sk['level']}")
    v6_bad += [f"skill {_sk['id']}: unknown topic {t}" for t in _sk["topics"] if t not in by_id]
for _pr in lib_skills.PROJECTS:
    if _pr["tier"] not in _tier_ids:
        v6_bad.append(f"project {_pr['id']}: unknown tier {_pr['tier']}")
    v6_bad += [f"project {_pr['id']}: unknown topic {t}" for t in _pr["topics"] if t not in by_id]
    v6_bad += [f"project {_pr['id']}: unknown skill {k}" for k in _pr["skills"] if k not in _skill_ids]
for _k in ("pace", "outpace"):
    for _sh in lib_industry.SHIFTS[_k]:
        v6_bad += [f"industry shift {_sh['title']}: unknown topic {t}" for t in _sh["topics"] if t not in by_id]
for _rl in lib_industry.ROLES:
    v6_bad += [f"role {_rl['id']}: unknown topic {t}" for t in _rl["topics"] if t not in by_id]
    v6_bad += [f"role {_rl['id']}: unknown project {p}" for p in _rl["projects"] if p not in _proj_ids]
for _tr in lib_industry.PRODUCTION_TRAPS:
    v6_bad += [f"trap {_tr[0]}: unknown topic {t}" for t in _tr[2] if t not in by_id]
for _pd in lib_products.PRODUCTS:
    if _pd["cat"] not in _pcat_ids:
        v6_bad.append(f"product {_pd['id']}: unknown category {_pd['cat']}")
    if _pd["kind"] not in lib_products.PRODUCT_KINDS:
        v6_bad.append(f"product {_pd['id']}: unknown kind {_pd['kind']}")
    v6_bad += [f"product {_pd['id']}: unknown topic {t}" for t in _pd["topics"] if t not in by_id]

# validate learning flows cover every skill, project and product cleanly
_sf_sk, _sf_pr = set(), set()
for _st in lib_skills.SKILLS_FLOW["steps"]:
    if _st.get("capstone"):
        _cid, _ = _st["capstone"]
        if _cid not in _proj_ids:
            v6_bad.append(f"skills flow {_st['id']}: unknown capstone {_cid}")
        _sf_pr.add(_cid)
    for _kind, _iid, *_ in _st["rows"]:
        if _kind == "skill":
            if _iid not in _skill_ids:
                v6_bad.append(f"skills flow {_st['id']}: unknown skill {_iid}")
            _sf_sk.add(_iid)
        elif _kind == "project":
            if _iid not in _proj_ids:
                v6_bad.append(f"skills flow {_st['id']}: unknown project {_iid}")
            _sf_pr.add(_iid)
v6_bad += [f"skill missing from SKILLS_FLOW: {x}" for x in sorted(_skill_ids - _sf_sk)]
v6_bad += [f"project missing from SKILLS_FLOW: {x}" for x in sorted(_proj_ids - _sf_pr)]

_pf_ids = set()
_prod_ids = {p["id"] for p in lib_products.PRODUCTS}
for _st in lib_products.PRODUCTS_FLOW["steps"]:
    for _pid, *_ in _st["rows"]:
        if _pid not in _prod_ids:
            v6_bad.append(f"products flow {_st['id']}: unknown product {_pid}")
        _pf_ids.add(_pid)
v6_bad += [f"product missing from PRODUCTS_FLOW: {x}" for x in sorted(_prod_ids - _pf_ids)]

if v6_bad:
    sys.exit("\n".join(v6_bad))

data["skills_layer"] = dict(
    levels={k: list(v) for k, v in lib_skills.SKILL_LEVELS.items()},
    tracks=[list(x) for x in lib_skills.SKILL_TRACKS],
    skills=lib_skills.SKILLS,
    tiers=[list(x) for x in lib_skills.PROJECT_TIERS],
    projects=lib_skills.PROJECTS,
    flow=lib_skills.SKILLS_FLOW,
)
data["industry"] = dict(
    intro=lib_industry.INDUSTRY_INTRO,
    shifts=lib_industry.SHIFTS,
    roles=lib_industry.ROLES,
    benchmarks=lib_industry.BENCHMARKS,
    traps=[list(x) for x in lib_industry.PRODUCTION_TRAPS],
    signal_diet=[[cat, [list(it) for it in items]] for cat, items in lib_industry.SIGNAL_DIET],
    flow=lib_industry.INDUSTRY_FLOW,
)
data["products"] = dict(
    categories=[list(x) for x in lib_products.PRODUCT_CATEGORIES],
    kinds=lib_products.PRODUCT_KINDS,
    radars=lib_products.PRODUCT_RADARS,
    radar_links=[list(x) for x in lib_products.RADAR_LINKS],
    items=lib_products.PRODUCTS,
    flow=lib_products.PRODUCTS_FLOW,
)
data["course_providers"] = [list(x) for x in lib_courses.PROVIDERS]

data["route"] = route_data.build(set(by_id), {t["id"]: t["pre"] for t in topics}, data["weekdirs"])
for x in data["route"]["warnings"]:
    print("route: note:", x)
(HERE.parent / "ROUTE.md").write_text(route_data.markdown(data["route"], {t["id"]: t["name"] for t in topics}, data["weekdirs"]))

template = (HERE / "template.html").read_text()
html = template.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
(HERE.parent / "index.html").write_text(html)

# ---------------------------------------------------------------------------
# Markdown version
# ---------------------------------------------------------------------------
TIER = {"core": "Core", "working": "Working", "deep": "Deep"}


def plink(k):
    p = papers[k]
    return f"[{p['t']}]({p['u']}) — {p['a']} ({p['y']})"


def tier_tag(t):
    return "" if t["tier"] == "core" else f" *({t['tier']})*"


def section_for(sel):
    return [t for t in topics if sel(t)]


# The map's reading order: (heading, level, intro, topics)
SECTIONS = []
for did in ("ml", "dl", "lm"):
    d = dom_by_id[did]
    SECTIONS.append((d["name"], 2, f"*{d['q']}* {d['gives']}", section_for(lambda t, did=did: t["dom"] == did)))
llm = dom_by_id["llm"]
SECTIONS.append((llm["name"], 2, f"*{llm['q']}* {llm['gives']} Inside it, the topics follow the model's life: "
                 + " → ".join(s[1] for s in llm["stages"]) + ".", []))
for sid, nm, sub in llm["stages"]:
    SECTIONS.append((f"LLM · {nm}", 3, f"*{sub}.*", section_for(lambda t, sid=sid: t["dom"] == "llm" and t["stage"] == sid)))
app = dom_by_id["app"]
SECTIONS.append((app["name"], 2, f"*{app['q']}* {app['gives']} Two parts: the engineering ladder (how you engineer around the model) "
                 "and the application families (what you build).", []))
lad = dom_by_id["ladder"]
SECTIONS.append((lad["name"], 3, f"*{lad['q']}* {lad['gives']}",
                 sorted(section_for(lambda t: t["dom"] == "ladder"), key=lambda t: t["rung"])))
for gid, nm, sub in app["groups"]:
    SECTIONS.append((nm, 3, f"*{sub}.*", section_for(lambda t, gid=gid: t["dom"] == "app" and t["group"] == gid)))
x = dom_by_id["x"]
SECTIONS.append((x["name"], 2, f"*{x['q']}* {x['gives']}", []))
for gid, nm, sub in x["groups"]:
    SECTIONS.append((nm, 3, f"*{sub}*", section_for(lambda t, gid=gid: t["dom"] == "x" and t["group"] == gid)))
fr = dom_by_id["front"]
SECTIONS.append((fr["name"], 2, f"*{fr['q']}* {fr['gives']}", section_for(lambda t: t["dom"] == "front")))

out = []
w = out.append
w("# The AI Engineering Field Map")
w("")
w("**A map, not a plan.** Large language models sit inside language models, inside deep learning, inside machine learning. "
  "LLM applications are built on top: the five-rung engineering ladder (prompt → context → harness → loop → graph) and thirteen "
  "segmented application pools across four horizons — the core stack (model call, RAG, agents, voice, vision/audio/3D/avatars, product/UX), "
  "autonomous agent apps (coding/app builders/SRE, computer/browser/personal OS, research & multi-agent simulations), "
  "real-world verticals (enterprise ops, healthcare/legal/education/cybersecurity, data science/bio/formal verification), "
  "and emerging 2027+ applications (robotics & XR, playable neural worlds, agentic economies, continual/ephemeral software). "
  "Evaluation, safety, governance/privacy and operations cut across everything. Each topic lists its load-bearing papers, its state in November 2026, and the exact lecture, "
  "chapter or post that teaches it. The visual version — nested map, source lens, paper timeline with lineages, course catalogue "
  "by university, the library by shelf, coverage matrix — is [index.html](index.html).")
w("")
of_type = lambda ty: [s for s in sources if s["type"] == ty]  # noqa: E731
n_uni = len({s["uni"] for s in of_type("course")})
n_free = sum(1 for s in of_type("book") if s["free"])
n_other = len(sources) - len(of_type("course")) - len(of_type("book"))
w(f"> Checked {m.UPDATED}: {len(topics)} topics, {len(papers)} papers, {len(of_type('course'))} university courses from {n_uni} "
  f"universities, {len(of_type('book'))} books, playbooks, guides, repo & paper tutorials ({n_free} free to read online) and {n_other} videos, open courses, essays and feeds. "
  "Every arXiv id was verified against its title, and every link was fetched (a few publisher pages refuse automated checks). "
  "Regenerate with `python3 src/build_map.py`.")
w("")
w("## How to read it")
w("")
w("- **Domain** answers *which part of the field is this?* The domains nest: ML ⊃ DL ⊃ LM ⊃ LLM. Inside the LLM box, topics follow the model's life, from tokens to serving.")
w("- **Tier** answers *how deep does an AI engineer need it?* **Core** = everyone; **Working** = practitioner depth; **Deep** = specialist.")
w("- **Needs** lists the topics it assumes. That is the only ordering in the map — it is conceptual, not a schedule.")
w("- **★** marks the papers that define a topic's frame. Read those first. **Now** is the state as of November 2026.")
w("")
w("## What changed in 2026")
w("")
for tid, hdl in m.RIBBON:
    w(f"- **{hdl}** — {by_id[tid]['now']}")
w("")
w("## The map at a glance")
w("")
w("```")
w("┌ Machine Learning ─────────────────────────────────────────────────────────────┐")
w("│  ┌ Deep Learning ──────────────────────────────────────────────────────────┐  │")
w("│  │  ┌ Language Models ─────────────────────────────────────────────────┐   │  │")
w("│  │  │  ┌ Large Language Models ─────────────────────────────────────┐  │   │  │")
w("│  │  │  │ tokens & data → architecture → pretraining → post-training │  │   │  │")
w("│  │  │  │ → inference & serving · inside the model                   │  │   │  │")
w("│  │  │  └────────────────────────────────────────────────────────────┘  │   │  │")
w("│  │  └──────────────────────────────────────────────────────────────────┘   │  │")
w("│  └─────────────────────────────────────────────────────────────────────────┘  │")
w("└───────────────────────────────────────────────────────────────────────────────┘")
w("                 ↓ built on the model")
w("┌ LLM Applications ─────────────────────────────────────────────────────────────┐")
w("│ Ladder:     prompt → context → harness → loop → graph                         │")
w("│ Core stack: model call · RAG & knowledge · agents · voice · media · product   │")
w("│ Agent apps: software & coding · computer/browser/OS · research & simulations  │")
w("│ Verticals:  enterprise & ops · regulated verticals · science & formal         │")
w("│ Future 27+: robotics & XR · playable worlds · agent economies · evolving apps │")
w("└───────────────────────────────────────────────────────────────────────────────┘")
w("Cross-cuts at every level: evaluation · safety & security · governance & privacy · operations")
w("Research frontier: multimodal & omni · diffusion LMs · world models & VLA · continual & TTT · automated research")
w("```")
w("")
w("| Where | Topics |")
w("| --- | --- |")
for head, lvl, intro, ts in SECTIONS:
    if ts:
        w(f"| **{head}** | " + " · ".join(t["name"] + tier_tag(t) for t in ts) + " |")
w("")
w("## The engineering ladder, in one table")
w("")
w("| Rung | Named | Engineers | Question | Framing papers |")
w("| --- | --- | --- | --- | --- |")
for t in sorted([t for t in topics if t["dom"] == "ladder"], key=lambda t: t["rung"]):
    w(f"| {t['rung']}. **{t['name']}** | {t['era']} | {t['unit']} | {t['q']} | "
      + "; ".join(f"[{papers[k]['t'].split(':')[0]}]({papers[k]['u']})" for k in t["core"]) + " |")
w("")

for head, lvl, intro, ts in SECTIONS:
    w("#" * lvl + " " + head)
    w("")
    w(intro)
    w("")
    for t in ts:
        w("#" * (lvl + 1) + f" {t['name']}  ·  {TIER[t['tier']]}" + (f"  ·  rung {t['rung']}, {t['era']}" if t.get("rung") else ""))
        w("")
        w(f"**Question.** {t['q']}  ")
        w(f"**You have it when** {t['know'][0].lower() + t['know'][1:]}  ")
        if t["now"]:
            w(f"**Now (Nov 2026).** {t['now']}  ")
        if t["pre"]:
            w("**Needs.** " + " · ".join(by_id[p]["name"] for p in t["pre"]) + "  ")
        if t["post_"]:
            w("**Unlocks.** " + " · ".join(by_id[p]["name"] for p in t["post_"]) + "  ")
        w("")
        w("**Papers.**")
        w("")
        for k in t["core"]:
            w(f"- ★ {plink(k)}. {papers[k]['w']}")
        for k in t["more"]:
            w(f"- {plink(k)}. {papers[k]['w']}")
        w("")
        w("**Where it is taught.**")
        w("")
        for ty in types:
            rows = [r for r in t["res"] if src_by_id[r[0]]["type"] == ty["id"]]
            if not rows:
                continue
            w(f"- *{ty['name']}*")
            for r in rows:
                s = src_by_id[r[0]]
                part = f"[{r[1]}]({r[3]})" if len(r) > 3 else r[1]
                w(f"  - **[{s['name']}]({s['url']})** · {part} — {r[2]}")
        w("")
        bits = []
        if data["weekdirs"] and t["wk"]:
            bits.append("weeks " + ", ".join(map(str, t["wk"])))
        if data["chdirs"] and t["ch"]:
            bits.append("challenges " + ", ".join(t["ch"]))
        if bits:
            w(f"*Practised in the curriculum:* {' · '.join(bits)}")
            w("")

w("## Paper lineages")
w("")
w("How the load-bearing papers build on each other. The timeline view draws these as lines.")
w("")
for lid, name, desc, ks in LINEAGES:
    w(f"- **{name}.** {desc}  ")
    w("  " + " → ".join(f"[{short(k)}]({papers[k]['u']}) ({papers[k]['y']})" for k in ks))
w("")
w("## Eras and events")
w("")
for a, b, nm, desc in m.ERAS:
    w(f"- **{nm}** ({int(a)}–{int(b) - 1 if b == int(b) else int(b)}): {desc}")
w("")
w("Events on the timeline: " + " · ".join(f"{nm} ({y}-{int(mo):02d})" for y, mo, nm, _ in m.EVENTS) + ".")
w("")

LEVELS = {1: "intro", 2: "intermediate", 3: "advanced"}


def cell(x):
    return str(x).replace("|", "\\|")


def covers_of(s):
    return " · ".join(t["name"] for t in covered[s["id"]])


def marks(s):
    return ("★ " if s["pick"] else "") + ("🆕 " if s["isnew"] else "")


tname = lambda t: by_id[t]["name"]  # noqa: E731
w("## What people build with LLMs (November 2026)")
w("")
w("Application areas ranked by evidence of spend and adoption, not hype. **[P]** = read in the primary source · **[S]** = press or "
  "estimator figure · **[C]** = sources conflict. Sources: " + " · ".join(f"[{n}]({u})" for n, u in ucd.UC_SOURCES) + ".")
w("")
for h in ucd.HEADLINES:
    w(f"- {h}")
w("")
w("| # | Area | Maturity | The number that proves it | Leaders | The stack (map topics) | The hard part |")
w("| --- | --- | --- | --- | --- | --- | --- |")
for i, a in enumerate(ucd.USECASES, 1):
    w(f"| {i} | **{cell(a['name'])}** — {cell(a['what'])} | {a['maturity']} | {cell(a['stat'])} | {cell(a['leaders'])} | "
      f"{cell(', '.join(tname(t) for t in a['stack']))} | {cell(a['hard'])} |")
w("")
w("**How each is built:** " + " · ".join(f"{a['name']}: " + ", ".join(f"[{n}]({u})" for n, u in a["learn"]) for a in ucd.USECASES if a["learn"]) + ".")
w("")
w("**The Arab world (MENA).** " + ucd.MENA["adoption"] + " " + ucd.MENA["models"] + " " + " ".join(ucd.MENA["advice"]))
w("")
w("**What to build first to be employable or fundable:**")
w("")
for i, (h, d, ts) in enumerate(ucd.BUILD_FIRST, 1):
    w(f"{i}. **{h}.** {d} *Topics: {', '.join(tname(t) for t in ts)}.*")
w("")
w("## The startup radar (November 2026)")
w("")
w(ucd.RADAR_NOTE)
w("")
for h, d in ucd.THEMES:
    w(f"- **{h}.** {d}")
w("")
for gid, gn, gd in ucd.STARTUP_GROUPS:
    w(f"### {gn}")
    w("")
    w(gd)
    w("")
    w("| Company | What it does | Stage · numbers | Why it is rising | Map topics |")
    w("| --- | --- | --- | --- | --- |")
    for s_ in [x for x in ucd.STARTUPS if x["grp"] == gid]:
        nm = f"[{cell(s_['name'])}]({s_['url']})" if s_["url"] else f"**{cell(s_['name'])}**"
        w(f"| {nm} | {cell(s_['what'])} | {cell(s_['stage'])} | {cell(s_['why'])} | {cell(', '.join(tname(t) for t in s_['stack']))} |")
    w("")
w("### Open-source projects rising among builders")
w("")
w("| Project | What it is | Signal |")
w("| --- | --- | --- |")
for n, u, d, sig in ucd.OSS:
    w(f"| [{cell(n)}]({u}) | {cell(d)} | {cell(sig)} |")
w("")
w("### What these startups hire for")
w("")
for x in ucd.SKILLS:
    w(f"- {x}")
w("")
w("### Where to follow the frontier")
w("")
for n, u, d in ucd.FOLLOW:
    w(f"- [{n}]({u}): {d}")
w("")

w("## Skills & portfolio projects (November 2026)")
w("")
w(f"{len(lib_skills.SKILLS)} concrete engineering skills across {len(lib_skills.SKILL_TRACKS)} tracks, plus {len(lib_skills.PROJECTS)} non-toy portfolio and capstone projects.")
w("")
for tid_, tname_, _, tdesc in lib_skills.SKILL_TRACKS:
    w(f"### Skill track · {tname_}")
    w("")
    w(tdesc)
    w("")
    w("| Skill | Leverage | What you do | Proof of mastery | Stack | Map topics |")
    w("| --- | --- | --- | --- | --- | --- |")
    for sk in [x for x in lib_skills.SKILLS if x["track"] == tid_]:
        w(f"| **{cell(sk['name'])}** | {cell(lib_skills.SKILL_LEVELS[sk['level']][0])} | {cell(sk['what'])} | {cell(sk['proof'])} | {cell(', '.join(sk['stack']))} | {cell(', '.join(tname(t) for t in sk['topics']))} |")
    w("")
w("### Portfolio & mastery projects")
w("")
for tier_id, tier_nm, _, tier_desc in lib_skills.PROJECT_TIERS:
    w(f"#### {tier_nm}")
    w("")
    w(tier_desc)
    w("")
    for pr in [x for x in lib_skills.PROJECTS if x["tier"] == tier_id]:
        w(f"- **{pr['name']}** (~{pr['hours']} h) — {pr['tagline']} *Done when:* {pr['done']} *Break it:* {pr['break_it']}")
    w("")

w("## Industry: pace & outpace (November 2026)")
w("")
w(lib_industry.INDUSTRY_INTRO)
w("")
w("### Pace the industry (table stakes now)")
w("")
for sh in lib_industry.SHIFTS["pace"]:
    w(f"- **{sh['title']}.** {sh['summary']} *Why:* {sh['why']} ([{sh['source'][0]}]({sh['source'][1]}))")
w("")
w("### Outpace the industry (top-5% edge, 2026–2027)")
w("")
for sh in lib_industry.SHIFTS["outpace"]:
    w(f"- **{sh['title']}.** {sh['summary']} *Why:* {sh['why']} ([{sh['source'][0]}]({sh['source'][1]}))")
w("")
w("### Commoditizing / fading (don't over-invest)")
w("")
for sh in lib_industry.SHIFTS["fading"]:
    w(f"- **{sh['title']}.** {sh['why']}")
w("")
w("### Role archetypes & hiring bar")
w("")
w("| Role | Demand signal | What they own | Hiring bar |")
w("| --- | --- | --- | --- |")
for rl in lib_industry.ROLES:
    w(f"| **{cell(rl['name'])}** | {cell(rl['demand'])} | {cell(rl['owns'])} | {cell(rl['hiring_bar'])} |")
w("")
w("### Live vs. saturated benchmarks")
w("")
w("| Category | Live & load-bearing | Saturated / dead | Why |")
w("| --- | --- | --- | --- |")
for bm in lib_industry.BENCHMARKS:
    w(f"| [{cell(bm['cat'])}]({bm['url']}) | {cell(bm['live'])} | {cell(bm['dead'])} | {cell(bm['why'])} |")
w("")

w("## Products exploiting AI advancements (November 2026)")
w("")
w(f"{len(lib_products.PRODUCTS)} prominent products across {len(lib_products.PRODUCT_CATEGORIES)} categories — showing the exact AI breakthroughs under the hood and why they win.")
w("")
for cid, cname, _, cdesc in lib_products.PRODUCT_CATEGORIES:
    w(f"### {cname}")
    w("")
    w(cdesc)
    w("")
    w("| Product | Maker | Type | Advancements exploited | Engineering & product moat | Map topics |")
    w("| --- | --- | --- | --- | --- | --- |")
    for pd in [x for x in lib_products.PRODUCTS if x["cat"] == cid]:
        w(f"| [{cell(pd['name'])}]({pd['url']}) | {cell(pd['maker'])} | {cell(lib_products.PRODUCT_KINDS[pd['kind']])} | {cell(pd['tech'])} | {cell(pd['moat'])} | {cell(', '.join(tname(t) for t in pd['topics']))} |")
    w("")
w("## University courses")
w("")
w(f"{len(of_type('course'))} courses from {n_uni} universities. ★ = start here · 🆕 = new or newly public in 2025–26 · ▶ = lecture videos are public "
  "(sometimes from an earlier term than the one listed).")
w("")
for g in next(t for t in types if t["id"] == "course")["groups"]:
    rows = [s for s in of_type("course") if s["grp"] == g["id"]]
    w(f"### {g['name']}")
    w("")
    w("| Course | Taught by · term | Level | Covers | Where to stop |")
    w("| --- | --- | --- | --- | --- |")
    for s in rows:
        who = " · ".join(x for x in (s["by"], s["when"]) if x)
        w(f"| {marks(s)}[{cell(s['full'])}]({s['url']}){' ▶' if s['video'] else ''} | {cell(who)} | {LEVELS[s['level']]} | {cell(covers_of(s))} | {cell(s['stop'])} |")
    w("")

_fmt_label = {x[0]: x[1] for x in lib_books.FORMATS}
w("## The library: books, playbooks, guides & tutorials")
w("")
w(f"{len(of_type('book'))} books, living playbooks, guides, repo tutorials and paper walkthroughs on {len(lib_books.SHELVES)} shelves; "
  f"{n_free} are free online, legally, at the link (marked **free**). ★ = start here · 🆕 = published or newly revised in 2025–26.")
w("")
w("**If you read six:** " + " → ".join(f"{lab}: [{src_by_id[b]['title']}]({src_by_id[b]['url']})" for lab, b in lib_books.START_PATH) + ".")
w("")
w("**If you build six from scratch:** " + " → ".join(f"{lab}: [{src_by_id[b]['title']}]({src_by_id[b]['url']})" for lab, b in lib_books.BUILD_PATH) + ".")
w("")
for sid, sname, sdesc in lib_books.SHELVES:
    rows = [s for s in of_type("book") if s["grp"] == sid]
    if not rows:
        continue
    w(f"### {sname}")
    w("")
    w(sdesc)
    w("")
    w("| Title | Format | Authors · edition | Level | Covers | Where to start and stop |")
    w("| --- | --- | --- | --- | --- | --- |")
    for s in rows:
        flab = _fmt_label.get(s.get("fmt", "book"), "Book")
        w(f"| {marks(s)}[{cell(s['title'])}]({s['url']}){' · **free**' if s['free'] else ''} | {cell(flab)} | {cell(s['by'])} · {cell(s['when'])} | {LEVELS[s['level']]} | {cell(covers_of(s))} | {cell(s['stop'])} |")
    w("")

w("## Guides and feeds")
w("")
w("Videos and visual guides, open courses, essays and practitioner shelves, blogs and trackers. ★ = start here.")
w("")
for ty in types:
    if ty["id"] in ("course", "book"):
        continue
    for g in ty["groups"]:
        w(f"### {ty['name']} · {g['name']}")
        w("")
        if g["desc"]:
            w(g["desc"])
            w("")
        w("| Source | By · when | Covers | Where to stop |")
        w("| --- | --- | --- | --- |")
        for s in [s for s in of_type(ty["id"]) if s["grp"] == g["id"]]:
            who = " · ".join(x for x in (s["by"], s["when"]) if x)
            w(f"| {marks(s)}[{cell(s['full'])}]({s['url']}) | {cell(who)} | {cell(covers_of(s))} | {cell(s['stop'])} |")
        w("")

(HERE.parent / "RESOURCE-MAP.md").write_text("\n".join(out) + "\n")
print(f"index.html and RESOURCE-MAP.md written: {len(topics)} topics, {len(papers)} papers, {len(of_type('course'))} courses, "
      f"{len(of_type('book'))} books & tutorials, {n_other} guides and feeds, {len(LINEAGES)} lineages, "
      f"{len(lib_skills.SKILLS)} skills, {len(lib_skills.PROJECTS)} projects, {len(lib_products.PRODUCTS)} products")
