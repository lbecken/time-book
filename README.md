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

- [x] Deep interdisciplinary research across horology, cosmology, neuroscience, relativity, thermodynamics, quantum foundations, time travel, *The Urantia Book*, and philosophy of immortality ([`docs/RESEARCH_DOSSIER.md`](docs/RESEARCH_DOSSIER.md))
- [x] Complete Master Book Plan, visual design system, diagram inventory, and publishing pipeline ([`docs/BOOK_PLAN.md`](docs/BOOK_PLAN.md))
- [x] **Phase 1 (v2 Grand Folio Redesign): Sample Edition Proof** — 14-page (`245 × 295 mm`) *Horological Observatory Atlas* sample spanning Cover, Epigraph & Vernier Key, Architectural Contents, Part II Opener Spread, Chapter 6 (*Our Razor-Thin Moment* with floating 4.4-Gyr Zircon & Cambrian Trilobite specimens, borderless Tufte/DK diagrams, and Cosmic Calendar Atlas), Nocturnal *Pause & Reflect II*, and Sources & Colophon:
  - Print-Grade Interactive PDF: [`dist/sample_chapter_ch06.pdf`](dist/sample_chapter_ch06.pdf) (14 pages, 15 `/Type0` CIDFonts, `0` `/Type3`, 23 verified `/GoTo /XYZ` links, hierarchical `/Outlines`, `0px` clipping)
  - Web Editions: [`dist/sample_chapter_ch06.html`](dist/sample_chapter_ch06.html) & standalone [`dist/sample_chapter_ch06_standalone.html`](dist/sample_chapter_ch06_standalone.html)
- [ ] Editorial review & approval of Grand Folio Sample Edition
- [ ] Phase 2–8: Part-by-Part Writing, Diagram Generation & Art Direction
- [ ] Phase 9: Final Print-Grade Interactive PDF & Web Edition Release

## Building the Grand Folio Sample Edition

```bash
python3 scripts/generate_ch06_diagrams.py
python3 scripts/build_sample.py
python3 scripts/verify_pdf.py
```

