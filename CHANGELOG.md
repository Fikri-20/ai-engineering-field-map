# Changelog

All notable changes to **The AI Engineering Field Map** are documented in this file.

This project uses [Semantic Versioning](https://semver.org/):
- **MAJOR** (`X.0.0`) — structural changes to the atlas layout, views, or data schema
- **MINOR** (`x.Y.0`) — new topics, eras, lineages, or substantial batches of papers/resources
- **PATCH** (`x.y.Z`) — link fixes, metadata updates, UI/CSS fixes, and wording improvements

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
