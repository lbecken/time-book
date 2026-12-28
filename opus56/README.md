# TIME: The unstoppable river

A 304-page illustrated book about time. This folder holds the plan, the research, the source files and the PDFs.

| Folder | What is in it |
|---|---|
| `dist/` | Finished PDFs. Start with `TIME-part1.pdf`: the opening, all of Part 1 and the later sample spreads. `TIME-sample.pdf` is the first sample, kept for comparison |
| `plan/BOOK_PLAN.md` | Concept, page-by-page map, design and accuracy rules |
| `research/` | Six fact dossiers with sources and confidence ratings |
| `book/` | Source: chapters, styles, fonts, images, 3D scenes, build scripts |

View the PDF in two-page mode with a separate cover. It asks the viewer to do this by itself.

## Build

Needs Node with Playwright and Chromium, and Python with `pypdf`.

```bash
cd book && npm install && npm run part1
```

```bash
python tools/finish.py build/part1.raw.pdf build/part1.json ../dist/TIME-part1.pdf
```

The sky, calendar and Earth-rotation data in `book/data/` are made by `tools/data.py` and `tools/zones.js`.

Museum, NASA and NIST pictures are public domain or CC0. Credits and links are in `book/images/credits.json`. Fonts are under the SIL Open Font License.
