# TIME: The unstoppable river

A 304-page illustrated book about time. This folder holds the plan, the research, the source files and the PDFs.

| Folder | What is in it |
|---|---|
| `dist/` | **`TIME.pdf`: the complete book, 304 pages, full picture quality.** `TIME-light.pdf` is the same book with smaller pictures, quicker to open. `TIME-part1.pdf` and `TIME-sample.pdf` are earlier proofs, kept for comparison |
| `plan/BOOK_PLAN.md` | Concept, page-by-page map, design and accuracy rules |
| `research/` | Seven fact dossiers with sources and confidence ratings; the last one also records the final checks |
| `book/` | Source: chapters, styles, fonts, images, 3D scenes, build scripts |

View the PDF in two-page mode with a separate cover. It asks the viewer to do this by itself.

## Build

Needs Node with Playwright and Chromium, and Python with `pypdf`.

```bash
cd book && npm install && npm run book
```

```bash
python tools/finish.py build/TIME.raw.pdf build/TIME.json ../dist/TIME.pdf
```

`npm run light` builds the smaller edition (needs Python with Pillow).

The glossary is `chapters/98-glossary.js`. Sources, picture credits and index are in `chapters/99-credits.js`; the page numbers of credits and index are read from the finished pages.

The sky, calendar and Earth-rotation data in `book/data/` are made by `tools/data.py` and `tools/zones.js`.

Museum, NASA and NIST pictures are public domain or CC0, apart from two from Wellcome Collection (CC BY 4.0, credited in the book). Credits and links are in `book/images/credits.json`. Fonts are under the SIL Open Font License.
