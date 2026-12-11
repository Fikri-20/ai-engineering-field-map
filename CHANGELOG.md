# Changelog

All notable changes to **AI Atlas** (formerly *The AI Engineering Field Map*) are documented in this file.

This project uses [Semantic Versioning](https://semver.org/):
- **MAJOR** (`5.0.0`) — the 13-view v5 atlas shared across the Field Atlas family: AI Workbench, cross-atlas manifest, and the Architectures, Cases and Playbooks views
- **MINOR** (`4.Y.0` / `5.Y.0`) — new views, interactive canvas/UI features, topics, lineages, or batches of books/papers/resources
- **PATCH** (`5.y.Z`) — bug fixes, link fixes, metadata updates, UI/CSS fixes, and wording improvements

## [5.2.1] - 2026-12-11

### Changed
- Cross-atlas links: the hub now covers 17 atlases; See-also links to and from Learning, Teaching & Instructional Design, Content & Storytelling and Quantitative Finance; sibling labels updated.

## [5.2.0] - 2026-12-10

Applies the critique and the 13 taxonomy proposals in the 9 December review (`_reviews/ai-engineering-field-map.md` in the roadmaps workspace). New data is in `src/lib_v52_review.py`. Every new page was opened on 9–10 December 2026 and every new arXiv id was checked against the arXiv API.

### Added
- **Five topics:** `pydata` Python, NumPy & data tooling (ML, core, no prerequisites; now a prerequisite of `linmodels` and `mlmodels`); `mlops` MLOps: tracking, registry & CI/CD (feeds `flywheels`); `fairness` Bias, fairness & responsible AI (feeds `governance`); `advml` Adversarial ML: poison, evade, steal (feeds `guard`); `capacity` GPU capacity, autoscaling & cold starts (after `serve`). Each meets the floor.
- **24 papers:** NumPy, scikit-learn and its API paper, PyTorch; the MLOps definition paper, the MLOps interview study, deployment challenges; equality of opportunity, model cards, datasheets, two bias and fairness surveys; adversarial examples, FGSM, PGD adversarial training, model stealing through APIs, membership inference, BadNets, web-scale poisoning, stealing part of a production LM; ServerlessLLM, Llumnix, SpotServe, AlpaServe.
- **5 books:** McKinney (Python for Data Analysis), VanderPlas (Python Data Science Handbook), Barocas, Hardt & Narayanan (Fairness and Machine Learning), Varshney (Trustworthy Machine Learning), Joseph et al. (Adversarial Machine Learning).
- **15 guides:** NumPy and pandas getting-started docs, From Python to Numpy, Scientific Python Lectures, Google's MLOps levels, MLflow, DVC, Fairlearn, AIF360, NIST AI 100-2 E2025, the Kolter–Madry robustness tutorial, the Adversarial Robustness Toolbox, Modal's cold-start guide, llm-d, vLLM production stack.
- **A second start path for application builders** (Books view and `RESOURCE-MAP.md`): AI Engineering → Prompt Engineering Guide → RAG course → Evals for AI Engineers → the AI agents book.
- **Elective tier** for vertical application topics, with a filter chip, a legend entry and a dotted tile border.
- **Background reading:** a topic can list older or general sources as background. They show in the drawer and the Markdown edition but do not count toward the floor.
- **Topic and source aliases:** `topic_aliases` and `source_aliases` in the page data, and `topic_aliases` in `atlas-manifest.json`. Old deep links open the topic or source that replaced them.

### Changed
- **Prerequisites:** `r-prompt` has none (was `pretrainft`); `asr` → attention, seqmodel; `tts` → attention, genmodels; `cost` → models, gateway; `bandits` → mlmath; `inject` → r-prompt, apilayer; `judge` added to `rag` and `agents`.
- **Merged topics** (old ids kept as aliases): `avatars` → `genmedia` (Image, video & avatar generation); `genworlds` → `worldmodels` (World models, VLAs & playable worlds); `agentecon` → `simulations` (Multi-agent economies & simulations); `evolvingapps` → `continual` (Continual learning & self-evolving apps). Papers, sources, now notes and hub cross-links moved to the surviving topic.
- **Electives:** `bizauto`, `legalai`, `eduai`, `healthai`, `workplaceai`, `supportagents`, `recsysllm`.
- **Background, not counted:** `thrun-probrob`, `lynch-park`, `gatech-cs6476` (roboticsapps); `prediction-machines`, `agrawal-power` (bizauto); `topol-deep-medicine` (healthai); `ashley-legal`, `susskind-lawyers` (legalai); `yu-deng-asr`, `oxford-deepnlp`, `ntu-dlhlp` (asr); `ntu-dlhlp` (tts); `nisan-agt` (simulations). `lerobot-repo` is now placed on `roboticsapps`.
- **Removed placements:** `fsdl` from `r-prompt` and `rag`.
- **Renamed:** course `cohort-mlzoomcamp` → `cohort-llmzoomcamp` (the entry is LLM Zoomcamp). The old id still resolves.
- **`dlai-db-agent`:** notes that the Assistants API it uses was shut down on 26 August 2026 in favour of the Responses and Conversations APIs.
- **`src/verify_links.py`:** expects 5.2.0; a merged baseline topic id passes when it aliases a live topic. **`src/.verify_cache.json`:** 49 entries for URLs and arXiv ids no longer in the data removed.
- **Counts:** topics 131 → 132, papers 729 → 753, books 208 → 213, guides 306 → 321.

### Not padded
- `bizauto`, `healthai` and `legalai` now count 1, 1 and 0 books after their pre-LLM titles became background reading. With the five agent topics already short, 8 of 132 topics lack a second book.

## [5.1.0] - 2026-12-09

Independent review against roadmap.sh (ai-engineer, ai-agents, prompt-engineering, mlops, machine-learning, inference-engineering, ai-red-teaming) and build-your-own-x. The full critique and the proposed taxonomy changes are in `_reviews/ai-engineering-field-map.md` in the roadmaps workspace.

### Added
- **22 guides (`src/lib_v5_guides_b.py`):** each page was opened on 9 December 2026. Free beginner curricula (Microsoft AI Agents for Beginners, MCP for Beginners, ML for Beginners; Google Machine Learning Crash Course; DataTalks.Club ML Zoomcamp and MLOps Zoomcamp), hands-on security (Microsoft AI Red Teaming Playground Labs, AI Red Teaming 101, PyRIT, MITRE ATLAS, Embrace The Red), prompting and evaluation references (DAIR.AI Prompt Engineering Guide, Ragas, DeepEval), retrieval references (ANN-Benchmarks, Sentence Transformers docs), structured output (Outlines), durable execution (Temporal 101), agent SDK docs (Google ADK), and three foundations items (Rules of Machine Learning, TensorFlow Playground, Victor Zhou's neural network from scratch).

### Changed
- **Counts:** guides 284 → 306. Topics, papers, pioneers, courses and books are unchanged.
- **`src/verify_links.py`, `VERSION`, `README.md`:** expected version and guide counts updated.

## [5.0.2] - 2026-12-09

### Changed
- **Cross-atlas links (`src/crosslinks.json`, `src/template.html`, `README.md`):** Expanded `ATLAS_LABELS` and topic cross-links for the 13-atlas collection (adding Security & Game Development) and updated `README.md` related atlases.

## [5.0.1] - 2026-12-09

### Added
- **Cross-atlas topic links (`src/crosslinks.json`, `src/build_map.py`, `src/template.html`):** Added a `"See also in other atlases"` block to the topic detail drawer with curated deep links (`#map/topic/<id>`) to overlapping topics across sibling field atlases.

## [5.0.0] - 2026-12-03

Includes 4.6.0 (Build lens and Build view) and 4.7.0 (hours to finish), merged into the v5 work.

### Added
- **13-view atlas (`src/template.html`, `src/build_map.py`):** History, Map, Graph, Papers, Pioneers, Courses, Books, **Architectures**, **Cases**, **Playbooks**, Guides, **Build** and Coverage. `/` opens one search over all 13 views, including the Build view's exercises, projects and routes. Deep links use `#<view>/<kind>/<id>`.
- **Four lenses:** *Foundations & Theory*, *Systems & Models*, *Build* and *Agentic Production & Craft*, over a 7-stage path, applied to topics, papers, pioneers, courses, books and guides. The v5 pillars replace Intuition, Rigor and Applications; the 4.6.0 Build lens sits between Systems & Models and Agentic Production & Craft, which keeps shipping and operating.
- **Map additions:** the 5-rung AI production ladder (prompt, context, harness, loop, graph) and the AI Workbench with 8 stack recipes.
- **Vault data:** 10 AI system architectures, a 30-company AI stack matrix, 8 copyable Markdown blueprints, 24 case studies, 14 platform evolutions, a 7-section case anatomy, 28 techniques, 14 decision playbooks, 12 roadmap benchmarks and 6 role tracks.
- **Coverage floor:** every one of the 131 topics now has at least 3 papers, 1 course, 3 guides and a 2025–26 "now" note. 126 topics also have 2 or more books.
- **v5 overlay modules:** `lib_v5_now.py` (43 new "now" notes, 9 papers for thin topics), `lib_v5_books.py`, `lib_v5_guides.py` and `lib_v5_guides_b.py`, `lib_v5_courses.py` and `lib_v5_pioneers.py`. Each adds its own entries and places existing sources on more topics (`EXTRA_COVERS`); `build_map.py` merges them and stops on an unknown id.
- **`src/check_data.py`:** builds in memory without writing files, prints counts, lists topics below the coverage floor (`--gaps`), shows one topic (`--topic <id>`) and reports duplicate URLs among new sources.
- **`atlas-manifest.json`:** machine-readable index of every entity with deep links and cross-links to the sibling atlases.
- **`src/verify_links.py`:** `integrity` checks the v4.5 baseline IDs, topic titles of 39 characters or fewer, acyclic topic and book graphs, monthly paper cadence, portraits, the manifest and the dedication. `urls` checks every link; it reports sites that block scripts (403, 429, LinkedIn 999) separately, and treats a timeout as a network-route problem only when the Wayback Machine has a recent working copy. `arxiv` checks paper titles against arXiv.

### Changed
- **Content counts:**
  - **131 topics** in 8 domains (all preserved).
  - **729 papers** (717 preserved, 12 new) in 16 lineages, with papers in every month from 2024-01 to 2026-12. Titles of all 661 arXiv-linked papers were checked against arXiv; the one difference, `dml-2018`, uses its published journal title.
  - **85 pioneers** (61 preserved, 24 new), all with 240×240 portraits: 82 photos and 3 initials placeholders where no usable public photo exists.
  - **429 courses** (401 preserved, 15 new in v5, 13 from 4.6.0): 135 non-university courses in 8 categories and 294 university courses at 36 schools. The 13 Build courses are placed in the v5 categories by platform.
  - **208 books and tutorials** (135 preserved, 38 new in v5, 35 from 4.6.0), 106 with local covers, 270 acyclic prerequisite edges, plus 82 placements of 28 existing books on more topics.
  - **284 guides and feeds** (153 preserved, 117 new in v5, 14 from 4.6.0).
- **Fact-check of the vault:** every company row, case study, evolution, technique, playbook, benchmark, role track and workbench recipe was checked against a page opened on 3 December 2026.
  - The company matrix now cites each company's own engineering posts. One row that could not be sourced (Midjourney) was replaced with Spotify recommendations.
  - Case studies were rewritten from their primary sources (court decisions, CVE write-ups, papers and company posts). Entries that could not be verified were replaced with documented ones: EchoLeak (CVE-2025-32711), a catalogue of 63 agent budget-overrun incidents, DoorDash's support-agent improvement harness and Duolingo's Video Call.
  - Numbers that had no source were removed or labelled "Rule of thumb" or "Illustrative"; blueprint token prices are placeholders with a dated vendor note.
- **"Now" notes:** 21 notes drafted from single obscure papers were rewritten from primary results (for example DeepSeek-V2/V3, FineWeb, Tulu 3, S-LoRA, Scaling Monosemanticity), and 5 existing notes had wrong numbers or attributions corrected.
- **Books:** each new placement names the chapter when the table of contents was open; where it was paywalled the placement covers the whole book and no chapter is named. GitHub tool repositories were not added as books; the five topics that still lack a second real book (computer use, browser agents, personal agents, data-science agents, auto-research) are left as known gaps.
- **Courses:** 17 of the 34 non-university courses had their title, instructor, date or coverage corrected against the live page.
- **Filters:** the 4.6.0 multi-select chips now cover v5's non-university categories too; picking a category leaves the university grid filter, and the reverse.
- **Browser storage:** preferences and reading progress now use the `aifm-` prefix (old `fieldmap-` values are migrated), so this atlas no longer shares keys with sibling atlases on the same site.

### Fixed
- **Company matrix:** the table and company drawer showed five empty cells per company because the data used different field names from the template. The data now uses the template's names.
- **Inline formatting:** `code` and **bold** markers in vault cards and drawers showed as raw characters; they now render.
- **Drawer:** following a plain `#view` link now closes an open drawer.
- **Links:** dead or wrong links replaced with the correct page, including the Orca workbench (now `orca.dev`), the Turing archive (now at King's College Cambridge), Sutton's ACM page, the Welch Labs channel, the DeepLearning.AI DSPy course (also corrected to its one instructor, Chen Qian), dead X and LinkedIn profiles, and homepage citations that did not contain the claim they supported. The final check covers 2,291 links: 2,217 load, 49 are on sites that block scripts (publishers, DOI, LinkedIn, Udemy) and were confirmed in a browser or by search, and 12 time out only from the build machine (Stanford course sites, 3Blue1Brown, State of AI) and are confirmed live by the Wayback Machine or a search. The 13 Open Library API links used as evidence for 4.7.0 page counts could not be checked, because the build machine cannot connect to openlibrary.org.
- **Book `nlidb-book`:** now links to the Springer book page and lists all three authors.

### Preserved
- Every v4.5 ID: 8 domains, 131 topics, 717 papers, 61 pioneers, 401 courses, 135 books and 153 guides.
- The self-contained single-file `index.html` and the generated `RESOURCE-MAP.md`.
- The verbatim Arabic dedication to **Amal Abdelrazek (أمل عبدالرازق)** in the page footer, `README.md` and `RESOURCE-MAP.md`.

## [4.7.0] - 2026-12-01

### Added
- **Hours to finish on every resource, paper and build (`src/lib_hours.py`, `src/hours_research.json`, `src/build_map.py`, `src/template.html`):**
  - Every course, book and guide shows two numbers: hours for the recommended part (its "where to stop" note) and hours for the whole resource. Cards show `⏱ 80 h / 190 h`; book covers show the recommended part; the detail panel spells both out with the arithmetic and a link to where the length was found.
  - **430 resources were researched** for their real length on 2026-12-01: page counts, lecture counts and lengths, platform-stated durations, notebook and problem counts. 106 are measured, 262 derived (size found, recommended share assumed), 62 estimates where no size was published.
  - The other 268 (university courses without public videos, essays) use stated rules and are marked **est.**; the 19 feeds and trackers are marked **ongoing**.
  - Papers show a core read (main body, up to 10 pages) and a full read at 3 pages an hour, using the arXiv page count where the record states one (106 papers) and a 14-page assumption otherwise.
  - Routes show their total (weeks × hours a week, e.g. ≈ 80–140 h); exercises and projects keep their minute and hour ranges.
  - New **Time** filter in Courses, Books and Guides: under 5 h, 5–20 h, 20–60 h, 60 h + (by the recommended part).
  - `RESOURCE-MAP.md` gains a **Time** column in the course, book and guide tables, and route totals.
- `build_map.py` rejects research for unknown ids, a recommended time above the full time, and builds whose time range cannot be read.

## [4.6.0] - 2026-12-01

### Added
- **Build — a fourth lens beside Intuition · Rigor · Applications (`src/lib_build.py`, `src/build_map.py`, `src/template.html`):**
  - *"What I cannot create, I do not understand."* Build means learning a mechanism by implementing it yourself, at any size: one function (backprop, attention, BM25), a working system, or a months-long route. Applications now means shipping and operating; from-scratch building moved to Build.
  - All six **Philosophy & Lenses** views (Map, Papers, Pioneers, Courses, Books, Guides) gain a purple **Build** lane in every stage (order: Intuition → Rigor → Build → Applications; 4 lanes on desktop, 2×2 on tablets, stacked on phones), and every lens filter, the Coverage matrix, the Graph, the paper timeline (`Color by: Lens`, Build = ▲) and the History **Four Lenses** strip include it.
  - Moved into Build: **15 topics** (backprop & autograd, tokenization, the Transformer, the modern block, a pretraining run, MoE, PEFT, kernels, serving, retrieval, the agent loop, coding agents, LLM judges, n-grams, deep RL), **18 papers to reimplement** (backprop, LeNet, ResNet, DDPM, ViT, Attention, GPT-2, BPE, LoRA, DPO, GRPO, FlashAttention, PagedAttention, ReAct, SWE-agent, DQN, PPO, Towards Monosemanticity), **5 builder pioneers**, and **111 books, courses & guides** in total.
  - Each section's intro and Applications pillar were reworded so the four lenses do not overlap; the curated three-lens dicts stay untouched and the Build pillar is applied on top (`lib_build.apply_build_lens`).
- **New Build view (`#build`): 84 exercises · 35 projects · 10 routes (`src/lib_build_data.py`):**
  - **Exercises** — one mechanism in 30–120 minutes with a testable *Done when* (e.g. RoPE, KV-cache decoding, DPO loss, GRPO advantages, im2col conv, online softmax, a paged block table, ring all-reduce, BM25, RRF, HNSW, a hand-written MCP server, an LLM judge with an agreement check).
  - **Projects** — milestones, a finish line and a stretch goal (scalar autograd, mini-PyTorch, DDPM + flow matching, a GPT-2 with real weights and a KV cache, GRPO reasoning, SGEMM at 80% of cuBLAS, FlashAttention-2 in Triton, a mini vLLM, DP/ZeRO/TP/PP from primitives, a tiny tensor compiler, a coding agent grown into a Claude-Code-like harness, a calibrated eval harness, grokking, SAEs, an MLRC-style reproduction).
  - **Routes** — Classical ML & RL in NumPy · Interpretability & evals by building · Karpathy · Raschka · Graded assignments (CS231n → CS336) · Kernels · Inference engine · Coding agent · RAG from raw parts · the 7-stage capstone *From micrograd to your own coding agent*.
  - Filter by stage, level, topic and search; every topic drawer gains **Build it yourself** links into the view; `RESOURCE-MAP.md` gets a matching section.
- **62 new verified from-scratch resources (`src/lib_build_sources.py`)** — 35 books & repo/paper tutorials (micrograd, microgpt, picoGPT, build-nanogpt, nanoVLM, nanoAhaMoment, mamba-minimal, makeMoE, CleanRL, ML-From-Scratch, flash-attention-minimal, Simon Boehm's SGEMM, gpt-fast, mini-sglang, picotron, LLM Training Puzzles, mini-swe-agent, learn-claude-code, Huntley's coding-agent workshop, VMLS, Think Bayes, …), 13 courses (MiniTorch, Practical RL, MLC, freeCodeCamp CUDA, CodeCrafters *Build your own Claude Code*, Vector DB from Scratch, Made With ML, …) and 14 guides, including a new **Build katas, puzzles & competitions** group (Deep-ML, TensorTonic, TorchLeet, LeetGPU, Tensara, GPU MODE kernels, KernelBench, build-your-own-x, MLRC). Every URL fetched on 1 December 2026; each new book joins the Dependency Canvas (235 edges).
- `build_map.py` validates every exercise, project and route (unique ids, stages, levels, topic ids, and refs that must resolve to an Atlas source, paper, topic or URL).
## [4.5.0] - 2026-11-30

### Added
- **Global University AI/ML Catalogue Expansion (`src/lib_uni_catalog.py`, `src/lib_courses.py`, `src/build_map.py`):**
  - Expanded Courses from `159` to **367 courses** (**+208 verified university courses**, **294 university courses** total) across **36 universities** spanning North America, Europe & UK, and Asia:
    - **North America:** Stanford (55), MIT (24), CMU (21), Berkeley (17), Harvard (13), Princeton (12), UW (9), Cornell (8), Toronto (8), Columbia (6), UIUC (6), NYU (6), Michigan (6), UT Austin (6), Caltech (6), Georgia Tech (5), plus UMass, JHU, Penn, Waterloo, and Mila.
    - **Europe & UK:** Cambridge (10), ETH Zurich (9), University of Edinburgh (9), EPFL (8), TU Munich (8), Oxford (7), UCL × DeepMind (6), Imperial College London (6), Tübingen (4), Geneva, and UvA.
    - **Asia:** NUS (4), NTU (3), Tsinghua University (3), and KAIST (2).
  - Verified live HTTP status across all 241 new course and catalog URLs (`236` direct `200 OK`, `5` live Princeton/Harvard pages behind bot-403, `0` 404/broken links).
- **Schools & Focus View (`src/template.html`, `src/build_map.py`, `src/lib_uni_catalog.py`):**
  - Added a dedicated **Schools & Focus** sub-tab inside **Courses** comparing all **36 universities** side by side with domain-coverage distribution bars (`ML · DL · LM · LLM · Ladder · Apps · Cross-cuts · Frontier`), written focus statements, key strengths, most-taught topics, suggested course order (`path`), and clickable syllabus cards.
  - Added a **"What each school focuses on"** summary table and **"What it teaches"** column to [RESOURCE-MAP.md](RESOURCE-MAP.md).
- **Per-Course Syllabus Outlines (`units`):**
  - Populated ordered syllabus blocks (`units`) across **100% of university courses (294 / 294)** and surfaced them directly inside Course cards, Course detail drawers (with a one-click jump to the school's profile), and `RESOURCE-MAP.md`.

## [4.4.0] - 2026-11-30

### Added
- **Filter-Scoped Topic Preview Inside Course, Guide & Book Cards (`src/template.html`):**
  - Filtering Courses, Guides, or Books by domain (`Covers: LLM`, `ML`, `DL`, `LM`, `Ladder`, `Apps`, `Cross-cuts`, `Frontier` — or clicking a University Grid cell/column), Triad `Lens`, or search now displays a dedicated **matching topics only** box right inside each card (e.g., filtering Courses by `LLM` shows *Stanford CME295* with ONLY its 9 LLM topics and exact lecture tags `L2`–`L4`), scopes the coverage strip dot & count (`9 LLM · 17 total`), makes every topic pill clickable, and scopes the opened Source Detail Drawer to the filtered domain with a 1-click `Show all N topics` toggle.
- **Complete DeepLearning.AI, Hugging Face, Kaggle & YouTube Courses Expansion (`src/lib_courses.py`, `src/lib_triad.py`):**
  - Expanded Courses from `110` to **159 courses** (+49 new verified free & flagship courses) organized under dedicated platform category pills:
    - **DeepLearning.AI & Coursera (29):** Added 20 flagship short courses covering *Claude Code*, *MCP*, *Agent Skills*, *A2A*, *LangGraph*, *LangMem*, *crewAI*, *DSPy*, *LiveKit Voice Agents*, *E2B Coding Agents*, *Browser Agents*, *Computer Use*, *Spec-Driven Development (JetBrains)*, *Vibe Coding (Replit)*, *Guardrails*, *Agentic RAG (LlamaIndex)*, *Agent Memory (Oracle)*, *Loop Engineering*, *Post-training (UW/NexusFlow)*, and *Multimodal Llama 3.2*.
    - **Hugging Face Learn (9):** Full free HF Learn catalog — *LLM Course*, *AI Agents Course*, *MCP Course*, *A Smol Course*, *Deep RL*, *Diffusion Models*, *Audio Course*, *Community Computer Vision*, and *Robotics (LeRobot)*.
    - **Kaggle Learn & Google Intensives (11):** *5-Day AI Agents Intensive*, *5-Day Gen AI Intensive*, *AI Agents: Vibe Coding Guide*, *Intro & Intermediate ML (XGBoost)*, *Feature Engineering*, *ML Explainability (SHAP)*, *Intro to Deep Learning*, *Computer Vision*, *Time Series*, and *Game AI & RL*.
    - **Famous YouTube Courses (12):** *Andrej Karpathy (Zero to Hero & Deep Dive into LLMs)*, *3Blue1Brown*, *StatQuest*, *Umar Jamil*, *GPU MODE (CUDA/Triton)*, *Welch Labs*, *Sebastian Raschka*, *Daniel Bourke / freeCodeCamp PyTorch (25h)*, *Aladdin Persson*, *Yannic Kilcher*, and *Aleksa Gordić (The AI Epiphany)*.
    - **Cohorts & Independent:** Added *Matt Pocock's AI Hero* (`aihero.dev`).
  - Integrated the top picks directly into the Map topics, Learning Flow roadmap, and **Philosophy & Lenses** Triad.
- **Elevated Engineering Ladder — "Building Software with AI · The Practitioner's Workbench" (`src/map_data.py`, `src/lib_guides.py`, `src/lib_triad.py`, `src/template.html`):**
  - Expanded the Engineering Ladder box on the Map from `5` to **8 topics** (`131 topics` total across the Atlas) by adding a dedicated **`BUILD WITH AI`** practitioner workbench row beneath the 5 ascending rungs:
    1. **Spec-driven dev & agent skills** (`mattpocock/skills` Idea → Ship spine `/grill-with-docs → /to-spec → /implement → /retro`, `obra/superpowers` Socratic specs & Red-Green-Refactor TDD, `CLAUDE.md`/`AGENTS.md`, `SKILL.md`).
    2. **AI-native dev stacks & Code Mode** (`TanStack AI / @tanstack/ai`, Code Mode TypeScript sandbox isolates, `@tanstack/ai-claude-code`, Vercel AI SDK, E2B/Modal microVMs).
    3. **Agentic workspaces & parallel worktrees** (**Orca** open-source Agent Development Environment for automated Git worktrees, shared caches, parallel Claude Code/Codex/Gemini orchestration, inline diff feedback & embedded Chromium Design Mode).
  - Added 4 dedicated verified Ladder playbooks/tool entries in **Guides & Feeds** (`153 guides`): `Matt Pocock · Agent Skills`, `Superpowers (obra/superpowers)`, `TanStack AI (@tanstack/ai)`, and `Orca · Agent Dev Environment`.

## [4.3.0] - 2026-11-29

### Added
- **Unified Three-Lens Triad (`Intuition · Rigor · Applications`) across All Sections of AI Atlas (`src/lib_triad.py`, `src/build_map.py`, `src/template.html`):**
  - Extended the **Books Philosophy & Lenses** triad experience (amber **Intuition** · blue **Rigor** · emerald **Applications**, `All 3 Lenses (Triad)` + single-lens vertical slicing + 3 pillar cards + 7 connected stages) across **every section** of AI Atlas using a shared `renderTriadPhilosophy()` engine and strict build-time validation covering 100% of items:
    - **The Map (`#v-map`):** Added `Philosophy & Lenses` sub-tab organizing all **128 topics** across the 7 stages (`Intuition 29 · Rigor 30 · Applications 69`), inline `Lens` highlight chips right on the Atlas Grid, and one-click `Highlight on Map →` & `Trace on Graph →`.
    - **Graph (`#v-graph`):** Added `Lens` filter chips right in the Graph control bar and `window._openGraphLens(...)` banner highlighting matching topic/paper/source nodes in amber, blue, or emerald.
    - **Papers (`#v-papers`):** Added **`Philosophy & Lenses`** sub-view curating **141 canonical papers** across the 7 stages (`Intuition 37 · Rigor 48 · Applications 56`), classified all **717 papers**, added dynamic interval-aware `Lens` filter chips, added **`Color by: Triad`** (`● Intuition · ■ Rigor · ◆ Applications`) on the Timeline & stacked histogram bars, and wired `Trace on Timeline →`.
    - **Pioneers (`#v-pioneers`):** Added **`Philosophy & Lenses`** sub-tab organizing all **61 pioneers** with circular portraits across the 7 stages (`Intuition 17 · Rigor 25 · Applications 19`), plus inline `Lens` filter chips in the Category Grid and `Filter Grid →`.
    - **Courses (`#v-courses`):** Added **`Philosophy & Lenses`** sub-tab curating **100 university & platform courses** across the 7 stages (`Intuition 27 · Rigor 41 · Applications 32`), plus inline `Lens` filter chips across all **110 courses** in Catalogue & Uni Grid and `Filter Catalogue →`.
    - **Guides & Feeds (`#v-guides`):** Added **`Philosophy & Lenses`** sub-tab curating **103 videos, visual explainers, essays, blogs & cookbooks** across the 7 stages (`Intuition 27 · Rigor 34 · Applications 42`), plus inline `Lens` filter chips across all **149 guides** and `Filter Catalogue →`.
    - **Books (`#v-books`):** Added matching inline `Lens` filter chips across all **135 books** in `Shelves & Paths`.
    - **Coverage (`#v-matrix`):** Added `Lens` filter chips slicing source rows and accenting matching topic columns, with Triad color dots on every source row.
    - **History (`#v-home`) & Detail Drawers:** Added a **Read the entire Atlas through Three Lenses** overview strip with one-click deep jumps into every section's Triad view, plus Triad lens pills in every Topic, Paper, Pioneer, and Source detail drawer.

## [4.2.3] - 2026-11-29

### Fixed
- **Book Dependency Canvas Edge Label Pill Bug (`src/template.html`):** Clamped corner radius `r = Math.max(0, Math.min(r, w / 2, h / 2))` inside `rrect()` and changed edge `"why"` label pills from `r = 999` to `ph / 2`, fixing an HTML5 Canvas `arcTo` overflow that drew a giant curved diamond across the canvas whenever an edge `"why"` pill appeared on hover or selection.

## [4.2.2] - 2026-11-29

### Updated
- **Ground-Truth Paper Affiliation Verification (`src/lib_paper_orgs.py`, `src/build_map.py`, `src/template.html`):**
  - Cross-checked and expanded affiliations across **667 papers** directly against **OpenAlex ROR institution records** and **arXiv HTML author headers / institutional email domains**, raising verified coverage from `473` to **677 / 717 papers (94.4%)** — including **97% of 2023**, **95% of 2024**, **92% of 2025**, and **94% of 2026** papers.
  - Expanded named institutions from `35` to **52 Top AI Labs & Top Universities** (adding UIUC, HKU, UCLA, Fudan, CAS/UCAS, Shanghai Jiao Tong, USTC, Georgia Tech, NUS, UT Austin, EPFL, Tencent, Baidu, Salesforce, Shanghai AI Lab, Sakana AI, and Chroma) and added **Asia-Pacific** as a 5th region alongside US, China, Europe & UK, and Canada.
  - Added verified fallback `(kind, [regions])` metadata (`PAPER_FALLBACK_ORIGIN`) for 94 papers from smaller universities and labs outside the top-52 chips so `Labs vs. Uni`, `US vs. China`, and `Region` counts accurately classify nearly all recent papers.

## [4.2.1] - 2026-11-29

### Changed
- **Footer Dedication (`src/template.html`, `README.md`):** Moved the dedication out of the History hero header so it lives exclusively and consistently in the page footer across all views, updated with the Arabic dedication (`علم ينتفع به، أحتسبه في ميزان حسنات أمي`) and duʿāʾ for Amal Abdelrazek (`اللهم ارحم أمل عبدالرازق واغفر لها...`).

## [4.2.0] - 2026-11-29

### Added
- **Dynamic Interval & Filter Counts in Papers (`src/template.html`):** All **Source** (`Top AI Labs`, `Top Universities`, individual labs/universities) and **Region** (`US`, `China`, `Europe & UK`, `Canada`) badge counts — as well as year-jump button counts — now recompute live based on the active time interval (single-year zoom, timeline scrubber window, or Era filter) and every pinned filter (`Lanes`, `★ framing`, `Lineages`, `Find`), dynamically sorting the most active institutions first for the selected interval.
- **Visual Timeline Color & Shape Encoding (`Color by`):** Added a 4-mode visual switcher right on the Papers Timeline (`Domain`, `Labs vs. Uni`, `Company`, `US vs. China`) that recolors and reshapes every paper marker (**■** Top AI Lab, **●** Top University, **◆** Joint Lab + Uni / Multi-region), re-stacks the yearly/monthly histogram bars, and displays an interactive clickable legend with live counts.
- **Region Metadata & Filters (`src/lib_paper_orgs.py`, `src/build_map.py`, `src/template.html`):** Tagged all 35 institutions with verified geography (`US`, `China`, `Europe & UK`, `Canada`) and distinct company colors, adding multi-select **Region** filter pills and subtle region badges on paper affiliations and tooltips.

### Changed
- **Chronological Timeline Jump Bar (`src/template.html`):** Ordered year-jump buttons chronologically from older to newer (`2020 → 2021 → 2022 → 2023 → 2024 → 2025 → 2026`) so `2026` sits at the end.

## [4.1.1] - 2026-11-29

### Changed
- **Renamed to AI Atlas (`src/template.html`, `src/build_map.py`, `README.md`):** Updated the navbar brand, landing hero (`AI Atlas, 1948–2026`), page `<title>`, `<meta>` description, and Markdown edition header to **AI Atlas** to better reflect the full breadth of the project (science, math, classical ML, deep learning, LLMs, systems, agents, pioneers, and 1948–2026 history), while keeping the repository slug and GitHub Pages URL (`ai-engineering-field-map`) unchanged.

## [4.1.0] - 2026-11-29

### Added
- **Books & Tutorials — 4th View: Philosophy & Lenses (`src/lib_book_philosophy.py`, `src/template.html`):**
  - Added a dedicated **Philosophy & Lenses** sub-tab beside *Shelves & Paths*, *Dependency Canvas*, and *Learning flow*, organizing the field into a **7-stage conceptual progression** starting from **Philosophy & Science of the Field** (*Start Here*) and climbing through **Mathematical Foundations**, **Classical ML & RL**, **Deep Learning & Generative Models**, **Language Models, LLMs & Reasoning**, **Training & Inference Systems**, and **AI Engineering & Agentic Systems**.
  - Structured every stage around the **Intuition · Rigor · Applications** reading triad (**100 curated book entries**: 28 Intuition, 34 Rigor, 38 Applications), with guiding questions, stage theses, per-book role notes, narrative bridge connectors between stages, single-lens vertical slicing, and one-click **`Trace on Canvas →`** links.
- **Classic Philosophy & Science Books (`src/lib_books.py`, `src/lib_book_deps.py`):**
  - Added **The Book of Why** (Judea Pearl & Dana Mackenzie), **Human Compatible** (Stuart Russell), and **Artificial Intelligence: A Guide for Thinking Humans** (Melanie Mitchell) on the *Safety, limits & the big picture* shelf — growing the library to **135 books & tutorials** connected by **200 acyclic dependency edges**.
- **Spatial Canvas Upgrades (`Dependency Canvas` & `Graph` in `src/template.html`):**
  - **Live Interactive Minimap:** Bottom-right overview minimap with live viewport rectangle and click/drag panning on both canvases.
  - **Floating Bottom-Center Canvas Dock:** Select (`V`) vs. Hand/Pan (`H` or hold `Space`) mode switcher, live zoom `%` readout (click to reset 100%), zoom/fit controls, and a **Canvas Options** popover (*Hide non-selected/background edges*, *Show edge "why" labels*, *Show minimap*, *Reset / Re-run layout*).
  - **Triad Lens Presets & Active Lens Pill:** Filter or highlight the Book Dependency Canvas by **Intuition**, **Rigor**, **Applications**, or any traced Philosophy stage, plus subtle whiteboard dot-grid backgrounds and non-flashing resize handling on the Topic Graph.
- **Papers Institution Filters (`src/lib_paper_orgs.py`, `src/template.html`):**
  - Curated verified lab, company, and university affiliations across **473 landmark papers** (**17 Top AI Labs & Companies** including Google / DeepMind, OpenAI, Anthropic, Meta AI, Microsoft Research, NVIDIA, DeepSeek, Alibaba / Qwen, AllenAI, Hugging Face, ByteDance, Moonshot / Kimi, IBM, Apple, Amazon, Mistral, Cohere; and **18 Top Universities** including Stanford, UC Berkeley, MIT, CMU, Princeton, U of Washington, U of Toronto, Harvard, NYU, ETH Zurich, Mila, UCSD, Peking, Tsinghua, Columbia, Cornell, Oxford, Cambridge).
  - Added a multi-select **Source** filter bar in **Papers** with quick **Top AI Labs** and **Top Universities** toggles, working across Timeline (all-years & monthly), Reading list, Papers Breakdown stats, hover tooltips, global `/` search, and clickable institution pills in Paper detail drawers.
- **Renamed "Chronicle" → "History" (`src/template.html`, `README.md`):** Replaced the top-level **Chronicle** label with **History** for clearer, plain-language navigation.
- **Build Validation & Markdown Edition (`src/build_map.py`):** Validated `BOOK_PHILOSOPHY` against all book and domain IDs, validated `PAPER_AFFILIATIONS` against all papers and institutions, and added a **Philosophy of the Field & Reading Lenses** table to `RESOURCE-MAP.md`.

## [4.0.0] - 2026-11-28

### Changed
- **Chronicle · Formal Redesign (`src/template.html`):**
  - Replaced the landing view with **Chronicle (1948–2026)** — an interactive editorial timeline of all 717 papers, 61 pioneers, and 132 books with scrubber navigation, keyboard controls, and playback.
  - **Formal Editorial Typography:** Upgraded across all views to *Source Serif 4* (display & headings), *Source Sans 3* (UI & reading copy), and *Noto Naskh Arabic* (bilingual dedication).
  - **Rounded Geometry & Oval Navigation:** Replaced sharp borders with a consistent nested rounded-rectangle radius scale (`16/12/8/6/999px`) and a unified oval capsule navigation bar spanning all 9 views in light and dark themes.
- **Interactive 8-Domain Color Legend:** Added a domain color key directly above the Chronicle strip (`Machine Learning`, `Deep Learning`, `Language Models`, `LLMs`, `Ladder`, `Applications`, `Cross-cuts`, `Frontier`) with live period counts, hover tracing across 1948–2026, click-to-filter across the strip and papers list, and detailed color breakdowns in bar tooltips.
- **Monthly 2024–2026 Segmentation:** Split the Chronicle timeline into a 3-zone piecewise axis — compressed `1948–2011`, yearly `2012–2023`, and **35 individual monthly bars (`Jan 2024 – Nov 2026`)** — with per-month milestone markers, an `All <year> / Jan…Nov` pill quick-switcher, and 1-click month zoom directly into the 24× Papers Timeline.

## [3.3.1] - 2026-11-28

### Updated
- **Dive into Deep Learning (2nd Edition, 2026):** Updated `d2l` in `src/lib_books.py` and `assets/covers/d2l.jpg` to the 2026 Second Edition (`https://d2l.ai/` by Alexander J. Smola; 1st ed. Zhang, Lipton, Li & Smola) — adding its new 2nd edition cover photo, `New 2025–26` flag, and topic coverage for Muon optimization, diffusion/flow matching, scaling laws, reasoning models, MLA/sparse attention, and decode kernels.

## [3.3.0] - 2026-11-28

### Added
- **Books Dependency Canvas (`src/lib_book_deps.py` & `src/template.html`):**
  - Added an interactive pan-and-zoom **Dependency Canvas** tab inside **Books & Tutorials**, rendering all **132 books, playbooks, repos & tutorials** with their **real book cover thumbnails** connected by **191 curated, acyclic prerequisite/progression dependencies**.
  - **Two Canvas Layouts:** **Reading flow (DAG)** (topological prerequisite stages left-to-right) and **Shelf clusters** (14 labeled shelf frames showing cross-shelf bridges).
  - **Dependency Chain Tracing:** Click any book card to light up its complete upstream **Read before** prerequisite chain (solid amber) and downstream **Unlocks next** progression chain (dashed emerald), with curated reasons on hover and a floating focus bar. Double-click any card to open its full book drawer, drag cards to rearrange, or filter by `★ Essential canon`, `Books only`, `Repos & tutorials`, `Free online`, or search.
- **Book Drawer Dependencies & Canvas Jump:** Every Book drawer now lists **Read / build before this** and **Unlocks next** clickable books plus a **Show on Books Canvas** button.
- **Build-Time DAG Validation (`src/build_map.py`):** Validates every book dependency edge for existence, no self-loops, no duplicates, strict acyclicity (Kahn's topological sort), and full 132-book coverage.

## [3.2.0] - 2026-11-28

### Added
- **Interactive Viewport-Zoom Timeline (`src/template.html`):**
  - True horizontal viewport window zoom up to **24×** with **pinned left lane labels** (lane headers stay permanently visible while zoomed and panning).
  - **Six ways to zoom & inspect crowded regions:** drag-to-zoom selection box right on the timeline (brush zoom at `1×` or `Shift+drag` anytime), drag-to-pan when zoomed in, interactive **Overview Minimap Scrubber** with draggable viewport & resize handles, **Ctrl/⌘+scroll & trackpad pinch** zoom centered on the cursor, **double-click** to zoom 2.2× at the cursor, clickable **Era headers** (`Statistical ML`, `Deep learning`, `Transformers`, etc.), quick range jumps (`1948–2016`, `2017–21`, `2022–24`), zoom slider + presets (`Fit · 2× · 4× · 8× · 16×`), and **⌖ Fit lineage** button.
  - **Dynamic Axis & Label Uncrowding:** Expanded pre-2010 baseline width (`14%` → `15.5%`), dynamic decade/year/month sub-ticks as you zoom in, and collision-free lineage labels with dashed leader lines when stacked.

### Fixed
- **Duplicate `kernels` Topic ID (`src/lib_foundations.py`, `src/lib_pioneers.py`, `src/build_map.py`):** Renamed ML *Kernel methods, SVMs & Gaussian processes* to `kernelmethods` (distinct from LLM *Kernels & FlashAttention* `kernels`) and added a build-time duplicate topic ID guard — fixing `SVM`, `Gaussian Processes`, and `Kernel PCA` so they sit properly in the **Machine learning** lane on the timeline instead of spiking down into **LLM · inference & internals**.

## [3.1.0] - 2026-11-28

### Added
- **Pioneer Portraits (`assets/pioneers/` & `src/pioneer_photos.json`):** Fetched, cropped, and visually verified **61 / 61 portraits** for every pioneering figure in the Atlas — rendered on Pioneers tab cards, in the Pioneer detail drawer hero, and as miniature avatars in per-domain Pioneer strips on The Map (with automatic monogram initials fallback if offline).
- **Verified Social Media & Academic Profiles (`src/lib_pioneers.py`):** Added curated, verified links (`X`, `GitHub`, `Google Scholar`, `LinkedIn`, `Website`, `Wikipedia`) across all 61 pioneers, rendered as clickable icon pills directly on each Pioneer card and expanded in the Pioneer drawer.
- **Direct Research Papers on Pioneer Cards (`src/lib_foundations.py` & `src/lib_pioneers.py`):**
  - Added 6 iconic landmark papers (`turing-1950`, `rosenblatt-1958`, `bishop-mdn-1994`, `imagenet-2009`, `karpathy-show-2015`, `carlini-extract-2021`), bringing the Atlas to **717 papers**.
  - Cross-linked every pioneer with their matching Atlas papers (54/61 pioneers now link directly to their papers on the Atlas; the remaining 7 textbook/playbook authors link directly to their Atlas books & guides).
  - Rendered clickable research paper chips directly on each Pioneer card (clicking opens the Paper drawer & lineage) plus a `With Atlas papers` filter and paper-title search in the Pioneers tab.

## [3.0.0] - 2026-11-28

### Added
- **Authoritative Deep Categorization (`src/lib_foundations.py`):** Expanded **Machine Learning** (5 → 15 topics across 4 stages: Foundations & theory, Supervised learning, Unsupervised & probabilistic, Sequential/causal/time), **Deep Learning** (4 → 9 topics across 3 stages: Mechanics & theory, Architectures & modalities, Self-supervision/generation/control), and **Language Models & NLP** (5 → 7 topics across 3 stages: Classical NLP & lexical IR, Distributional & recurrent, Transformers & pretraining) — growing the Atlas from 111 to **128 topics**, **711 papers**, and **16 lineages**.
- **Canonical Taxonomy Bases:** Every domain box on The Map and in `RESOURCE-MAP.md` now explicitly cites the authoritative textbooks/papers it builds upon (Murphy, Bishop, ESL, UML, Sutton & Barto, Pearl, Goodfellow, Prince, Bronstein, SLP3, CS336, Huyen, OWASP, HELM) plus 2025–2026 additive frontier work.
- **Pioneers of the Field (`src/lib_pioneers.py`):** Acknowledged **61 pioneering researchers, authors, and engineers** across every Atlas category — represented in a dedicated **Pioneers** tab, per-domain Pioneer strips directly on **The Map**, Topic drawers, a dedicated Pioneer drawer, and global search (`/`).
- **Real Book Covers (`assets/covers/` & `src/book_covers.json`):** Fetched, visually verified, and bundled **74 real book cover photos** into **Books & Tutorials** bookshelves and book detail drawers (with automatic graceful fallback to typographic book spines if offline or un-covered).

## [2.0.0] - 2026-11-27

### Changed
- **Refocused as a pure Field Atlas:** Removed opinionated career/learning-track sections (**Skills & Projects**, **Industry**, **Products**, and **Route**, along with `ROUTE.md` and their data modules) to keep the project centered on mapping the field itself — topics, dependencies, papers, lineages, courses, books, guides, and coverage.
- **Atlas-first defaults:** Papers opens directly on the interactive **Timeline**, and Books & Guides open directly on **Shelves & Paths / Catalogue** (with guided reading flows still available as a subtab).
- **Dedication updated:** Replaced `صدقة جارية` with `علم ينتفع به` (`ʿIlm Yuntafaʿu Bihi` — beneficial knowledge) in memory of Amal Abdelrazek (أمل عبدالرازق).
- **Versioning introduced:** Added `VERSION`, `CHANGELOG.md`, GitHub Releases, and a live version badge in the interactive page header and footer.

### Removed
- Top-level tabs: **Skills & Projects**, **Industry**, **Products**, and **Route**.
- Standalone `ROUTE.md` and `src/{route_data,usecases_data,lib_skills,lib_industry,lib_products}.py` *(preserved in the [`v1.0.0`](https://github.com/Fikri-20/ai-engineering-field-map/releases/tag/v1.0.0) release)*.

## [1.0.0] - 2026-11-26

### Added
- Initial public standalone release of **The AI Engineering Field Map** with live GitHub Pages deployment.
- 111 topics across 8 domains, 658 papers with 14 lineages, 110 courses, 132 books/tutorials, 149 guides/feeds, plus v1 Skills & Projects, Industry, Products, and Route layers.
- Self-contained `index.html`, generated `RESOURCE-MAP.md`, and zero-dependency Python 3 build & link verification scripts.

### Fixed
- Resolved `.open` CSS class collision on the collapsible 2026 ribbon and papers stats panels.
- Added GitHub repository links in header, navigation bar, and footer.
