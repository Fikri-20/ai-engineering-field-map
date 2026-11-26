# The AI Engineering Field Map

> **صدقة جارية على روح أمل عبدالرازق** — نسألكم الدعاء لها بالرحمة والمغفرة، وأن يجعل الله هذا العمل في ميزان حسناتها.
>
> *This work is dedicated as an ongoing charity (Sadaqah Jariyah) in memory of **Amal Abdelrazek (أمل عبدالرازق)**. If you find it helpful, please keep her in your prayers.*

An interactive, self-contained map of modern AI engineering — connecting **111 topics**, **658 papers**, **391 curated resources**, **35 skills**, **19 portfolio projects**, **63 product teardowns**, and **62 startups** in one searchable page.

**[Open the Live Interactive Map](https://fikri-20.github.io/ai-engineering-field-map/)** · **[Read as Markdown (`RESOURCE-MAP.md`)](RESOURCE-MAP.md)** · **[Learning Route (`ROUTE.md`)](ROUTE.md)**

---

## What This Project Does

AI engineering moves fast and spans everything from linear algebra and Transformers to RAG, agents, evals, inference kernels, and product engineering. It is easy to lose track of how a new paper, tool, course, or framework fits into the bigger picture.

This project maps the entire field into **one interactive, offline-friendly HTML file** (plus auto-generated Markdown versions) generated from structured Python data:

```text
Machine Learning ⊃ Deep Learning ⊃ Language Models ⊃ Large Language Models
                                  ↓ built on the model
LLM Applications:
  • Engineering Ladder: Prompt → Context → Harness → Loop → Graph
  • Core Stack, Autonomous Agent Apps, Verticals & 2027+ Frontier
Cross-cutting: Evaluation · Safety & Security · Governance & Privacy · Operations
```

### What's Inside (11 Interactive Views)

| Tab | What You Get |
| --- | --- |
| **The Map** | All **111 topics** arranged in nested domains with prerequisite/dependency arrows, a "Now (Nov 2026)" snapshot, and a **source lens** to highlight what any book or course covers. |
| **Skills & Projects** | **35 concrete engineering skills** with proof-of-mastery criteria and **19 non-toy portfolio projects** across 4 tiers, with local progress checkboxes. |
| **Industry** | What is table stakes vs. top-5% edge, **7 role archetypes**, live vs. saturated benchmarks, **62 startups**, and production traps. |
| **Products** | **63 AI product architecture teardowns** explaining which AI breakthroughs each product exploits and why it wins. |
| **Route** | Every topic sorted into a practical learning order with 3 tracks — **Fast track (~251 h)**, **Practitioner (~446 h)**, and **Complete (~559 h)** — with browser-saved checklists. |
| **Graph** | Interactive pan-and-zoom prerequisite graph across all 111 topics. |
| **Papers** | **658 papers** on a zoomable timeline with **14 paper lineages** (Transformers, Reasoning, Context, Agents, Efficiency, Diffusion, Interpretability, World Models, and more). |
| **Courses** | **110 courses** from **28 universities** and leading AI platforms, with video indicators and "where to stop" guidance. |
| **Books & Tutorials** | **132 books, playbooks, guides, and tutorials** (**82 free online**) organized across 11 shelves. |
| **Guides & Feeds** | **149 videos, visual explainers, essays, blogs, and trackers**. |
| **Coverage** | Source × topic coverage matrix to compare resources side by side. |

> **Built-in conveniences:** Press `/` anywhere for instant global search, toggle light/dark mode, and check off skills or route steps (saved locally in your browser via `localStorage`). No account, backend, or internet connection required after download.

---

## How to Run It

### Option 1: Use Online (No Setup)

Open the live map directly in your browser:
👉 **https://fikri-20.github.io/ai-engineering-field-map/**

### Option 2: Run Locally (Zero Dependencies)

`index.html` is completely self-contained (all HTML, CSS, JS, and data are bundled into one file).

```bash
git clone https://github.com/Fikri-20/ai-engineering-field-map.git
cd ai-engineering-field-map
```

Then either:
- **Double-click `index.html`** (or run `open index.html` on macOS / `xdg-open index.html` on Linux), **or**
- Serve it locally with Python:
  ```bash
  python3 -m http.server 8000
  ```
  and visit `http://localhost:8000`.

### Option 3: Read Directly on GitHub

Prefer plain Markdown? Browse the generated text versions right in this repository:
- [`RESOURCE-MAP.md`](RESOURCE-MAP.md) — Complete field map, papers, courses, books, skills, industry shifts, and product teardowns.
- [`ROUTE.md`](ROUTE.md) — Step-by-step learning path with hour estimates and primary sources.

---

## How to Edit & Rebuild

All content is authored in Python modules under `src/` and compiled into `index.html`, `RESOURCE-MAP.md`, and `ROUTE.md`. **No `pip install` or Node.js is required** — only **Python 3.9+** (standard library only).

1. Edit any data file in `src/` (for example `src/map_data.py`, `src/lib_papers.py`, `src/lib_courses.py`, `src/lib_books.py`, or `src/template.html`).
2. Rebuild all outputs with one command:
   ```bash
   python3 src/build_map.py
   ```
   The build script validates every topic prerequisite, paper reference, source ID, skill, project, product, and route entry before writing `index.html`, `RESOURCE-MAP.md`, and `ROUTE.md`.
3. *(Optional)* Verify live links and arXiv IDs (requires `curl`):
   ```bash
   python3 src/verify_links.py arxiv
   python3 src/verify_links.py urls
   ```

---

## Project Structure

```text
ai-engineering-field-map/
├── index.html              # Generated self-contained interactive visual map
├── RESOURCE-MAP.md         # Generated full Markdown version
├── ROUTE.md                # Generated learning Route in Markdown
├── README.md               # This file
├── LICENSE                 # MIT License
└── src/
    ├── build_map.py        # Main build & validation script (Python stdlib only)
    ├── verify_links.py     # arXiv title & URL verification utility
    ├── template.html       # HTML/CSS/JS template for index.html
    ├── map_data.py         # Core domains, topics, eras, events, and lineages
    ├── papers.json         # Base papers dataset
    ├── lib_papers.py       # Extended papers catalogue
    ├── lib_courses.py      # University & platform courses
    ├── lib_books.py        # Books, playbooks, guides & tutorials
    ├── lib_guides.py       # Videos, essays, blogs & feeds
    ├── lib_apps.py         # LLM application stack topics & resources
    ├── lib_apps_v7.py      # Whole-field & 2026–2027 frontier extensions
    ├── lib_skills.py       # Engineering skills & portfolio projects
    ├── lib_industry.py     # Industry shifts, roles, benchmarks & traps
    ├── lib_products.py     # AI product architecture teardowns
    ├── usecases_data.py    # Real-world adoption stats & startup radar
    └── route_data.py       # Ordered learning tracks (Fast / Practitioner / Complete)
```

---

## Contributing

Contributions are welcome! If you spot a broken link, outdated benchmark, missing foundational paper, or great free resource:

1. Fork the repo and edit the relevant module in `src/`.
2. Run `python3 src/build_map.py` to regenerate `index.html`, `RESOURCE-MAP.md`, and `ROUTE.md` and confirm all validations pass.
3. Open a Pull Request describing what you added or updated.

## License

Released under the [MIT License](LICENSE).
