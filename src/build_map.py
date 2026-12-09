#!/usr/bin/env python3
"""Build AI Atlas (Field Map of AI & AI Engineering).

Reads
  VERSION               semantic version (e.g. 2.0.0)
  src/map_data.py       domains, topics, eras, lineages, papers and guides
  src/papers.json       core papers dataset
  src/lib_papers.py     extended papers catalogue
  src/lib_courses.py    university & platform courses
  src/lib_books.py      books, playbooks, guides & tutorials
  src/lib_book_deps.py  curated prerequisite & progression DAG across books
  src/lib_book_philosophy.py  philosophy of the field & reading lenses (Intuition · Rigor · Applications)
  src/lib_guides.py     videos, open courses, essays & feeds
  src/lib_apps.py       LLM application stack extensions
  src/lib_apps_v7.py    whole-field & frontier extensions
  src/lib_foundations.py expanded ML/DL/LM taxonomy, bases & classic papers
  src/lib_pioneers.py   pioneering figures by Atlas category
  src/book_covers.json  verified local cover thumbnails for Books & Tutorials
and writes
  index.html            the interactive visual atlas (self-contained, works offline)
  RESOURCE-MAP.md       the full text version, for reading in the repo

Run from anywhere:  python3 src/build_map.py
Check the links:    python3 src/verify_links.py arxiv | urls
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
VERSION = (ROOT / "VERSION").read_text().strip() if (ROOT / "VERSION").exists() else "3.0.0"
sys.path.insert(0, str(HERE))
import map_data as m  # noqa: E402
import lib_books  # noqa: E402
import lib_courses  # noqa: E402
import lib_guides  # noqa: E402
import lib_papers  # noqa: E402
import lib_apps  # noqa: E402
import lib_apps_v7  # noqa: E402
import lib_foundations  # noqa: E402
import lib_pioneers  # noqa: E402
import lib_book_deps  # noqa: E402
import lib_book_philosophy  # noqa: E402
import lib_triad  # noqa: E402
import lib_build  # noqa: E402
import lib_paper_orgs  # noqa: E402
import lib_uni_catalog  # noqa: E402
import lib_workbench  # noqa: E402
import lib_architectures  # noqa: E402
import lib_case_studies  # noqa: E402
import lib_playbooks  # noqa: E402
import manifest_writer  # noqa: E402
import lib_v5_books  # noqa: E402
import lib_v5_guides  # noqa: E402
import lib_v5_courses  # noqa: E402
import lib_v5_now  # noqa: E402
import lib_v5_pioneers  # noqa: E402
import lib_v52_review as _rv  # noqa: E402  (v5.2: review critique applied, Dec 2026)

ARABIC_DEDICATION_MD = (
    "> **علم ينتفع به، أحتسبه في ميزان حسنات أمي** — اللهم ارحم أمل عبدالرازق واغفر لها، "
    "وعافها واعفُ عنها، وأكرم نزلها، ووسّع مدخلها، واجعل قبرها روضةً من رياض الجنة، "
    "واجعل هذا العمل في ميزان حسناتها.\n>\n"
    "> *Beneficial knowledge (**ʿIlm Yuntafaʿu Bihi**), dedicated to my mother "
    "**Amal Abdelrazek (أمل عبدالرازق)** — may Allah have mercy on her, forgive her, and grant her Paradise.*"
)
import lib_hours  # noqa: E402

# ---- v3 Atlas: authoritative domain bases + expanded ML/DL/LM foundations -----
for _d in m.DOMAINS:
    _b = lib_foundations.DOMAIN_BASES.get(_d["id"])
    if _b:
        _d["base"] = _b["base"]
        _d["additive"] = _b["additive"]
        if "stages" in _b:
            _d["stages"] = _b["stages"]
for _tid, _upd in lib_foundations.EXISTING_UPDATES.items():
    _t = next(t for t in m.TOPICS if t["id"] == _tid)
    _t.update(_upd)
m.TOPICS.extend(lib_foundations.NEW_TOPICS)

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
# ---- v5.2 review overlay: new topics, merges (aliases), prerequisites, tiers, lenses ----
m.TOPICS.extend(_rv.TOPICS)
lib_foundations.STAGE_TOPIC_ORDER["ml"].insert(0, "pydata")
_tix = {t["id"]: t for t in m.TOPICS}
for _old, _new in _rv.ALIASES.items():
    if _old in _tix or _new not in _tix:
        sys.exit(f"lib_v52_review.ALIASES: {_old} must be gone and {_new} must exist")
for _tid, _mg in _rv.MERGE.items():
    _t = _tix[_tid]
    for _k in ("name", "q", "know"):
        if _k in _mg:
            _t[_k] = _mg[_k]
    _t["more"] = list(_t["more"]) + [k for k in _mg.get("more_add", []) if k not in list(_t["core"]) + list(_t["more"])]
    _t["pre"] = list(_t["pre"]) + [q for q in _mg.get("pre_add", []) if q not in _t["pre"]]
    _t["res"] = list(_t["res"]) + [r for r in _mg.get("res_add", []) if not any(x[0] == r[0] for x in _t["res"])]
    if _mg.get("now_add"):
        _t["now"] = (_t["now"] + " " if _t["now"] else "") + _mg["now_add"]
for _tid, _pre in _rv.PRE_SET.items():
    _tix[_tid]["pre"] = list(_pre)
for _tid, _add in _rv.PRE_ADD.items():
    _tix[_tid]["pre"] = list(_tix[_tid]["pre"]) + [q for q in _add if q not in _tix[_tid]["pre"]]
for _tid, _rows in _rv.RES_ADD.items():
    _tix[_tid]["res"] = list(_tix[_tid]["res"]) + [r for r in _rows if not any(x[0] == r[0] for x in _tix[_tid]["res"])]
for _tid, _tier in _rv.TIER_SET.items():
    _tix[_tid]["tier"] = _tier
for _tid, (_sid, _pil, _note) in _rv.TRIAD.items():
    _st = next(x for x in lib_triad.TOPICS_PHILOSOPHY["stages"] if x["id"] == _sid)
    _st["triad"][_pil].append(dict(id=_tid, note=_note))
# Sort ML, DL, LM by stage topic order and App by v7 order
for _dom_id, _ord in lib_foundations.STAGE_TOPIC_ORDER.items():
    _sub = [t for t in m.TOPICS if t["dom"] == _dom_id]
    _rk = {tid: i for i, tid in enumerate(_ord)}
    _first = m.TOPICS.index(_sub[0])
    _rest = [t for t in m.TOPICS if t["dom"] != _dom_id]
    _sub.sort(key=lambda t: _rk.get(t["id"], len(_rk)))
    m.TOPICS[:] = _rest[:_first] + _sub + _rest[_first:]
_app = [t for t in m.TOPICS if t["dom"] == "app"]
_rank = {tid: i for i, tid in enumerate(lib_apps_v7.ORDER)}
_first = m.TOPICS.index(_app[0])
_rest = [t for t in m.TOPICS if t["dom"] != "app"]
_app.sort(key=lambda t: _rank.get(t["id"], len(_rank)))
m.TOPICS[:] = _rest[:_first] + _app + _rest[_first:]
lib_papers.V4_PAPERS += lib_foundations.FOUNDATION_PAPERS + lib_apps.PAPERS + lib_apps_v7.PAPERS + lib_v5_now.PAPERS + _rv.PAPERS
# ---- v5.0 overlays: now notes, books, guides, courses, pioneers ----------------
for _tid, _now in lib_v5_now.NOW.items():
    _t = next((t for t in m.TOPICS if t["id"] == _tid), None)
    if _t is None:
        sys.exit(f"lib_v5_now.NOW: unknown topic {_tid}")
    _t["now"] = (_t["now"] + " " if _t["now"] else "") + _now
lib_books.BOOKS += lib_v5_books.BOOKS
lib_guides.GUIDES += lib_v5_guides.GUIDES
lib_triad.GUIDE_LENS_EXTRA.update(lib_v5_guides.GUIDE_LENS)
lib_pioneers.PIONEERS += lib_v5_pioneers.PIONEERS
for _pid, (_sid, _pil, _note) in lib_v5_pioneers.STAGE.items():
    _st = next((x for x in lib_triad.PIONEERS_PHILOSOPHY["stages"] if x["id"] == _sid), None)
    if _st is None or _pil not in _st["triad"]:
        sys.exit(f"lib_v5_pioneers.STAGE {_pid}: unknown stage {_sid} or pillar {_pil}")
    _st["triad"][_pil].append(dict(id=_pid, note=_note))
_V5_EXTRA_COVERS = {}
for _src_map in (lib_v5_books.EXTRA_COVERS, lib_v5_guides.EXTRA_COVERS, lib_v5_courses.EXTRA_COVERS):
    for _sid, _covs in _src_map.items():
        _V5_EXTRA_COVERS.setdefault(_sid, []).extend(_covs)
lib_guides.GUIDES += lib_apps.GUIDES + lib_apps_v7.GUIDES + _rv.GUIDES
lib_books.BOOKS += _rv.BOOKS
lib_triad.GUIDE_LENS_EXTRA.update(_rv.GUIDE_LENS)
lib_books.BOOKS += lib_apps.BOOKS
lib_courses.COURSES += lib_apps.COURSES + lib_uni_catalog.COURSES + lib_v5_courses.COURSES
_course_by_id = {c["id"]: c for c in lib_courses.COURSES}
_unit_errors = [f"UNITS for unknown course: {cid}" for cid in lib_uni_catalog.UNITS if cid not in _course_by_id]
for _cid, _units in lib_uni_catalog.UNITS.items():
    if _cid in _course_by_id and not _course_by_id[_cid].get("units"):
        _course_by_id[_cid]["units"] = list(_units)
import lib_build_sources  # noqa: E402  (Build lens: new from-scratch resources, Dec 2026)
lib_guides.GUIDES += lib_build_sources.GUIDES
lib_books.BOOKS += lib_build_sources.BOOKS
lib_courses.COURSES += lib_build_sources.COURSES
lib_book_deps.BOOK_DEPS += lib_build_sources.BOOK_DEPS
lib_book_deps.BOOK_DEPS += _rv.BOOK_DEPS

topics = m.TOPICS
by_id = {}
errors = list(_unit_errors)
for _t in topics:
    if _t["id"] in by_id:
        errors.append(f"duplicate topic id: {_t['id']}")
    by_id[_t["id"]] = _t
    if len(_t.get("name", "")) > 39:
        errors.append(f"topic {_t['id']}: name exceeds 39 chars ({len(_t['name'])}): {_t['name']!r}")
dom_by_id = {d["id"]: d for d in m.DOMAINS}
DOM_ORDER = ["ml", "dl", "lm", "llm", "ladder", "app", "x", "front"]

# Validate topic prerequisite DAG is acyclic
_t_adj = {tid: [] for tid in by_id}
_t_indeg = {tid: 0 for tid in by_id}
for _t in topics:
    for _p in _t["pre"]:
        if _p == _t["id"]:
            errors.append(f"{_t['id']}: self-prerequisite")
        elif _p in by_id:
            _t_adj[_p].append(_t["id"])
            _t_indeg[_t["id"]] += 1
_tq = [tid for tid, deg in _t_indeg.items() if deg == 0]
_tvis = 0
while _tq:
    _tu = _tq.pop()
    _tvis += 1
    for _tv in _t_adj[_tu]:
        _t_indeg[_tv] -= 1
        if _t_indeg[_tv] == 0:
            _tq.append(_tv)
if _tvis != len(by_id):
    _tcyc = sorted(tid for tid, deg in _t_indeg.items() if deg > 0)
    errors.append(f"topic prerequisites contain cycle(s): {_tcyc}")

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
SHORT = {**SHORT_MORE, **m.SHORT, **lib_papers.V4_SHORT, **lib_apps_v7.SHORT, **lib_foundations.FOUNDATION_SHORT}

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
for lid, name, desc, ks in list(m.LINEAGES) + NEW_LINES + list(lib_foundations.FOUNDATION_LINEAGES):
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
_REG_ORDER = {rid: i for i, (rid, _) in enumerate(lib_courses.REGIONS)}
# a university with three or more courses gets its own section: by region, then most courses first
own = sorted([u for u in lib_courses.UNIS if n_at[u] >= 3], key=lambda u: (_REG_ORDER[lib_courses.UNIS[u][2]], -n_at[u], list(lib_courses.UNIS).index(u)))
course_groups = (
    [dict(id=u, name=lib_courses.UNIS[u][0], desc="", kind="university") for u in own]
    + [dict(id="r-" + rid, name=rname, desc="", kind="university") for rid, rname in lib_courses.REGIONS]
    + [dict(id=pid, name=pname, desc=pdesc, kind="thirdparty") for pid, pname, pdesc in lib_courses.PROVIDERS]
)
_non_uni_tax = list(lib_courses.NON_UNI_TAXONOMY)
_non_uni_cat_ids = {x[0] for x in _non_uni_tax}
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
        cat = c.get("cat") or lib_courses.EXISTING_NON_UNI_CAT.get(c["id"])
        if cat not in _non_uni_cat_ids:
            errors.append(f"course {c['id']}: invalid/missing non-uni category {cat!r}")
        c["cat"] = cat
    sources.append(c)
_book_fmts = {x[0] for x in lib_books.FORMATS}
_covers_file = HERE / "book_covers.json"
_book_covers = json.loads(_covers_file.read_text()) if _covers_file.exists() else {}
for b in lib_books.BOOKS:
    years = re.findall(r"\b(?:19|20)\d\d\b", b["when"])
    fmt = b.get("fmt", "book")
    if fmt not in _book_fmts:
        errors.append(f"book {b['id']}: unknown format {fmt}")
    cov_rel = _book_covers.get(b["id"])
    sources.append(dict(b, fmt=fmt, full=b["title"], year=years[-1] if years else "", video=False,
                        **({"cover": cov_rel} if cov_rel and (ROOT / cov_rel).exists() else {})))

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
for _sid, _covs in _V5_EXTRA_COVERS.items():
    if _sid not in src_by_id:
        errors.append(f"v5 EXTRA_COVERS: unknown source {_sid}")
        continue
    src_by_id[_sid].setdefault("covers", []).extend(tuple(c) for c in _covs)
for t in topics:
    t["res"] = [tuple(r) for r in t["res"]]
for s in sources:
    for cov in s.pop("covers", []):
        if cov[0] not in by_id:
            errors.append(f"{s['id']}: covers unknown topic {cov[0]}")
        elif not any(r[0] == s["id"] for r in by_id[cov[0]]["res"]):
            by_id[cov[0]]["res"].append((s["id"],) + tuple(cov[1:]))
for _tid, _sids in _rv.DROP_RES.items():  # v5.2 review: stale or off-topic placements
    _miss = [x for x in _sids if not any(r[0] == x for r in by_id[_tid]["res"])]
    errors += [f"DROP_RES {_tid}: {x} is not placed there" for x in _miss]
    by_id[_tid]["res"] = [r for r in by_id[_tid]["res"] if r[0] not in _sids]

# ---- school profiles: what each university focuses on --------------------------
def _norm_code(x):
    return re.sub(r"[^a-z0-9]", "", str(x).lower())


errors += [f"profile for unknown university: {u}" for u in lib_uni_catalog.PROFILES if u not in lib_courses.UNIS]
uni_profiles = []
for u, (uname, ushort, region) in lib_courses.UNIS.items():
    if not n_at[u]:
        continue
    prof = lib_uni_catalog.PROFILES.get(u, {})
    mine = [c for c in lib_courses.COURSES if c.get("kind", "university") == "university" and c["unikey"] == u]
    path = []
    for code in prof.get("path", []):
        hit = next((c for c in mine if _norm_code(code) in (_norm_code(c["code"]), _norm_code(c["id"]), _norm_code(c["title"]))), None)
        if hit is None:
            hit = next((c for c in mine if _norm_code(code) and _norm_code(code) in _norm_code(c["code"])), None)
        if hit is None:
            errors.append(f"profile {u}: path course not found: {code}")
        else:
            path.append([code, hit["id"]])
    uni_profiles.append(dict(id=u, name=uname, short=ushort, region=region, focus=prof.get("focus", ""),
                             strengths=list(prof.get("strengths", [])), catalog=prof.get("catalog", ""), path=path))

# ---- checks: every reference must resolve ------------------------------------
for t in topics:
    errors += [f"{t['id']}: unknown topic in pre: {p}" for p in t["pre"] if p not in by_id]
    errors += [f"{t['id']}: unknown paper: {p}" for p in t["core"] + t["more"] if p not in papers]
    errors += [f"{t['id']}: unknown source: {r[0]}" for r in t["res"] if r[0] not in src_by_id]
errors += [f"start path: unknown book {b}" for _, b in lib_books.START_PATH if b not in src_by_id]
errors += [f"build path: unknown book {b}" for _, b in lib_books.BUILD_PATH if b not in src_by_id]
errors += [f"app path: unknown source {b}" for _, b in _rv.APP_PATH if b not in src_by_id]
if errors:
    sys.exit("\n".join(errors))

for t in topics:  # within a topic, sources read in type order
    t["res"].sort(key=lambda r: type_order[src_by_id[r[0]]["type"]])

covered = {s["id"]: [t for t in topics if any(r[0] == s["id"] for r in t["res"])] for s in sources}
unplaced = [sid for sid, ts in covered.items() if not ts]
if unplaced:
    sys.exit("sources that no topic cites: " + ", ".join(unplaced))
for t in topics:  # v5.2 review: background reading stays visible but does not count toward the floor
    _bg = set(_rv.BACKGROUND.get(t["id"], []))
    _miss = _bg - {r[0] for r in t["res"]}
    if _miss:
        sys.exit(f"BACKGROUND {t['id']}: not placed there: {sorted(_miss)}")
    t["bg"] = [r for r in t["res"] if r[0] in _bg]
    t["res"] = [r for r in t["res"] if r[0] not in _bg]
for s in sources:  # a source's colour is the domain it covers most
    if not s.get("dom"):
        n = Counter(t["dom"] for t in covered[s["id"]])
        s["dom"] = max(DOM_ORDER, key=lambda d: (n[d], -DOM_ORDER.index(d)))

# Only the papers the map uses are published.
used = [k for t in topics for k in t["core"] + t["more"]]
papers = {k: papers[k] for k in dict.fromkeys(used)}
# Enforce 36/36 monthly cadence across 2024-01..2026-12
_ym_cnt = Counter()
_mo_bad = []
for _pk, _po in papers.items():
    if _po["y"] in (2024, 2025, 2026):
        _mo = _po.get("m")
        if not isinstance(_mo, int) or not (1 <= _mo <= 12):
            _mo_bad.append(f"paper {_pk} ({_po['y']}): requires integer month 1..12, got {_mo!r}")
        else:
            _ym_cnt[(_po["y"], _mo)] += 1
for _yr in (2024, 2025, 2026):
    for _mo in range(1, 13):
        if _ym_cnt[(_yr, _mo)] < 1:
            _mo_bad.append(f"monthly history gap: missing papers for {_yr}-{_mo:02d}")
if _mo_bad:
    sys.exit("\n".join(_mo_bad))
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

# ---- pioneers validation + verified local portraits --------------------------
_pphotos_file = HERE / "pioneer_photos.json"
_pioneer_photos = json.loads(_pphotos_file.read_text()) if _pphotos_file.exists() else {}
_pio_bad = []
_pio_ids = set()
pioneers = []
for _p in lib_pioneers.PIONEERS:
    if _p["id"] in _pio_ids:
        _pio_bad.append(f"duplicate pioneer id: {_p['id']}")
    _pio_ids.add(_p["id"])
    if _p["dom"] not in dom_by_id:
        _pio_bad.append(f"pioneer {_p['id']}: unknown domain {_p['dom']}")
    _pio_bad += [f"pioneer {_p['id']}: unknown topic {t}" for t in _p["topics"] if t not in by_id]
    _pio_bad += [f"pioneer {_p['id']}: unknown paper {k}" for k in _p["papers"] if k not in papers]
    _pio_bad += [f"pioneer {_p['id']}: unknown source {s}" for s in _p["sources"] if s not in src_by_id]
    _photo_rel = _pioneer_photos.get(_p["id"])
    pioneers.append(dict(_p, **({"photo": _photo_rel} if _photo_rel and (ROOT / _photo_rel).exists() else {})))
if _pio_bad:
    sys.exit("\n".join(_pio_bad))

# ---- book dependency DAG validation ------------------------------------------
_book_ids = {s["id"] for s in sources if s["type"] == "book"}
_bdep_bad = []
_bdep_seen = set()
_adj = {bid: [] for bid in _book_ids}
_indeg = {bid: 0 for bid in _book_ids}
for _a, _b, _why in lib_book_deps.BOOK_DEPS:
    if _a not in _book_ids:
        _bdep_bad.append(f"book_deps: unknown prereq book {_a}")
        continue
    if _b not in _book_ids:
        _bdep_bad.append(f"book_deps: unknown target book {_b}")
        continue
    if _a == _b:
        _bdep_bad.append(f"book_deps: self-loop on {_a}")
        continue
    if (_a, _b) in _bdep_seen:
        _bdep_bad.append(f"book_deps: duplicate edge {_a} -> {_b}")
        continue
    _bdep_seen.add((_a, _b))
    _adj[_a].append(_b)
    _indeg[_b] += 1
# Cycle check (Kahn's topological sort)
_q = [bid for bid, d in _indeg.items() if d == 0]
_vis = 0
while _q:
    _u = _q.pop()
    _vis += 1
    for _v in _adj[_u]:
        _indeg[_v] -= 1
        if _indeg[_v] == 0:
            _q.append(_v)
if _vis != len(_book_ids):
    _cyc = sorted(bid for bid, d in _indeg.items() if d > 0)
    _bdep_bad.append(f"book_deps: cycle detected involving {_cyc}")
_orphan_books = sorted(bid for bid in _book_ids if not _adj[bid] and not any(_b == bid for _, _b, _ in lib_book_deps.BOOK_DEPS))
if _orphan_books:
    _bdep_bad.append(f"book_deps: disconnected books {_orphan_books}")
if _bdep_bad:
    sys.exit("\n".join(_bdep_bad))

# ---- book philosophy & cross-Atlas Triad validation --------------------------
_REQ_PILLARS = list(lib_build.PILLAR_ORDER)

# Every Philosophy & Lenses dict gains the Build pillar here; the curated three-lens dicts stay untouched.
PHIL = {
    "books": lib_build.apply_build_lens(lib_book_philosophy.BOOK_PHILOSOPHY, "books"),
    "courses": lib_build.apply_build_lens(lib_triad.COURSES_PHILOSOPHY, "courses"),
    "guides": lib_build.apply_build_lens(lib_triad.GUIDES_PHILOSOPHY, "guides"),
    "papers": lib_build.apply_build_lens(lib_triad.PAPERS_PHILOSOPHY, "papers"),
    "topics": lib_build.apply_build_lens(lib_triad.TOPICS_PHILOSOPHY, "topics"),
    "pioneers": lib_build.apply_build_lens(lib_triad.PIONEERS_PHILOSOPHY, "pioneers"),
}
# The site-wide pillar list: the three v5 pillars with Build inserted after Systems & Models.
TRIAD_PILLARS = [dict(p) for p in lib_triad.PILLARS]
TRIAD_PILLARS.insert(next(i + 1 for i, p in enumerate(TRIAD_PILLARS) if p["id"] == "systems"), dict(
    id="build", name="Build", short="From scratch & projects", color=lib_build.BUILD_COLOR,
    desc="Rebuild it to understand it: from-scratch repos, puzzles, graded assignments and single-mechanism exercises such as writing backprop or attention by hand."))
assert [p["id"] for p in TRIAD_PILLARS] == _REQ_PILLARS, [p["id"] for p in TRIAD_PILLARS]


def _validate_philosophy(name, phil, valid_ids, require_all=False):
    bad = []
    if not isinstance(phil, dict):
        return [f"{name}: must be a dict"]
    for _k in ("intro", "pillars", "stages"):
        if _k not in phil:
            bad.append(f"{name}: missing top-level key '{_k}'")
    _intro = phil.get("intro") or {}
    for _k in ("title", "subtitle", "quote"):
        if not _intro.get(_k):
            bad.append(f"{name}.intro: missing '{_k}'")
    _pillars = phil.get("pillars") or []
    _pillar_ids = [p.get("id") for p in _pillars if isinstance(p, dict)]
    if _pillar_ids != _REQ_PILLARS:
        bad.append(f"{name}.pillars: expected IDs {_REQ_PILLARS}, got {_pillar_ids}")
    _stages = phil.get("stages") or []
    if not _stages:
        bad.append(f"{name}.stages: must be non-empty")
    _stage_ids = set()
    _all_seen = set()
    for _st in _stages:
        _sid = _st.get("id", "<missing>")
        if _sid in _stage_ids:
            bad.append(f"{name}: duplicate stage id '{_sid}'")
        _stage_ids.add(_sid)
        if _st.get("dom") not in dom_by_id:
            bad.append(f"{name} stage '{_sid}': unknown domain '{_st.get('dom')}'")
        _triad = _st.get("triad")
        if not isinstance(_triad, dict):
            bad.append(f"{name} stage '{_sid}': missing triad dict")
            continue
        _seen_in_stage = set()
        for _pid in _REQ_PILLARS:
            if _pid not in _triad or not isinstance(_triad[_pid], list):
                bad.append(f"{name} stage '{_sid}': missing pillar list '{_pid}'")
                continue
            for _item in _triad[_pid]:
                _iid = _item.get("id") if isinstance(_item, dict) else None
                if _iid not in valid_ids:
                    bad.append(f"{name} stage '{_sid}' ({_pid}): unknown id '{_iid}'")
                elif _iid in _seen_in_stage:
                    bad.append(f"{name} stage '{_sid}': duplicate id '{_iid}' within same stage")
                else:
                    _seen_in_stage.add(_iid)
                    _all_seen.add(_iid)
                if not (isinstance(_item, dict) and _item.get("note")):
                    bad.append(f"{name} stage '{_sid}' ({_pid}): id '{_iid}' missing note")
    if require_all:
        _missing = sorted(set(valid_ids) - _all_seen)
        if _missing:
            bad.append(f"{name}: missing required IDs {_missing}")
    return bad


_course_ids = {s["id"] for s in sources if s["type"] == "course"}
_guide_ids = {s["id"] for s in sources if s["type"] not in ("course", "book")}
_topic_ids = set(by_id.keys())
_paper_ids = set(papers.keys())

_phil = PHIL["books"]
_phil_bad = []
_phil_bad += _validate_philosophy("book_philosophy", PHIL["books"], _book_ids)
_phil_bad += _validate_philosophy("courses_philosophy", PHIL["courses"], _course_ids)
_phil_bad += _validate_philosophy("guides_philosophy", PHIL["guides"], _guide_ids)
_phil_bad += _validate_philosophy("papers_philosophy", PHIL["papers"], _paper_ids)
_phil_bad += _validate_philosophy("topics_philosophy", PHIL["topics"], _topic_ids, require_all=True)
_phil_bad += _validate_philosophy("pioneers_philosophy", PHIL["pioneers"], _pio_ids, require_all=True)
for _cid, _l in lib_triad.COURSE_LENS_EXTRA.items():
    if _cid not in _course_ids or _l not in _REQ_PILLARS:
        _phil_bad.append(f"COURSE_LENS_EXTRA invalid entry: {_cid}={_l}")
for _gid, _l in lib_triad.GUIDE_LENS_EXTRA.items():
    if _gid not in _guide_ids or _l not in _REQ_PILLARS:
        _phil_bad.append(f"GUIDE_LENS_EXTRA invalid entry: {_gid}={_l}")
if _phil_bad:
    sys.exit("\n".join(_phil_bad))

# ---- Build view: exercises, projects and routes ------------------------------
_stage_ids_all = {x[0] for x in lib_triad.STAGE_META}
_src_ids_all = {x["id"] for x in sources}
_build_bad = []
_seen_build = set()


def _check_ref(where, r):
    if not (r in _src_ids_all or r in papers or r in by_id or re.match(r"https?://", str(r))):
        _build_bad.append(f"{where}: unknown ref '{r}'")


for _kind, _rows, _req in (
    ("exercise", lib_build.EXERCISES, ("id", "stage", "title", "topics", "level", "minutes", "build", "done_when", "refs")),
    ("project", lib_build.PROJECTS, ("id", "stage", "title", "topics", "level", "hours", "build", "milestones", "done_when", "refs")),
    ("route", lib_build.ROUTES, ("id", "stage", "name", "for", "duration", "steps")),
):
    for _x in _rows:
        _w = f"build {_kind} '{_x.get('id')}'"
        for _k in _req:
            if not _x.get(_k):
                _build_bad.append(f"{_w}: missing '{_k}'")
        if _x.get("id") in _seen_build:
            _build_bad.append(f"{_w}: duplicate id")
        _seen_build.add(_x.get("id"))
        for _sid in [_x.get("stage")] + list(_x.get("stages", [])):
            if _sid not in _stage_ids_all:
                _build_bad.append(f"{_w}: unknown stage '{_sid}'")
        if _kind != "route" and _x.get("level") not in (1, 2, 3):
            _build_bad.append(f"{_w}: level must be 1–3")
        for _t in _x.get("topics", []):
            if _t not in by_id:
                _build_bad.append(f"{_w}: unknown topic '{_t}'")
        for _r in _x.get("refs", []):
            _check_ref(_w, _r)
        for _st in _x.get("steps", []):
            if not (_st.get("label") and _st.get("do")):
                _build_bad.append(f"{_w}: step missing label/do")
            if _st.get("ref"):
                _check_ref(_w, _st["ref"])
if _build_bad:
    sys.exit("\n".join(_build_bad))

# Attach .triad lens ("intuition" | "rigor" | "build" | "applications") to 100% of topics, pioneers, sources, and papers
_book_lens = lib_triad.extract_lens_map(PHIL["books"])
_course_lens = {**lib_triad.COURSE_LENS_EXTRA, **lib_triad.extract_lens_map(PHIL["courses"])}
_guide_lens = {**lib_triad.GUIDE_LENS_EXTRA, **lib_triad.extract_lens_map(PHIL["guides"])}
_paper_lens_curated = lib_triad.extract_lens_map(PHIL["papers"])
_topic_lens = lib_triad.extract_lens_map(PHIL["topics"])
_pioneer_lens = lib_triad.extract_lens_map(PHIL["pioneers"])

for _t in topics:
    _t["triad"] = _topic_lens[_t["id"]]
for _p in pioneers:
    _p["triad"] = _pioneer_lens[_p["id"]]
for _s in sources:
    _sid, _ty = _s["id"], _s["type"]
    if _ty == "book":
        if _sid in _book_lens:
            _s["triad"] = _book_lens[_sid]
        elif _s.get("triad") in _REQ_PILLARS:
            pass
        elif _s.get("fmt") in ("repo", "playbook", "tutorial") or _s.get("grp") in ("aie", "agents", "systems"):
            _s["triad"] = "production"
        elif _s.get("grp") in ("math", "safety", "ml", "rl"):
            _s["triad"] = "systems"
        else:
            _s["triad"] = "foundations"
    elif _ty == "course":
        if _sid in _course_lens:
            _s["triad"] = _course_lens[_sid]
        elif _s.get("triad") in _REQ_PILLARS:
            pass
        else:
            _s["triad"] = "systems" if _s.get("level", 2) == 3 else "production" if _s.get("kind") == "thirdparty" else "foundations"
    else:
        _s["triad"] = _guide_lens.get(_sid, "foundations" if _ty == "video" else "systems" if _ty == "feed" else "production")
for _pk, _po in papers.items():
    _htid = home[_pk][0] if _pk in home else ""
    _po["triad"] = lib_triad.classify_paper_lens(_pk, _po, _htid, _paper_lens_curated)

# ---- paper institution / lab affiliations validation -------------------------
_reg_ids = {rid for rid, _, _ in lib_paper_orgs.PAPER_REGIONS}
_org_meta = {
    oid: dict(id=oid, name=nm, short=sh, kind=kd, region=reg, color=col)
    for oid, nm, sh, kd, reg, col in lib_paper_orgs.PAPER_ORGS
}
_org_bad = [
    f"paper_orgs: org '{oid}' has unknown region '{m['region']}'"
    for oid, m in _org_meta.items() if m["region"] not in _reg_ids
]
for _pk, _oids in lib_paper_orgs.PAPER_AFFILIATIONS.items():
    if _pk not in papers:
        _org_bad.append(f"paper_orgs: unknown paper key '{_pk}'")
        continue
    if not _oids:
        continue
    _clean = []
    for _oid in _oids:
        if _oid not in _org_meta:
            _org_bad.append(f"paper_orgs: paper '{_pk}' references unknown org '{_oid}'")
        elif _oid not in _clean:
            _clean.append(_oid)
    if _clean:
        papers[_pk]["o"] = _clean
for _pk, (_kd, _regs) in getattr(lib_paper_orgs, "PAPER_FALLBACK_ORIGIN", {}).items():
    if _pk not in papers:
        _org_bad.append(f"paper_fallback_origin: unknown paper key '{_pk}'")
        continue
    if _kd not in ("", "company", "university", "joint"):
        _org_bad.append(f"paper_fallback_origin: paper '{_pk}' invalid kind '{_kd}'")
    for _r in _regs:
        if _r not in _reg_ids:
            _org_bad.append(f"paper_fallback_origin: paper '{_pk}' unknown region '{_r}'")
    if _kd:
        papers[_pk]["ok"] = _kd
    if _regs:
        papers[_pk]["or"] = list(dict.fromkeys(_regs))
if _org_bad:
    sys.exit("\n".join(_org_bad))
_org_cnt = Counter(_oid for _p in papers.values() for _oid in _p.get("o", []))
paper_orgs = [dict(_org_meta[oid], n=_org_cnt[oid]) for oid, *_ in lib_paper_orgs.PAPER_ORGS if _org_cnt[oid] > 0]
paper_regions = [dict(id=rid, name=nm, color=col) for rid, nm, col in lib_paper_orgs.PAPER_REGIONS]

# ---- v5.0.0: Workbench, AI Architectures, Case Studies & Playbooks -----------
_v5_bad = []
for _wt in lib_workbench.WORKBENCH_TOOLS:
    for _tid in _wt.get("topics", []):
        if _tid not in by_id:
            _v5_bad.append(f"workbench '{_wt.get('id')}': unknown topic '{_tid}'")

_acat_ids = {cid for cid, _, _ in lib_architectures.ARCH_CATEGORIES}
_arch_ids = set()
for _am in lib_architectures.ARCHITECTURES:
    _aid = _am.get("id")
    if not _aid or _aid in _arch_ids:
        _v5_bad.append(f"architectures duplicate/missing id: {_aid}")
        continue
    _arch_ids.add(_aid)
    if _am.get("category") not in _acat_ids:
        _v5_bad.append(f"architecture '{_aid}': unknown category '{_am.get('category')}'")
    if _am.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"architecture '{_aid}': invalid triad '{_am.get('triad')}'")
    _v5_bad += [f"architecture '{_aid}': unknown topic '{_tid}'" for _tid in _am.get("topics", []) if _tid not in by_id]

_comp_ids = set()
for _cm in lib_architectures.COMPANY_MATRIX:
    _cid = _cm.get("id")
    if not _cid or _cid in _comp_ids:
        _v5_bad.append(f"company_matrix duplicate/missing id: {_cid}")
        continue
    _comp_ids.add(_cid)
    if _cm.get("arch_id") not in _arch_ids:
        _v5_bad.append(f"company_matrix '{_cid}': unknown arch_id '{_cm.get('arch_id')}'")
    if _cm.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"company_matrix '{_cid}': invalid triad '{_cm.get('triad')}'")
    _v5_bad += [f"company_matrix '{_cid}': unknown topic '{_tid}'" for _tid in _cm.get("topics", []) if _tid not in by_id]

_bp_ids = set()
for _bp in lib_architectures.PRODUCTION_BLUEPRINTS:
    _bid = _bp.get("id")
    if not _bid or _bid in _bp_ids:
        _v5_bad.append(f"blueprints duplicate/missing id: {_bid}")
        continue
    _bp_ids.add(_bid)
    if _bp.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"blueprint '{_bid}': invalid triad '{_bp.get('triad')}'")
    if not _bp.get("sections") or not _bp.get("template_markdown"):
        _v5_bad.append(f"blueprint '{_bid}': missing sections or template_markdown")
    _v5_bad += [f"blueprint '{_bid}': unknown topic '{_tid}'" for _tid in _bp.get("topics", []) if _tid not in by_id]

_cs_cat_ids = {cid for cid, _, _ in lib_case_studies.CASE_STUDY_CATEGORIES}
_cs_ids = set()
for _cs in lib_case_studies.CASE_STUDIES:
    _cid = _cs.get("id")
    if not _cid or _cid in _cs_ids:
        _v5_bad.append(f"case_studies duplicate/missing id: {_cid}")
        continue
    _cs_ids.add(_cid)
    if _cs.get("category") not in _cs_cat_ids:
        _v5_bad.append(f"case_study '{_cid}': unknown category '{_cs.get('category')}'")
    if _cs.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"case_study '{_cid}': invalid triad '{_cs.get('triad')}'")
    if _cs.get("arch_id") and _cs.get("arch_id") not in _arch_ids:
        _v5_bad.append(f"case_study '{_cid}': unknown arch_id '{_cs.get('arch_id')}'")
    _v5_bad += [f"case_study '{_cid}': unknown topic '{_tid}'" for _tid in _cs.get("topics", []) if _tid not in by_id]

_pe_ids = set()
for _pe in lib_case_studies.PLATFORM_EVOLUTIONS:
    _pid = _pe.get("id")
    if not _pid or _pid in _pe_ids:
        _v5_bad.append(f"platform_evolutions duplicate/missing id: {_pid}")
        continue
    _pe_ids.add(_pid)
    if _pe.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"platform_evolution '{_pid}': invalid triad '{_pe.get('triad')}'")
    _v5_bad += [f"platform_evolution '{_pid}': unknown topic '{_tid}'" for _tid in _pe.get("topics", []) if _tid not in by_id]

_anat = lib_case_studies.RFC_ANATOMY
if not isinstance(_anat, dict) or len(_anat.get("sections", [])) != 7:
    _v5_bad.append("RFC_ANATOMY must have exactly 7 sections")

_phase_ids = {pid for pid, _, _ in lib_playbooks.TECHNIQUE_PHASES}
_tech_ids = set()
for _tc in lib_playbooks.TECHNIQUES:
    _tcid = _tc.get("id")
    if not _tcid or _tcid in _tech_ids:
        _v5_bad.append(f"techniques duplicate/missing id: {_tcid}")
        continue
    _tech_ids.add(_tcid)
    if _tc.get("phase") not in _phase_ids:
        _v5_bad.append(f"technique '{_tcid}': unknown phase '{_tc.get('phase')}'")
    if _tc.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"technique '{_tcid}': invalid triad '{_tc.get('triad')}'")
    _v5_bad += [f"technique '{_tcid}': unknown topic '{_tid}'" for _tid in _tc.get("topics", []) if _tid not in by_id]

_dec_ids = set()
for _dp in lib_playbooks.DECISION_PLAYBOOKS:
    _dpid = _dp.get("id")
    if not _dpid or _dpid in _dec_ids:
        _v5_bad.append(f"decision_playbooks duplicate/missing id: {_dpid}")
        continue
    _dec_ids.add(_dpid)
    if _dp.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"decision '{_dpid}': invalid triad '{_dp.get('triad')}'")
    _v5_bad += [f"decision '{_dpid}': unknown topic '{_tid}'" for _tid in _dp.get("topics", []) if _tid not in by_id]

_bm_ids = set()
for _bm in lib_playbooks.ROADMAP_BENCHMARKS:
    _bid = _bm.get("id")
    if not _bid or _bid in _bm_ids:
        _v5_bad.append(f"benchmarks duplicate/missing id: {_bid}")
        continue
    _bm_ids.add(_bid)
    _v5_bad += [f"benchmark '{_bid}': unknown topic '{_tid}'" for _tid in _bm.get("topics", []) if _tid not in by_id]

_trk_ids = set()
for _rk in lib_playbooks.ROLE_TRACKS:
    _rid = _rk.get("id")
    if not _rid or _rid in _trk_ids:
        _v5_bad.append(f"role_tracks duplicate/missing id: {_rid}")
        continue
    _trk_ids.add(_rid)
    if _rk.get("triad") not in _REQ_PILLARS:
        _v5_bad.append(f"role_track '{_rid}': invalid triad '{_rk.get('triad')}'")
    for _ms in _rk.get("milestones", []):
        _v5_bad += [f"track '{_rid}' step {_ms.get('step')}: unknown topic '{x}'" for x in _ms.get("topics", []) if x not in by_id]
        _v5_bad += [f"track '{_rid}' step {_ms.get('step')}: unknown technique '{x}'" for x in _ms.get("techniques", []) if x not in _tech_ids]
        _v5_bad += [f"track '{_rid}' step {_ms.get('step')}: unknown case_study '{x}'" for x in _ms.get("case_studies", []) if x not in _cs_ids]
        _v5_bad += [f"track '{_rid}' step {_ms.get('step')}: unknown book '{x}'" for x in _ms.get("books", []) if x not in _book_ids]
        _v5_bad += [f"track '{_rid}' step {_ms.get('step')}: unknown course '{x}'" for x in _ms.get("courses", []) if x not in _course_ids]

if _v5_bad:
    sys.exit("\n".join(_v5_bad))

workbench = dict(
    meta=dict(lib_workbench.WORKBENCH_META),
    rungs=[list(x) for x in lib_workbench.LADDER_RUNGS],
    tools=list(lib_workbench.WORKBENCH_TOOLS),
)
architectures = dict(
    categories=[list(x) for x in lib_architectures.ARCH_CATEGORIES],
    models=list(lib_architectures.ARCHITECTURES),
    companies=list(lib_architectures.COMPANY_MATRIX),
    blueprints=list(lib_architectures.PRODUCTION_BLUEPRINTS),
)
case_studies = dict(
    categories=[list(x) for x in lib_case_studies.CASE_STUDY_CATEGORIES],
    studies=list(lib_case_studies.CASE_STUDIES),
    platform_evolutions=list(lib_case_studies.PLATFORM_EVOLUTIONS),
    anatomy=dict(_anat),
)
playbooks = dict(
    phases=[list(x) for x in lib_playbooks.TECHNIQUE_PHASES],
    techniques=list(lib_playbooks.TECHNIQUES),
    decisions=list(lib_playbooks.DECISION_PLAYBOOKS),
    benchmarks=list(lib_playbooks.ROADMAP_BENCHMARKS),
    tracks=list(lib_playbooks.ROLE_TRACKS),
)
non_uni_taxonomy = [
    dict(id=a, name=b, short=c, color=d, desc=e, best_for=f)
    for a, b, c, d, e, f in _non_uni_tax
]
# ---- hours to finish: two numbers per source, a reading time per paper, totals per route --------
_hours_err = [f"hours research for unknown source: {k}" for k in lib_hours.RESEARCH if k not in {s["id"] for s in sources}]
_hours_err += [f"paper pages for unknown paper: {k}" for k in lib_hours.PAPER_PAGES if k not in papers]
for _s in sources:
    _s.update(lib_hours.source_hours(_s))
    if not _s.get("ongoing") and not (_s["h"] and 0 < _s["h"][0] <= _s["h"][1]):
        _hours_err.append(f"bad hours for {_s['id']}: {_s.get('h')}")
for _k in papers:
    papers[_k]["h"] = lib_hours.paper_hours(_k)
for _x in lib_build.EXERCISES:
    _x["h"] = lib_hours.exercise_hours(_x["minutes"]) or _hours_err.append(f"exercise {_x['id']}: unreadable minutes {_x['minutes']!r}")
for _x in lib_build.PROJECTS:
    _x["h"] = lib_hours.project_hours(_x["hours"]) or _hours_err.append(f"project {_x['id']}: unreadable hours {_x['hours']!r}")
for _x in lib_build.ROUTES:
    _x["h"] = lib_hours.route_hours(_x.get("duration")) or _hours_err.append(f"route {_x['id']}: unreadable duration {_x.get('duration')!r}")
if _hours_err:
    sys.exit("\n".join(_hours_err))

data = dict(
    version=f"v{VERSION}",
    updated=m.UPDATED,
    domains=m.DOMAINS,
    types=types,
    sources=sources,
    startpath=[list(x) for x in lib_books.START_PATH],
    buildpath=[list(x) for x in lib_books.BUILD_PATH],
    apppath=[list(x) for x in _rv.APP_PATH],
    topic_aliases=dict(_rv.ALIASES),
    source_aliases=dict(_rv.SOURCE_ALIASES),
    book_formats=[list(x) for x in lib_books.FORMATS],
    book_deps=[list(x) for x in lib_book_deps.BOOK_DEPS],
    book_philosophy=PHIL["books"],
    triad=dict(pillars=TRIAD_PILLARS, **PHIL),
    paper_orgs=paper_orgs,
    paper_regions=paper_regions,
    workbench=workbench,
    architectures=architectures,
    case_studies=case_studies,
    playbooks=playbooks,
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
    pioneer_cats=[list(x) for x in lib_pioneers.PIONEER_CATS],
    pioneers=pioneers,
    weekdirs={int(d.name[1:3]): d.name for d in (ROOT / "curriculum").glob("w[0-9][0-9]-*") if d.is_dir()} if (ROOT / "curriculum").is_dir() else {},
    chdirs={d.name[:2]: d.name for d in (ROOT / "archive" / "challenges").glob("[0-9][0-9]-*") if d.is_dir()} if (ROOT / "archive" / "challenges").is_dir() else {},
    course_providers=[list(x) for x in lib_courses.PROVIDERS],
    non_uni_taxonomy=non_uni_taxonomy,
    uni_profiles=uni_profiles,
    build=dict(
        stages=[dict(id=sid, num=num, title=title, dom=dom, short=lib_build.STAGE_SHORT[sid])
                for sid, num, _badge, title, dom, *_ in lib_triad.STAGE_META],
        quotes=lib_build.QUOTES,
        exercises=lib_build.EXERCISES,
        projects=lib_build.PROJECTS,
        routes=lib_build.ROUTES,
    ),
)

_hub_cl_path = ROOT.parent / "field-atlases-hub" / "crosslinks.json"
_local_cl_path = HERE / "crosslinks.json"
if _hub_cl_path.is_file():
    _cl_slice = json.loads(_hub_cl_path.read_text(encoding="utf-8")).get(ROOT.name, {})
    _local_cl_path.write_text(json.dumps(_cl_slice, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
else:
    _cl_slice = json.loads(_local_cl_path.read_text(encoding="utf-8")) if _local_cl_path.is_file() else {}
for _old, _new in _rv.ALIASES.items():  # hub rows keyed by a merged topic now show on the survivor
    _rows = _cl_slice.pop(_old, [])
    _have = {(x.get("atlas"), x.get("topic_id")) for x in _cl_slice.get(_new, [])}
    _cl_slice.setdefault(_new, []).extend(x for x in _rows if (x.get("atlas"), x.get("topic_id")) not in _have) if _rows else None
data["crosslinks"] = _cl_slice

manifest = manifest_writer.build_manifest(
    version=VERSION,
    updated=m.UPDATED,
    pillars=lib_triad.PILLARS,
    domains=m.DOMAINS,
    topics=topics,
    covered=covered,
    sources=sources,
    architectures=architectures,
    case_studies=case_studies,
    playbooks=playbooks,
    non_uni_taxonomy=non_uni_taxonomy,
    uni_profiles=uni_profiles,
    papers_count=len(papers),
    pioneers_count=len(pioneers),
)
manifest["topic_aliases"] = dict(_rv.ALIASES)  # v5.2: merged topic ids and the topic that absorbed them
manifest_writer.write_atlas_manifest(ROOT / "atlas-manifest.json", manifest)

template = (HERE / "template.html").read_text()
html = template.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
(ROOT / "index.html").write_text(html)

# ---------------------------------------------------------------------------
# Markdown version
# ---------------------------------------------------------------------------
TIER = {"core": "Core", "working": "Working", "deep": "Deep", "elective": "Elective"}


def plink(k):
    p = papers[k]
    return f"[{p['t']}]({p['u']}) — {p['a']} ({p['y']})"


def tier_tag(t):
    return "" if t["tier"] == "core" else f" *({t['tier']})*"


def section_for(sel):
    return [t for t in topics if sel(t)]


def domain_intro(d):
    parts = [f"*{d['q']}* {d['gives']}"]
    if d.get("base"):
        parts.append(f"**Authoritative taxonomy base:** {d['base']}." + (f" *+ {d['additive']}.*" if d.get("additive") else ""))
    return " ".join(parts)


# The map's reading order: (heading, level, intro, topics)
SECTIONS = []
for did in ("ml", "dl", "lm", "llm"):
    d = dom_by_id[did]
    if d.get("stages"):
        SECTIONS.append((d["name"], 2, domain_intro(d) + " Sub-areas: " + " · ".join(s[1] for s in d["stages"]) + ".", []))
        for sid, nm, sub in d["stages"]:
            SECTIONS.append((f"{d['short']} · {nm}", 3, f"*{sub}.*", section_for(lambda t, did=did, sid=sid: t["dom"] == did and t.get("stage") == sid)))
    else:
        SECTIONS.append((d["name"], 2, domain_intro(d), section_for(lambda t, did=did: t["dom"] == did)))
app = dom_by_id["app"]
SECTIONS.append((app["name"], 2, domain_intro(app) + " Two parts: the engineering ladder (how you engineer around the model) "
                 "and the application families (what you build).", []))
lad = dom_by_id["ladder"]
SECTIONS.append((lad["name"], 3, domain_intro(lad),
                 sorted(section_for(lambda t: t["dom"] == "ladder"), key=lambda t: t.get("rung", 99))))
for gid, nm, sub in app["groups"]:
    SECTIONS.append((nm, 3, f"*{sub}.*", section_for(lambda t, gid=gid: t["dom"] == "app" and t["group"] == gid)))
x = dom_by_id["x"]
SECTIONS.append((x["name"], 2, domain_intro(x), []))
for gid, nm, sub in x["groups"]:
    SECTIONS.append((nm, 3, f"*{sub}*", section_for(lambda t, gid=gid: t["dom"] == "x" and t["group"] == gid)))
fr = dom_by_id["front"]
SECTIONS.append((fr["name"], 2, domain_intro(fr), section_for(lambda t: t["dom"] == "front")))

def cell(x):
    return str(x).replace("|", "\\|")


def covers_of(s):
    return " · ".join(t["name"] for t in covered[s["id"]])


def marks(s):
    return ("★ " if s["pick"] else "") + ("🆕 " if s["isnew"] else "")


_course_grp_name = {g["id"]: g["name"] for g in next(t for t in types if t["id"] == "course")["groups"]}


def grp_label(s):
    return _course_grp_name.get(s.get("grp", ""), s.get("uni") or "")


out = []
w = out.append
w("# AI Atlas")
w("")
w(ARABIC_DEDICATION_MD)
w("")
w("**A map, not a plan.** Large language models sit inside language models, inside deep learning, inside machine learning. "
  "LLM applications are built on top: the five-rung engineering ladder (prompt → context → harness → loop → graph), the Founding Engineer AI Workbench, "
  "and thirteen segmented application pools across four horizons — the core stack (model call, RAG, agents, voice, vision/audio/3D/avatars, product/UX), "
  "autonomous agent apps (coding/app builders/SRE, computer/browser/personal OS, research & multi-agent simulations), "
  "real-world verticals (enterprise ops, healthcare/legal/education/cybersecurity, data science/bio/formal verification), "
  "and emerging 2027+ applications (robotics & XR, playable neural worlds, agentic economies, continual/ephemeral software). "
  "Evaluation, safety, governance/privacy and operations cut across everything. Each topic lists its load-bearing papers, its state in December 2026, and the exact lecture, "
  "chapter or post that teaches it. The visual version — nested map, prerequisite graph, 1948–2026 timeline with monthly 2024–2026 cadence and lineages, "
  "dual-part university & non-university course catalogs, library with Dependency Canvas, **AI Architectures & Blueprint Vault**, **Case Studies, Failures & Evolutions**, "
  "**AI Playbooks, Decisions, Benchmarks & Role Tracks**, guides, and coverage matrix — is [index.html](index.html).")
w("")
of_type = lambda ty: [s for s in sources if s["type"] == ty]  # noqa: E731
_all_courses = of_type("course")
_uni_courses = [s for s in _all_courses if s.get("kind", "university") != "thirdparty"]
_nonuni_courses = [s for s in _all_courses if s.get("kind") == "thirdparty"]
n_uni = len({s["uni"] for s in _uni_courses})
n_free = sum(1 for s in of_type("book") if s["free"])
n_other = len(sources) - len(_all_courses) - len(of_type("book"))
n_covers = sum(1 for s in of_type("book") if s.get("cover"))
n_pphotos = sum(1 for p in pioneers if p.get("photo"))
w(f"> Version v{VERSION} · Checked {m.UPDATED}: {len(topics)} topics across {len(m.DOMAINS)} domains, {len(papers)} papers ({len(LINEAGES)} lineages, 36/36 monthly cadence across 2024–2026), "
  f"{len(pioneers)} pioneers ({n_pphotos} portraits), {len(_all_courses)} courses ({len(_nonuni_courses)} non-university across {len(_non_uni_tax)} categories + {len(_uni_courses)} university across {n_uni} schools), "
  f"{len(of_type('book'))} books, playbooks, guides & tutorials ({n_free} free online, {n_covers} covers, {len(lib_book_deps.BOOK_DEPS)} dependency edges), "
  f"{len(architectures['models'])} AI architecture families, {len(architectures['companies'])} companies in the AI Stack Matrix, {len(architectures['blueprints'])} production blueprints, "
  f"{len(case_studies['studies'])} case studies & postmortems, {len(case_studies['platform_evolutions'])} platform evolutions, "
  f"{len(playbooks['techniques'])} practical techniques, {len(playbooks['decisions'])} decision playbooks, {len(playbooks['benchmarks'])} roadmap benchmarks, "
  f"{len(playbooks['tracks'])} role mastery tracks, and {n_other} videos, essays, toolkits & feeds. "
  "Regenerate with `python3 src/build_map.py`.")
w("")
w("## How to read it")
w("")
w("- **Three-Lens AI Engineering Triad:** Every tab and entity is tagged along **Foundations & Theory** (math, probability, learning theory, causality, alignment science), "
  "**Systems & Models** (Transformers, scaling, pretraining/post-training, RLVR, inference kernels, distributed systems, retrieval engines), and "
  "**Agentic Production & Craft** (prompt/context/harness engineering, agents, MCP, evals, security, unit economics, solo-founder AI workforce shipping).")
w("- **Domain** answers *which part of the field is this?* The domains nest: ML ⊃ DL ⊃ LM ⊃ LLM. Inside the LLM box, topics follow the model's life, from tokens to serving.")
w("- **Tier** answers *how deep does an AI engineer need it?* **Core** = everyone; **Working** = practitioner depth; **Deep** = specialist.")
w("- **Needs** lists the topics it assumes. That is the only ordering in the map — it is conceptual, not a schedule.")
w("- **★** marks the papers that define a topic's frame. Read those first. **Now** is the state as of December 2026.")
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
w("## The engineering ladder & Founding Engineer AI Workbench")
w("")
w("| Rung | Named | Engineers | Question | Framing papers |")
w("| --- | --- | --- | --- | --- |")
for t in sorted([t for t in topics if t["dom"] == "ladder" and t.get("rung")], key=lambda t: t["rung"]):
    w(f"| {t['rung']}. **{t['name']}** | {t['era']} | {t['unit']} | {t['q']} | "
      + "; ".join(f"[{papers[k]['t'].split(':')[0]}]({papers[k]['u']})" for k in t["core"]) + " |")
w("")
w("### Founding Engineer 2026 Stack Recipes (Workbench)")
w("")
w("| Recipe | Stack | When to use |")
w("| --- | --- | --- |")
for _wt in workbench["tools"]:
    _wlink = f"[{cell(_wt['title'])}]({_wt['links'][0][1]})" if _wt.get("links") else cell(_wt["title"])
    w(f"| **{_wlink}** | {cell(_wt.get('stack', ''))} | {cell(_wt.get('when_to_use', ''))} |")
w("")
w("## AI Architectures, Company Matrix & Production Blueprint Vault")
w("")
w(f"{len(architectures['models'])} canonical AI system families, {len(architectures['companies'])} real-world companies in the AI Stack Matrix, "
  f"and {len(architectures['blueprints'])} copy-ready Production Blueprints.")
w("")
w("| Architecture Family | Category | Triad | State & Retrieval Layer | Solo-Founder & Founding Engineer Guidance |")
w("| --- | --- | --- | --- | --- |")
for _am in architectures["models"]:
    w(f"| **{cell(_am['name'])}** | {cell(_am['category'])} | {cell(_am['triad'])} | {cell(_am.get('state_data_layer', ''))} | {cell(_am.get('when_founding_engineer', ''))} |")
w("")
w("### 30-Company AI Stack Matrix")
w("")
w("| Company | Architecture | Model Layer | Retrieval & Context | Agent Orchestration | Evals & Guardrails | Serving Infra |")
w("| --- | --- | --- | --- | --- | --- | --- |")
for _cm in architectures["companies"]:
    _clink = f"[{cell(_cm['company'])}]({_cm['url']})" if _cm.get("url") else cell(_cm["company"])
    w(f"| {_clink} | {cell(_cm['arch_id'])} | {cell(_cm.get('model_layer', ''))} | {cell(_cm.get('retrieval_context', ''))} | "
      f"{cell(_cm.get('agent_orchestration', ''))} | {cell(_cm.get('evals_guardrails', ''))} | {cell(_cm.get('serving_infra', ''))} |")
w("")
w("### Production Blueprint Vault")
w("")
for _bp in architectures["blueprints"]:
    w(f"- **{_bp['title']}** (`{_bp['triad']}`) — *{_bp.get('subtitle', '')}* When to use: {_bp.get('when_to_use', '')}")
w("")
w("## Case Studies, Failures & Platform Evolutions")
w("")
w(f"{len(case_studies['studies'])} real-world AI engineering case studies & postmortems, "
  f"{len(case_studies['platform_evolutions'])} platform & model-stack evolutions, and a 7-section Staff AI RFC & Eval Postmortem Anatomy.")
w("")
w("| Case Study | Company | Year | Category | Kind | Triad | Founding Engineer Takeaway |")
w("| --- | --- | --- | --- | --- | --- | --- |")
for _cs in case_studies["studies"]:
    _link = f"[{cell(_cs['title'])}]({_cs['links'][0][1]})" if _cs.get("links") else cell(_cs["title"])
    w(f"| {_link} | {cell(_cs['company'])} | {_cs['year']} | {cell(_cs['category'])} | {cell(_cs.get('outcome_kind', 'win'))} | {cell(_cs['triad'])} | {cell(_cs['takeaway'])} |")
w("")
w("### Platform & Model-Stack Evolutions")
w("")
w("| Platform / Stack | Org / Ecosystem | Architecture Family | Core Wedge | Architectural Steal-Sheet |")
w("| --- | --- | --- | --- | --- |")
for _pe in case_studies["platform_evolutions"]:
    _link = f"[{cell(_pe['name'])}]({_pe['links'][0][1]})" if _pe.get("links") else cell(_pe["name"])
    w(f"| {_link} | {cell(_pe.get('org', ''))} | {cell(_pe.get('arch_family', ''))} | {cell(_pe.get('core_wedge', ''))} | {cell(_pe.get('steal_sheet', ''))} |")
w("")
w(f"### {_anat.get('title', 'Staff AI RFC & Eval Postmortem Anatomy')}")
w("")
w(f"*{_anat.get('subtitle', '')}*")
w("")
for _sec in _anat.get("sections", []):
    w(f"- **{_sec.get('num')}. {_sec.get('name')}** ({_sec.get('time_share', '')}) — {_sec.get('what_reviewers_check', '')}")
w("")
if _anat.get("rigor_ladder"):
    w("#### AI Production Rigor Ladder")
    w("")
    w("| Tier | Signal | Anti-Pattern |")
    w("| --- | --- | --- |")
    for _lvl, _sig, _anti in _anat["rigor_ladder"]:
        w(f"| **{cell(_lvl)}** | {cell(_sig)} | {cell(_anti)} |")
    w("")
w("## AI Playbooks, Decisions, Benchmarks & Role Tracks")
w("")
w(f"{len(playbooks['techniques'])} practical AI engineering techniques across {len(playbooks['phases'])} phases, "
  f"{len(playbooks['decisions'])} high-stakes decision playbooks with quantitative guardrails, "
  f"{len(playbooks['benchmarks'])} roadmap benchmarks, and {len(playbooks['tracks'])} role mastery tracks.")
w("")
_phase_map = {pid: pnm for pid, pnm, _ in playbooks["phases"]}
w("| Technique | Phase | Timebox | Output Artifact | Solo-Founder Shortcut |")
w("| --- | --- | --- | --- | --- |")
for _tc in playbooks["techniques"]:
    _link = f"[{cell(_tc['name'])}]({_tc['refs'][0][1]})" if _tc.get("refs") else cell(_tc["name"])
    w(f"| {_link} | {cell(_phase_map.get(_tc['phase'], _tc['phase']))} | {cell(_tc.get('timebox', ''))} | {cell(_tc.get('artifact', ''))} | {cell(_tc.get('fe_shortcut', ''))} |")
w("")
w("### High-Stakes AI Decision Playbooks")
w("")
w("| Decision Playbook | Triad | Stakes | Quantitative Guardrails | Trade-offs |")
w("| --- | --- | --- | --- | --- |")
for _dp in playbooks["decisions"]:
    _link = f"[{cell(_dp['name'])}]({_dp['links'][0][1]})" if _dp.get("links") else cell(_dp["name"])
    w(f"| {_link} | {cell(_dp['triad'])} | {cell(_dp.get('stakes', ''))} | {cell(_dp.get('quantitative_guardrails', ''))} | {cell(_dp.get('tradeoffs', ''))} |")
w("")
w("### External AI Roadmaps Benchmarked")
w("")
w("| Roadmap / Curriculum | Focus | What It Misses | How This Atlas Bridges It |")
w("| --- | --- | --- | --- |")
for _bm in playbooks["benchmarks"]:
    w(f"| [{cell(_bm['name'])}]({_bm['url']}) | {cell(_bm.get('focus', ''))} | {cell('; '.join(_bm.get('gaps', [])[:2]))} | {cell(_bm.get('atlas_bridge', ''))} |")
w("")
w("### Curated Role Mastery Tracks")
w("")
for _rk in playbooks["tracks"]:
    w(f"- **{_rk['name']}** (*{_rk.get('duration', '')}*, `{_rk['triad']}`): {_rk.get('tagline', '')} Outcome: {_rk.get('core_outcome', '')}")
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
            w(f"**Now (Dec 2026).** {t['now']}  ")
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
        if t.get("bg"):
            w("- *Background reading (older or general context, not counted as this topic's sources)*")
            for r in t["bg"]:
                s = src_by_id[r[0]]
                w(f"  - [{s['name']}]({s['url']}) · {r[1]}")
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
_SOC_LABEL = [("x", "X"), ("github", "GitHub"), ("scholar", "Scholar"), ("linkedin", "LinkedIn"), ("web", "Web"), ("wiki", "Wiki")]
w("## Pioneers of the field")
w("")
w(f"{len(pioneers)} pioneering researchers, authors, and engineers acknowledged across every category of the Atlas.")
w("")
for cid, cname, cdesc in lib_pioneers.PIONEER_CATS:
    rows = [p for p in pioneers if p["dom"] == cid]
    if not rows:
        continue
    w(f"### {cname}")
    w("")
    w(cdesc)
    w("")
    w("| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |")
    w("| --- | --- | --- | --- | --- |")
    for p in rows:
        nm = f"**{p['name']}**" + (" 🏆" if p["awards"] else "")
        ps = " · ".join(f"[{short(k)}]({papers[k]['u']}) ({papers[k]['y']})" for k in p["papers"][:4])
        if len(p["papers"]) > 4:
            ps += f" (+{len(p['papers']) - 4})"
        if not ps:
            ps = " · ".join(f"[{src_by_id[sid]['name']}]({src_by_id[sid]['url']})" for sid in p["sources"][:3]) or "—"
        soc = p.get("socials") or {}
        lnks = " · ".join(f"[{lab}]({soc[k]})" for k, lab in _SOC_LABEL if soc.get(k)) or (f"[Profile]({p['url']})" if p["url"] else "—")
        w(f"| {nm} | {p['era']} · {p['role']} | {p['known_for']} | {ps} | {lnks} |")
    w("")

LEVELS = {1: "intro", 2: "intermediate", 3: "advanced"}

def hrs(s):
    """'25 h / 60 h' = recommended part / whole resource; '(est.)' when no published size was found."""
    if s.get("ongoing"):
        return "ongoing"
    r, f, c = s["h"]
    t = lambda x: f"{x:g} h"
    return (t(f) if r == f else f"{t(r)} / {t(f)}") + (" (est.)" if c == "e" else "")


w("## Courses")
w("")
w(f"{len(_all_courses)} courses organized into **{len(_nonuni_courses)} Non-University Courses & Learning Channels** across {len(_non_uni_tax)} categories "
  f"(`YouTube`, `Websites`, `Coursera`, `Udemy`, `Vendor Academies`, `Labs & Evals`, `Cohorts`, `Coding Agents`) and **{len(_uni_courses)} University Courses** "
  f"across {n_uni} schools. ★ = start here · 🆕 = new or newly public in 2025–26 · ▶ = lecture videos are public "
  "(sometimes from an earlier term than the one listed). **Time** = hours for the recommended part / the whole thing (est. = no published length, so a rule-based estimate).")
w("")
w("### Part I · Dedicated Non-University Courses Taxonomy")
w("")
w("| Category | Courses | Free | Public Video | Focus & Approach | Best For |")
w("| --- | --- | --- | --- | --- | --- |")
for _cid, _cnm, _csh, _ccol, _cdesc, _cbest in _non_uni_tax:
    _crows = [s for s in _nonuni_courses if s.get("cat") == _cid]
    _cf = sum(1 for s in _crows if s.get("free"))
    _cv = sum(1 for s in _crows if s.get("video"))
    w(f"| **{cell(_cnm)}** | {len(_crows)} | {_cf} | {_cv} | {cell(_cdesc)} | {cell(_cbest)} |")
w("")
w("### Non-University Courses by Category")
w("")
for _cid, _cnm, _csh, _ccol, _cdesc, _cbest in _non_uni_tax:
    _crows = [s for s in _nonuni_courses if s.get("cat") == _cid]
    if not _crows:
        continue
    w(f"#### {_cnm} ({len(_crows)})")
    w("")
    w(f"{_cdesc} *Best for: {_cbest}.*")
    w("")
    w("| Course | Platform / Channel · Author | Level | Access | What it teaches | Covers | Where to stop |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    for s in _crows:
        _who = " · ".join(x for x in (grp_label(s), s.get("by"), s.get("when")) if x)
        _acc = "Free" if s.get("free") else "Paid"
        _units = " → ".join(s.get("units") or []) or s["what"]
        w(f"| {marks(s)}[{cell(s['full'])}]({s['url']}){' ▶' if s['video'] else ''} | {cell(_who)} | {LEVELS[s['level']]} | {_acc} | {cell(_units)} | {cell(covers_of(s))} | {cell(s['stop'])} |")
    w("")
w(f"### Part II · University Catalog ({n_uni} Universities · What Each School Focuses On)")
w("")
w("Share of each school's topic coverage by part of the map (ML · DL · LM · LLM · Ladder · Apps · Cross-cuts · Frontier), "
  "with what it is known for. Schools are listed by number of courses.")
w("")
w("| School | Courses | Known for | Focus | Where its courses sit |")
w("| --- | --- | --- | --- | --- |")
_dshort = {d["id"]: d["short"] for d in m.DOMAINS}
for _p in sorted(uni_profiles, key=lambda p: (-n_at[p["id"]], p["name"])):
    _n = Counter()
    for _c in _uni_courses:
        if _c["unikey"] == _p["id"]:
            _n.update(t["dom"] for t in covered[_c["id"]])
    _tot = sum(_n.values()) or 1
    _mix = " · ".join(f"{_dshort[d]} {round(100 * _n[d] / _tot)}%" for d in sorted(DOM_ORDER, key=lambda d: -_n[d]) if _n[d] / _tot >= 0.05)
    _cat = f" ([course list]({_p['catalog']}))" if _p["catalog"] else ""
    w(f"| {cell(_p['name'])}{_cat} | {n_at[_p['id']]} | {cell(', '.join(_p['strengths']))} | {cell(_p['focus'])} | {cell(_mix)} |")
w("")
for g in next(t for t in types if t["id"] == "course")["groups"]:
    if g.get("kind") == "thirdparty":
        continue
    rows = [s for s in _uni_courses if s["grp"] == g["id"]]
    if not rows:
        continue
    w(f"### {g['name']}")
    w("")
    w("| Course | Taught by · term | Level | Time | What it teaches | Covers | Where to stop |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    for s in rows:
        who = " · ".join(x for x in (s["by"], s["when"]) if x)
        units = " → ".join(s.get("units") or []) or s["what"]
        w(f"| {marks(s)}[{cell(s['full'])}]({s['url']}){' ▶' if s['video'] else ''} | {cell(who)} | {LEVELS[s['level']]} | {hrs(s)} | {cell(units)} | {cell(covers_of(s))} | {cell(s['stop'])} |")
    w("")

_fmt_label = {x[0]: x[1] for x in lib_books.FORMATS}
w("## The library: books, playbooks, guides & tutorials")
w("")
w(f"{len(of_type('book'))} books, living playbooks, guides, repo tutorials and paper walkthroughs on {len(lib_books.SHELVES)} shelves; "
  f"{n_free} are free online, legally, at the link (marked **free**). ★ = start here · 🆕 = published or newly revised in 2025–26. **Time** = hours for the recommended part / the whole thing (est. = no published length, so a rule-based estimate).")
w("")
w("**If you read six:** " + " → ".join(f"{lab}: [{src_by_id[b]['title']}]({src_by_id[b]['url']})" for lab, b in lib_books.START_PATH) + ".")
w("")
w("**If you build applications:** " + " → ".join(f"{lab}: [{src_by_id[b].get('title') or src_by_id[b].get('full') or src_by_id[b]['name']}]({src_by_id[b]['url']})" for lab, b in _rv.APP_PATH) + ".")
w("")
w("**If you build six from scratch:** " + " → ".join(f"{lab}: [{src_by_id[b]['title']}]({src_by_id[b]['url']})" for lab, b in lib_books.BUILD_PATH) + ".")
w("")
w("### Philosophy of the Field & Reading Lenses (Foundations & Theory · Systems & Models · Build · Agentic Production & Craft)")
w("")
w(f"*{_phil['intro']['subtitle']}*")
w("")
w(f"> {_phil['intro']['quote']}")
w("")
w("| Stage | Driving question | Foundations & Theory | Systems & Models | Build | Agentic Production & Craft |")
w("| --- | --- | --- | --- | --- | --- |")
for _st in _phil["stages"]:
    _triad_cells = []
    for _pid in _REQ_PILLARS:
        _links = " · ".join(f"[{cell(src_by_id[x['id']]['name'])}]({src_by_id[x['id']]['url']})" for x in _st["triad"][_pid])
        _triad_cells.append(_links)
    _badge = f" *({_st['badge']})*" if _st.get("badge") else ""
    w(f"| {_st['num']}. **{cell(_st['title'])}**{_badge} | {cell(_st['question'])} | {' | '.join(_triad_cells)} |")
w("")
for sid, sname, sdesc in lib_books.SHELVES:
    rows = [s for s in of_type("book") if s["grp"] == sid]
    if not rows:
        continue
    w(f"### {sname}")
    w("")
    w(sdesc)
    w("")
    w("| Title | Format | Authors · edition | Level | Time | Covers | Where to start and stop |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    for s in rows:
        flab = _fmt_label.get(s.get("fmt", "book"), "Book")
        w(f"| {marks(s)}[{cell(s['title'])}]({s['url']}){' · **free**' if s['free'] else ''} | {cell(flab)} | {cell(s['by'])} · {cell(s['when'])} | {LEVELS[s['level']]} | {hrs(s)} | {cell(covers_of(s))} | {cell(s['stop'])} |")
    w("")

_ref_md = lambda r: (f"[{cell(src_by_id[r]['name'])}]({src_by_id[r]['url']})" if r in src_by_id
                    else f"[{cell(short(r))}]({papers[r]['u']})" if r in papers
                    else cell(by_id[r]['name']) if r in by_id else f"<{r}>")
_stage_title = {x[0]: x[3] for x in lib_triad.STAGE_META}
w("## Build it yourself: exercises, projects & routes")
w("")
w("The Build lens: learn each mechanism by implementing it. **Exercises** are one mechanism in one sitting; "
  "**projects** are a working system with a testable finish line; **routes** are ordered paths through the from-scratch resources above.")
w("")
w("### Routes")
w("")
for _r in lib_build.ROUTES:
    w(f"**{cell(_r['name'])}** — {cell(_r['for'])} · {cell(_r['duration'])} (≈ {_r['h'][0]:g}–{_r['h'][1]:g} h in all)")
    w("")
    for _i, _st in enumerate(_r["steps"], 1):
        w(f"{_i}. **{cell(_st['label'])}**{' · ' + _ref_md(_st['ref']) if _st.get('ref') else ''} — {cell(_st['do'])}")
    w("")
for _title, _rows, _size in (("Projects", lib_build.PROJECTS, "hours"), ("Exercises", lib_build.EXERCISES, "minutes")):
    w(f"### {_title}")
    w("")
    w(f"| Stage | Build | Level | {'Hours' if _size == 'hours' else 'Minutes'} | Done when | Reference |")
    w("| --- | --- | --- | --- | --- | --- |")
    for _sid in [x[0] for x in lib_triad.STAGE_META]:
        for _x in [x for x in _rows if x["stage"] == _sid]:
            w(f"| {cell(_stage_title[_sid])} | **{cell(_x['title'])}** — {cell(_x['build'])} | {LEVELS[_x['level']]} | {cell(_x[_size])} | {cell(_x['done_when'])} | {' · '.join(_ref_md(r) for r in _x['refs'])} |")
    w("")

w("## Guides and feeds")
w("")
w("Videos and visual guides, open courses, essays and practitioner shelves, blogs and trackers. ★ = start here. **Time** = hours for the recommended part / the whole thing (est. = no published length, so a rule-based estimate).")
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
        w("| Source | By · when | Time | Covers | Where to stop |")
        w("| --- | --- | --- | --- | --- |")
        for s in [s for s in of_type(ty["id"]) if s["grp"] == g["id"]]:
            who = " · ".join(x for x in (s["by"], s["when"]) if x)
            w(f"| {marks(s)}[{cell(s['full'])}]({s['url']}) | {cell(who)} | {hrs(s)} | {cell(covers_of(s))} | {cell(s['stop'])} |")
        w("")

(ROOT / "RESOURCE-MAP.md").write_text("\n".join(out) + "\n")
print(f"v{VERSION} — index.html, RESOURCE-MAP.md & atlas-manifest.json written: {len(topics)} topics, {len(papers)} papers, "
      f"{len(pioneers)} pioneers ({n_pphotos} portraits), {len(_all_courses)} courses ({len(_nonuni_courses)} non-uni + {len(_uni_courses)} uni across {n_uni} schools), "
      f"{len(of_type('book'))} books & tutorials ({n_covers} covers), {len(architectures['models'])} architectures, {len(architectures['companies'])} companies, "
      f"{len(architectures['blueprints'])} blueprints, {len(case_studies['studies'])} case studies, {len(case_studies['platform_evolutions'])} evolutions, "
      f"{len(playbooks['techniques'])} techniques, {len(playbooks['decisions'])} decisions, {len(playbooks['benchmarks'])} benchmarks, "
      f"{len(playbooks['tracks'])} tracks, {n_other} guides & feeds, {len(LINEAGES)} lineages")
