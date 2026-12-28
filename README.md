# The Unstoppable River: The Science, History, and Mystery of Time

> *A richly illustrated, academically rigorous, and philosophically reflective book exploring humanity's oldest companion and deepest scientific mystery.*

---

## Project Overview

Inspired in spirit by Professor Jim Al-Khalili's **2026 Royal Institution Christmas Lectures** (*About Time*: *What Is Time?*, *When Is Now?*, and *Is Time Travel Possible?*) and expanded far beyond them into history, cosmology, neuroscience, anthropology, physics, and existential philosophy, this repository houses the complete source manuscript, research dossier, custom scientific diagrams, editorial artwork, design system, and automated publishing pipeline for a flagship illustrated book on **Time**.

### Editorial Philosophy
- **DK Visual Richness**: Multi-layered spreads combining bespoke artwork, archival photography, annotated horological & scientific cutaways, fold-out-style timelines, visual data panels, and color-coded navigation.
- **Academic & Technical Depth**: Luminous narrative prose paired with dedicated *"Under the Hood"* boxes featuring exact equations, physical derivations, empirical data, primary citations, and breakthroughs through late 2026 (including the October 2026 Thorium-229 optical nuclear clocks, the October 2026 CGPM abolition of leap seconds, JILA's sub-millimeter optical clock redshift, and open-quantum-system arrows of time).
- **Reflective Wonder**: Designed not merely to inform, but to invite slow contemplation on what it means to be brief, conscious beings swept along inside a 13.8-billion-year cosmic river—including a deep philosophical exploration of a **semi-infinite life** (born at a definite moment, yet living forever, extrapolated from *Groundhog Day*).

---

## Repository Structure

```text
time-book/
├── README.md                     # Project overview & publishing roadmap
├── docs/
│   ├── BOOK_PLAN.md              # Master editorial, visual & architectural blueprint
│   └── RESEARCH_DOSSIER.md       # Deep research notes, verified metrics & primary citations
├── manuscript/                   # Modular chapter YAML/Markdown sources
├── assets/
│   ├── fonts/                    # 100% static TrueType fonts (EB Garamond 12 + IBM Plex suite)
│   ├── plates/                   # Bespoke editorial art plates & isolated museum specimens
│   └── diagrams/                 # Programmatic borderless Tufte/DK vector SVGs
├── design/
│   ├── styles/book.css           # Grand Folio (245 × 295 mm) Observatory Atlas print grid
│   └── templates/                # Jinja2 spread templates
├── scripts/                      # Diagram generators, Chromium/pikepdf build & QA suite
└── dist/                         # Compiled interactive 14-page Grand Folio PDF & Web editions
```

---

## Current Status

- [x] Deep interdisciplinary research across horology, optical lattice & Thorium-229 nuclear clocks, cosmology, midline brain SCN/pineal & cellular circadian biology, animal CFF, psychology, relativity, thermodynamics, quantum arrows, time travel, *The Urantia Book*, and philosophy of the semi-infinite life ([`docs/RESEARCH_DOSSIER.md`](docs/RESEARCH_DOSSIER.md))
- [x] Master Book Plan & Grand Folio *Horological Observatory Atlas* design system ([`docs/BOOK_PLAN.md`](docs/BOOK_PLAN.md))
- [x] **Complete First Edition Built & QA-Verified (140 Pages, `245 × 295 mm` Grand Folio):**
  - **7 Parts, 23 Chapters, 7 Nocturnal *Pause & Reflect* Interludes, Front Matter & Complete Back Matter** (Master Reference & Equations Atlas, 42-Term Illustrated Glossary, 3-Page Primary Bibliography, Hyperlinked 73-Entry Thematic Index, Picture Credits & Production Colophon, Hardcover Back Cover)
  - **21 Bespoke Editorial Art Plates & Floating Museum Specimens** (`assets/plates/`)
  - **42 Programmatic Borderless Tufte/DK Vector SVG Diagrams** (`assets/diagrams/`)
  - **Print-Grade Interactive PDF:** [`dist/the_unstoppable_river.pdf`](dist/the_unstoppable_river.pdf) — **140 pages**, **19 `/Type0` CIDFonts**, **`0` `/Type3` fonts**, **354 verified `/GoTo /XYZ` internal links**, full hierarchical PDF `/Outlines`, **`0px` vertical clipping**
  - **Web Edition:** [`dist/the_unstoppable_river.html`](dist/the_unstoppable_river.html)
  - **Phase 1 Sample Proof (preserved):** [`dist/sample_chapter_ch06.pdf`](dist/sample_chapter_ch06.pdf)

## Building the Complete Book

```bash
# Regenerate all 42 programmatic vector SVG diagrams across Parts I–VII & Back Matter
python3 scripts/generate_all_diagrams.py

# Compile the full 140-page Grand Folio HTML + Chromium/pikepdf-verified interactive PDF
python3 scripts/build_book.py

# Run strict automated PDF publishing QA gates (0 Type3, /GoTo /XYZ links, Poppler checks)
python3 scripts/verify_book.py
```

