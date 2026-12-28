# TIME: The unstoppable river

A 304-page illustrated book about time. This folder holds the plan, the research, the source files and the PDFs.

| Folder | What is in it |
|---|---|
| `dist/` | Finished PDFs. Start with `TIME-sample.pdf` |
| `plan/BOOK_PLAN.md` | Concept, page-by-page map, design and accuracy rules |
| `research/` | Six fact dossiers with sources and confidence ratings |
| `book/` | Source: chapters, styles, fonts, images, 3D scenes, build scripts |

View the PDF in two-page mode with a separate cover. It asks the viewer to do this by itself.

## Build

Needs Node with Playwright and Chromium, and Python with `pypdf`.

```bash
cd book && npm install && npm run sample
```

```bash
python tools/finish.py build/sample.raw.pdf build/sample.json ../dist/TIME-sample.pdf
```

Museum and NASA pictures are public domain or CC0. Credits and links are in `book/images/credits.json`. Fonts are under the SIL Open Font License.
