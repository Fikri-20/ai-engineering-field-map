# The AI Engineering Field Map

> **علم ينتفع به على روح أمل عبدالرازق** — نسألكم الدعاء لها بالرحمة والمغفرة، وأن يجعل الله هذا العمل في ميزان حسناتها.
>
> *This work is dedicated as beneficial knowledge (**ʿIlm Yuntafaʿu Bihi**) in memory of **Amal Abdelrazek (أمل عبدالرازق)**. If you find it helpful, please keep her in your prayers.*

[![Version](https://img.shields.io/badge/version-v2.0.0-2a78d6)](https://github.com/Fikri-20/ai-engineering-field-map/releases)
[![Live Atlas](https://img.shields.io/badge/live_atlas-GitHub_Pages-1baf7a)](https://fikri-20.github.io/ai-engineering-field-map/)
[![License: MIT](https://img.shields.io/badge/license-MIT-5b6472)](LICENSE)

An interactive, self-contained **atlas** of modern AI engineering — mapping **111 topics**, **658 papers**, **14 paper lineages**, and **391 curated resources** in one searchable, offline-ready page.

**[Open the Live Interactive Atlas](https://fikri-20.github.io/ai-engineering-field-map/)** · **[Read as Markdown (`RESOURCE-MAP.md`)](RESOURCE-MAP.md)** · **[Releases & Changelog](CHANGELOG.md)**

---

## What This Project Is

**An atlas, not a prescribed curriculum.** AI engineering moves fast and spans everything from linear algebra and Transformers to RAG, agents, evals, inference kernels, and frontier world models. It is easy to lose track of how a new paper, course, book, or concept fits into the bigger picture.

This project maps the entire field into **one interactive, offline-friendly HTML file** (plus an auto-generated Markdown edition) built from structured Python data:

```text
Machine Learning ⊃ Deep Learning ⊃ Language Models ⊃ Large Language Models
                                  ↓ built on the model
LLM Applications:
  • Engineering Ladder: Prompt → Context → Harness → Loop → Graph
  • Core Stack, Autonomous Agent Apps, Verticals & 2027+ Frontier
Cross-cutting: Evaluation · Safety & Security · Governance & Privacy · Operations
```

### What's Inside (7 Interactive Views)

| Tab | What You Get |
| --- | --- |
| **The Map** | All **111 topics** arranged in nested domains with prerequisite/unlock dependency arrows, a "What changed in 2026" snapshot, and a **source lens** that highlights what any course, book, or guide covers. |
| **Graph** | Interactive pan-and-zoom prerequisite dependency graph across all 111 topics. |
| **Papers** | **658 papers** on a zoomable interactive timeline with **14 paper lineages** (Transformers, Reasoning, Context, Agents, Efficiency, Diffusion, Interpretability, World Models, and more), plus category breakdowns and a sortable reading list. |
| **Courses** | **110 courses** across **28 universities** and leading AI platforms, with a university coverage heatmap, video indicators, and "where to stop" guidance. |
| **Books & Tutorials** | **132 books, playbooks, guides, repo tutorials, and paper walkthroughs** (**82 free online**) organized across 11 shelves. |
| **Guides & Feeds** | **149 videos, visual explainers, open courses, essays, blogs, and trackers**. |
| **Coverage** | Source × topic coverage matrix to compare resources side by side. |

> **Built-in conveniences:** Press `/` anywhere for instant global search across all topics, papers, and resources; toggle light/dark mode; and use everything offline with zero accounts or external dependencies.

---

## How to Run It

### Option 1: Open Online (No Setup)

Browse the live atlas directly in your browser:
👉 **https://fikri-20.github.io/ai-engineering-field-map/**

### Option 2: Run Locally (Zero Dependencies)

`index.html` is completely self-contained (HTML, CSS, JS, and all data bundled into a single file).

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

Prefer plain Markdown? Browse the generated text edition right in the repository:
- [`RESOURCE-MAP.md`](RESOURCE-MAP.md) — Complete field atlas with topics, dependencies, papers, lineages, courses, books, and guides.

---

## How to Edit & Rebuild

All content is authored in Python modules under `src/` and compiled into `index.html` and `RESOURCE-MAP.md`. **No `pip install` or Node.js is required** — only **Python 3.9+** (standard library only).

1. Edit any data file in `src/` (for example `src/map_data.py`, `src/lib_papers.py`, `src/lib_courses.py`, `src/lib_books.py`, or `src/template.html`).
2. Rebuild all outputs with one command:
   ```bash
   python3 src/build_map.py
   ```
   The build script validates every topic prerequisite, paper reference, lineage, and source ID before writing `index.html` and `RESOURCE-MAP.md`.
3. *(Optional)* Verify live links and arXiv IDs (requires `curl`):
   ```bash
   python3 src/verify_links.py arxiv
   python3 src/verify_links.py urls
   ```

---

## Versioning & Releases

This project follows [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`):
- Current version lives in [`VERSION`](VERSION) (`v2.0.0`) and is embedded automatically into `index.html` and `RESOURCE-MAP.md` on build.
- Full version history is tracked in [`CHANGELOG.md`](CHANGELOG.md) and published on [GitHub Releases](https://github.com/Fikri-20/ai-engineering-field-map/releases).
- Looking for the earlier `v1.0.0` edition that included the opinionated Skills, Industry, Products, and Route tabs? It remains archived under the [`v1.0.0` release tag](https://github.com/Fikri-20/ai-engineering-field-map/releases/tag/v1.0.0).

---

## Project Structure

```text
ai-engineering-field-map/
├── VERSION                 # Single source of truth for semantic version
├── CHANGELOG.md            # Release history
├── index.html              # Generated self-contained interactive visual atlas
├── RESOURCE-MAP.md         # Generated full Markdown edition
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
    └── lib_apps_v7.py      # Whole-field & 2026–2027 frontier extensions
```

---

## Contributing

Contributions are welcome! If you spot a broken link, missing foundational paper, or high-signal free resource:

1. Fork the repo and edit the relevant module in `src/`.
2. Run `python3 src/build_map.py` to regenerate `index.html` and `RESOURCE-MAP.md` and confirm all validations pass.
3. Open a Pull Request describing what you added or updated.

## License

Released under the [MIT License](LICENSE).
