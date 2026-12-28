#!/usr/bin/env python3
"""Compile the complete Grand Folio book 'The Unstoppable River' to HTML and verified PDF.

Strictly enforces all chromium-pdf-books publishing rules:
  1. Auto-indexes every page id -> 1-indexed folio & verso/recto parity.
  2. Enforces zero-overflow vertical layout gate (scrollHeight <= clientHeight + 2) on EVERY page.
  3. Rewrites EVERY internal /Link annotation in-place to explicit
     /A << /Type /Action /S /GoTo /D [PageObj /XYZ 0 top_y None] >>.
  4. Builds full hierarchical PDF /Outlines (Front Matter -> Parts I–VII -> 23 Chapters -> Back Matter).
  5. Deletes deprecated /Catalog /Dests and /Names /Dests.
  6. Normalizes negative /FontDescriptor /CapHeight across all pages & Form XObjects.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import jinja2
import pikepdf
from playwright.sync_api import sync_playwright
import yaml

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = ROOT / "manuscript"
TEMPLATE_DIR = ROOT / "design" / "templates"
PLATES_DIR = ROOT / "assets" / "plates"
DIAGRAMS_DIR = ROOT / "assets" / "diagrams"
DIST_DIR = ROOT / "dist"
DIST_DIR.mkdir(parents=True, exist_ok=True)

BOOK_META = {
    "title": "The Unstoppable River",
    "subtitle": "The Science, History, and Mystery of Time",
}

# Canonical directory & file ordering for the complete 7-Part, 23-Chapter Grand Folio book
CANONICAL_SECTIONS = [
    "frontmatter/00-frontmatter.yaml",
    # Part I: Capturing the River
    "part-1-horology/00-part-opener.yaml",
    "part-1-horology/ch01-shadow-water-sky.yaml",
    "part-1-horology/ch02-gears-pendulums-sea.yaml",
    "part-1-horology/ch03-crystals-atoms-optical-nuclei.yaml",
    "part-1-horology/99-reflect-1.yaml",
    # Part II: The Grand Scale
    "part-2-scale-and-cosmos/00-part-opener.yaml",
    "part-2-scale-and-cosmos/ch04-ladder-of-duration.yaml",
    "part-2-scale-and-cosmos/ch05-birth-of-time.yaml",
    "part-2-scale-and-cosmos/ch06-pages.yaml",
    "part-2-scale-and-cosmos/ch07-deep-future.yaml",
    "part-2-scale-and-cosmos/99-reflect-2.yaml",
    # Part III: The Elastic Clock
    "part-3-elastic-clock/00-part-opener.yaml",
    "part-3-elastic-clock/ch08-master-brain-and-cellular-clocks.yaml",
    "part-3-elastic-clock/ch09-animal-time.yaml",
    "part-3-elastic-clock/ch10-why-time-flies-drags-freezes.yaml",
    "part-3-elastic-clock/ch11-cultures-and-language.yaml",
    "part-3-elastic-clock/99-reflect-3.yaml",
    # Part IV: The Fourth Dimension
    "part-4-fourth-dimension/00-part-opener.yaml",
    "part-4-fourth-dimension/ch12-shattering-absolute-time.yaml",
    "part-4-fourth-dimension/ch13-spacetime-and-now.yaml",
    "part-4-fourth-dimension/ch14-gravity-bends-time.yaml",
    "part-4-fourth-dimension/99-reflect-4.yaml",
    # Part V: The Hidden Arrow
    "part-5-hidden-arrow/00-part-opener.yaml",
    "part-5-hidden-arrow/ch15-paradox-of-irreversibility.yaml",
    "part-5-hidden-arrow/ch16-seven-arrows-of-time.yaml",
    "part-5-hidden-arrow/ch17-quantum-time-and-gravity.yaml",
    "part-5-hidden-arrow/99-reflect-5.yaml",
    # Part VI: Bending the River
    "part-6-time-travel/00-part-opener.yaml",
    "part-6-time-travel/ch18-one-way-future.yaml",
    "part-6-time-travel/ch19-wormholes-and-ctcs.yaml",
    "part-6-time-travel/ch20-paradoxes-and-causality.yaml",
    "part-6-time-travel/99-reflect-6.yaml",
    # Part VII: The Semi-Infinite Life
    "part-7-semi-infinite/00-part-opener.yaml",
    "part-7-semi-infinite/ch21-semi-infinite-thought-experiment.yaml",
    "part-7-semi-infinite/ch22-six-epochs-immortal-mind.yaml",
    "part-7-semi-infinite/ch23-epilogue-finitude.yaml",
    "part-7-semi-infinite/99-reflect-7.yaml",
    # Back Matter
    "backmatter/90-backmatter.yaml",
]

TOC_STRUCTURE = [
    {
        "roman": "I", "id": "part-1", "title": "Capturing the River", "color": "var(--p1)",
        "subtitle": "How humanity learned to measure something invisible",
        "reflect_id": "reflect-1", "reflect_short": "What Did Uniform Time Cost Us?",
        "chapters": [
            {"num": "01", "id": "ch01", "title": "Shadow, Water, and Sky"},
            {"num": "02", "id": "ch02", "title": "Gears, Pendulums & the Conquest of the Sea"},
            {"num": "03", "id": "ch03", "title": "Crystals, Atoms, Optical Lattices & Nuclei"},
        ],
    },
    {
        "roman": "II", "id": "part-2", "title": "The Grand Scale", "color": "var(--p2)",
        "subtitle": "From the Planck tick to the abyss of Deep Time",
        "reflect_id": "reflect-2", "reflect_short": "Small in Duration, Vast in Witness",
        "chapters": [
            {"num": "04", "id": "ch04", "title": "The Ladder of Duration (65 Orders)"},
            {"num": "05", "id": "ch05", "title": "The Birth of Time & the Cosmic Story"},
            {"num": "06", "id": "ch06", "title": "Our Razor-Thin Moment"},
            {"num": "07", "id": "ch07", "title": "The Deep Future & Five Cosmic Ages"},
        ],
    },
    {
        "roman": "III", "id": "part-3", "title": "The Elastic Clock", "color": "var(--p3)",
        "subtitle": "Why an hour stretches, compresses, and freezes inside the mind",
        "reflect_id": "reflect-3", "reflect_short": "Stretching Life Without Adding a Year",
        "chapters": [
            {"num": "08", "id": "ch08", "title": "The Master Brain Clock & Cellular Clocks"},
            {"num": "09", "id": "ch09", "title": "Animal Time: Slow Motion & Fast Forward"},
            {"num": "10", "id": "ch10", "title": "Why Time Flies, Drags, and Freezes"},
            {"num": "11", "id": "ch11", "title": "Time Across Cultures & Language"},
        ],
    },
    {
        "roman": "IV", "id": "part-4", "title": "The Fourth Dimension", "color": "var(--p4)",
        "subtitle": "Einstein, curved spacetime, and the mystery of “Now”",
        "reflect_id": "reflect-4", "reflect_short": "Where Does Flow Live in the Block?",
        "chapters": [
            {"num": "12", "id": "ch12", "title": "Shattering Absolute Time"},
            {"num": "13", "id": "ch13", "title": "Light Cones, Andromeda & the Block Universe"},
            {"num": "14", "id": "ch14", "title": "Gravity Bends Time (GPS to Millimeters)"},
        ],
    },
    {
        "roman": "V", "id": "part-5", "title": "The Hidden Arrow", "color": "var(--p5)",
        "subtitle": "Entropy, the Big Bang, and the quantum realm",
        "reflect_id": "reflect-5", "reflect_short": "Without Entropy, Nothing Could Be Loved",
        "chapters": [
            {"num": "15", "id": "ch15", "title": "The Paradox of Irreversibility"},
            {"num": "16", "id": "ch16", "title": "The Seven Arrows of Time"},
            {"num": "17", "id": "ch17", "title": "Time in Quantum Mechanics & Gravity"},
        ],
    },
    {
        "roman": "VI", "id": "part-6", "title": "Bending the River", "color": "var(--p6)",
        "subtitle": "Is time travel science fiction—or lawful physics?",
        "reflect_id": "reflect-6", "reflect_short": "If You Could Rewind One Day...",
        "chapters": [
            {"num": "18", "id": "ch18", "title": "One-Way Tickets to the Future"},
            {"num": "19", "id": "ch19", "title": "Wormholes & Closed Timelike Curves"},
            {"num": "20", "id": "ch20", "title": "Paradoxes & the Guardians of Causality"},
        ],
    },
    {
        "roman": "VII", "id": "part-7", "title": "The Semi-Infinite Life", "color": "var(--p7)",
        "subtitle": "Born at a definite moment, yet living forever",
        "reflect_id": "reflect-7", "reflect_short": "Standing Awake Inside the River",
        "chapters": [
            {"num": "21", "id": "ch21", "title": "From Groundhog Day to Unbounded Ascent"},
            {"num": "22", "id": "ch22", "title": "Six Epochs of an Immortal Mind"},
            {"num": "23", "id": "ch23", "title": "Epilogue: Why Finitude Makes Us Human"},
        ],
    },
]


def load_plates() -> dict[str, str]:
    plate_map = {
        "cover": "book_cover_observatory.jpg",
        "part1_opener": "part1_opener_horology.jpg",
        "part2_opener": "part2_opener_deep_time.jpg",
        "part3_opener": "part3_opener_elastic_clock.jpg",
        "part4_opener": "part4_opener_spacetime.jpg",
        "part5_opener": "part5_opener_arrow.jpg",
        "part6_opener": "part6_opener_wormhole.jpg",
        "part7_opener": "part7_opener_semi_infinite.jpg",
        "ch01_horology": "ch01_ancient_horology.jpg",
        "ch02_harrison": "ch02_harrison_h4_specimen.jpg",
        "ch03_lattice": "ch03_optical_lattice_specimen.jpg",
        "siccar_point": "ch06_siccar_point_strata.jpg",
        "zircon": "ch06_zircon_crystal.jpg",
        "trilobite": "ch06_trilobite_specimen_clean.jpg",
        "ch08_brain_scn": "ch08_brain_scn_clock.jpg",
        "ch13_block": "ch13_block_universe_cathedral.jpg",
        "ch19_wormhole": "ch19_wormhole_throat.jpg",
        "ch22_triptych": "ch22_semi_infinite_triptych.jpg",
        "reflect_horizon": "ch06_reflect_horizon.jpg",
        "reflect_observatory": "reflect_nocturne_observatory.jpg",
        "reflect_cosmos": "reflect_nocturne_cosmos.jpg",
    }
    return {k: f"../assets/plates/{v}" for k, v in plate_map.items()}


def load_svgs() -> dict[str, str]:
    svgs: dict[str, str] = {}
    for p in sorted(DIAGRAMS_DIR.glob("*.svg")):
        svgs[p.stem] = p.read_text(encoding="utf-8")
    # Backward-compatible aliases for Chapter 6 SVGs
    aliases = {
        "cosmic_calendar": "ch06_cosmic_calendar_atlas",
        "final_minute": "ch06_final_minute",
        "linear_vs_log": "ch06_linear_vs_log_tufte",
        "radiometric": "ch06_radiometric_tufte",
        "zircon_anatomy": "ch06_zircon_anatomy",
        "ladder_locator": "ch06_ladder_locator",
    }
    for alias, stem in aliases.items():
        if stem in svgs:
            svgs[alias] = svgs[stem]
    return svgs


def load_all_pages(allow_partial: bool = False) -> tuple[list[dict], dict[str, int]]:
    pages: list[dict] = []
    missing: list[str] = []
    for rel in CANONICAL_SECTIONS:
        path = MANUSCRIPT_DIR / rel
        if not path.exists():
            if allow_partial:
                missing.append(rel)
                continue
            raise FileNotFoundError(f"Missing manuscript file: {path}")
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not data or "pages" not in data:
            raise ValueError(f"Invalid YAML (missing 'pages' list): {path}")
        pages.extend(data["pages"])

    if missing:
        print(f"[INFO] Partial build mode — skipping {len(missing)} not-yet-written sections.")

    page_map: dict[str, int] = {}
    for idx, p in enumerate(pages, start=1):
        p["page_num"] = idx
        p["side"] = "recto" if (idx % 2 == 1) else "verso"
        pid = p.get("id")
        if not pid:
            raise ValueError(f"Page #{idx} is missing required 'id'")
        if pid in page_map:
            raise ValueError(f"Duplicate page id '{pid}' at page #{idx}")
        page_map[pid] = idx

    # Verify Part Openers land cleanly on Verso (even) pages when full book is built
    if not allow_partial:
        for part in TOC_STRUCTURE:
            pg = page_map.get(part["id"])
            if pg and pg % 2 != 0:
                print(f"[WARN] Part {part['roman']} ({part['id']}) starts on odd page {pg}; expected even verso!")

    return pages, page_map


def build_html(allow_partial: bool = False) -> tuple[Path, list[dict], dict[str, int]]:
    pages, page_map = load_all_pages(allow_partial=allow_partial)
    # In partial mode, default unresolved page_map lookups to 1 so TOC still renders
    class SafePageMap(dict):
        def __getitem__(self, key):
            return super().get(key, 1)

    safe_pm = SafePageMap(page_map) if allow_partial else page_map
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=False,
    )
    tpl = env.get_template("full_book.html")
    html_text = tpl.render(
        book=BOOK_META,
        css_href="../design/styles/book.css",
        pages=pages,
        page_map=safe_pm,
        total_pages=len(pages),
        plates=load_plates(),
        svgs=load_svgs(),
        toc_left=TOC_STRUCTURE[:3],
        toc_right=TOC_STRUCTURE[3:],
    )
    out_html = DIST_DIR / "the_unstoppable_river.html"
    out_html.write_text(html_text, encoding="utf-8")
    print(f"Built {out_html} ({out_html.stat().st_size:,} bytes, {len(pages)} pages)")
    return out_html, pages, page_map


def render_raw_pdf(html_path: Path, raw_pdf_path: Path, total_pages: int) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"],
        )
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
        page.emulate_media(media="print")
        page.evaluate("() => document.fonts.ready")

        overflows = page.evaluate("""() => {
            const bad = [];
            document.querySelectorAll('.page').forEach((el, idx) => {
                const sh = Math.ceil(el.scrollHeight);
                const ch = Math.ceil(el.clientHeight);
                if (sh > ch + 2) {
                    bad.push({page: idx + 1, id: el.id, scrollHeight: sh, clientHeight: ch, overflowPx: sh - ch});
                }
            });
            return bad;
        }""")
        if overflows:
            browser.close()
            lines = "\n  ".join(
                f"p.{o['page']:03d} (#{o['id']}): +{o['overflowPx']}px ({o['scrollHeight']}/{o['clientHeight']})"
                for o in overflows
            )
            raise RuntimeError(f"LAYOUT OVERFLOW DETECTED on {len(overflows)} page(s):\n  {lines}")
        print(f"[LAYOUT GATE PASS] All {total_pages} pages fit cleanly inside 245mm × 295mm Grand Folio trim (0px clipping).")

        page.pdf(
            path=str(raw_pdf_path),
            prefer_css_page_size=True,
            print_background=True,
            display_header_footer=False,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        browser.close()
    print(f"Rendered raw Chromium PDF: {raw_pdf_path} ({raw_pdf_path.stat().st_size:,} bytes)")


def _collect_name_tree(node: pikepdf.Object, out: dict[str, pikepdf.Object]) -> None:
    if "/Names" in node:
        names = node["/Names"]
        for i in range(0, len(names), 2):
            out[str(names[i])] = names[i + 1]
    if "/Kids" in node:
        for kid in node["/Kids"]:
            _collect_name_tree(kid, out)


def _extract_target_page(dest_obj: pikepdf.Object) -> pikepdf.Object | None:
    if isinstance(dest_obj, pikepdf.Dictionary) and "/D" in dest_obj:
        dest_obj = dest_obj["/D"]
    if isinstance(dest_obj, pikepdf.Array) and len(dest_obj) >= 1:
        return dest_obj[0]
    return None


def _normalize_capheights(resources: pikepdf.Object, seen: set[int]) -> int:
    fixed = 0
    if not isinstance(resources, pikepdf.Dictionary):
        return 0
    if "/Font" in resources and isinstance(resources["/Font"], pikepdf.Dictionary):
        for _, fobj in resources["/Font"].items():
            if not isinstance(fobj, pikepdf.Dictionary):
                continue
            oid = fobj.objgen[0] if fobj.is_indirect else id(fobj)
            if oid in seen:
                continue
            seen.add(oid)
            descriptors = []
            if "/FontDescriptor" in fobj:
                descriptors.append(fobj["/FontDescriptor"])
            if "/DescendantFonts" in fobj:
                for df in fobj["/DescendantFonts"]:
                    if isinstance(df, pikepdf.Dictionary) and "/FontDescriptor" in df:
                        descriptors.append(df["/FontDescriptor"])
            for fd in descriptors:
                if isinstance(fd, pikepdf.Dictionary) and "/CapHeight" in fd:
                    ch = float(fd["/CapHeight"])
                    if ch < 0:
                        fd["/CapHeight"] = round(abs(ch), 2)
                        fixed += 1
    if "/XObject" in resources and isinstance(resources["/XObject"], pikepdf.Dictionary):
        for _, xobj in resources["/XObject"].items():
            if isinstance(xobj, pikepdf.Stream) and xobj.get("/Subtype") == pikepdf.Name("/Form"):
                if "/Resources" in xobj:
                    fixed += _normalize_capheights(xobj["/Resources"], seen)
    return fixed


def postprocess_pdf(raw_pdf_path: Path, final_pdf_path: Path, page_map: dict[str, int], allow_partial: bool = False) -> None:
    with pikepdf.open(raw_pdf_path) as pdf:
        dest_map: dict[str, pikepdf.Object] = {}
        if "/Dests" in pdf.Root:
            for k, v in pdf.Root["/Dests"].items():
                dest_map[str(k).lstrip("/")] = v
        if "/Names" in pdf.Root and "/Dests" in pdf.Root["/Names"]:
            _collect_name_tree(pdf.Root["/Names"]["/Dests"], dest_map)

        anchor_to_page: dict[str, pikepdf.Object] = {}
        for name, dest_val in dest_map.items():
            pref = _extract_target_page(dest_val)
            if pref is not None:
                anchor_to_page[name] = pref

        valid_page_objgens = {p.obj.objgen: p.obj for p in pdf.pages}

        # Rewrite EVERY internal /Link annotation in-place
        rewritten_links = 0
        for p_idx, page in enumerate(pdf.pages, start=1):
            annots = page.obj.get("/Annots", None)
            if not annots:
                continue
            for annot in annots:
                if annot.get("/Subtype") != pikepdf.Name("/Link"):
                    continue
                action = annot.get("/A", None)
                if isinstance(action, pikepdf.Dictionary) and action.get("/S") == pikepdf.Name("/URI"):
                    continue

                target_page_obj = None
                if "/Dest" in annot:
                    dest_val = annot["/Dest"]
                    if isinstance(dest_val, (pikepdf.Name, pikepdf.String)):
                        target_page_obj = anchor_to_page.get(str(dest_val).lstrip("/"))
                    elif isinstance(dest_val, pikepdf.Array):
                        target_page_obj = _extract_target_page(dest_val)
                elif isinstance(action, pikepdf.Dictionary) and action.get("/S") == pikepdf.Name("/GoTo"):
                    d = action.get("/D")
                    if isinstance(d, (pikepdf.Name, pikepdf.String)):
                        target_page_obj = anchor_to_page.get(str(d).lstrip("/"))
                    elif isinstance(d, pikepdf.Array):
                        target_page_obj = _extract_target_page(d)

                if target_page_obj is None:
                    if allow_partial:
                        target_page_obj = pdf.pages[0].obj
                    else:
                        raise RuntimeError(f"Unresolvable internal /Link annotation on page {p_idx}: {annot}")
                if target_page_obj.objgen not in valid_page_objgens:
                    raise RuntimeError(f"Link target on page {p_idx} is not an indirect page: {target_page_obj}")

                top_y = round(float(target_page_obj.get("/MediaBox", [0, 0, 694.49, 836.22])[3]), 2)
                if "/Dest" in annot:
                    del annot["/Dest"]
                annot["/A"] = pikepdf.Dictionary(
                    Type=pikepdf.Name("/Action"),
                    S=pikepdf.Name("/GoTo"),
                    D=pikepdf.Array([target_page_obj, pikepdf.Name("/XYZ"), 0, top_y, None]),
                )
                annot["/P"] = page.obj
                annot["/H"] = pikepdf.Name("/I")
                if "/Border" not in annot:
                    annot["/Border"] = pikepdf.Array([0, 0, 0])
                rewritten_links += 1

        # Build complete hierarchical PDF Outlines with explicit /GoTo /XYZ 0 top null
        def make_goto_action(anchor: str) -> pikepdf.Dictionary | None:
            pg = page_map.get(anchor)
            if not pg:
                return None
            pobj = pdf.pages[pg - 1].obj
            top_y = round(float(pobj.get("/MediaBox", [0, 0, 694.49, 836.22])[3]), 2)
            return pikepdf.Dictionary(
                Type=pikepdf.Name("/Action"),
                S=pikepdf.Name("/GoTo"),
                D=pikepdf.Array([pobj, pikepdf.Name("/XYZ"), 0, top_y, None]),
            )

        with pdf.open_outline() as outline:
            outline.root.clear()
            for title, anchor in [
                ("Cover — The Unstoppable River", "cover"),
                ("Epigraph & Observatory Vernier Key", "epigraph"),
                ("Table of Contents", "contents"),
                ("Prologue: On Standing Inside a River", "prologue"),
            ]:
                act = make_goto_action(anchor)
                if act:
                    outline.root.append(pikepdf.OutlineItem(title, action=act))

            for part in TOC_STRUCTURE:
                pact = make_goto_action(part["id"])
                if not pact:
                    continue
                p_item = pikepdf.OutlineItem(f"Part {part['roman']}: {part['title']}", action=pact)
                for ch in part["chapters"]:
                    cact = make_goto_action(ch["id"])
                    if cact:
                        p_item.children.append(pikepdf.OutlineItem(f"Chapter {ch['num']}: {ch['title']}", action=cact))
                ract = make_goto_action(part["reflect_id"])
                if ract:
                    p_item.children.append(
                        pikepdf.OutlineItem(f"Pause & Reflect {part['roman']}: {part['reflect_short']}", action=ract)
                    )
                outline.root.append(p_item)

            ref_act = make_goto_action("atlas-ref")
            if ref_act:
                ref_item = pikepdf.OutlineItem("Reference Atlas & Back Matter", action=ref_act)
                for title, anchor in [
                    ("Master Scale, Horology & Equations Atlas", "atlas-ref"),
                    ("Illustrated Glossary of Temporal Terms", "glossary"),
                    ("Primary Bibliography & Further Reading", "bibliography"),
                    ("Hyperlinked Thematic Index", "index"),
                    ("Credits & Production Colophon", "colophon"),
                ]:
                    a = make_goto_action(anchor)
                    if a:
                        ref_item.children.append(pikepdf.OutlineItem(title, action=a))
                outline.root.append(ref_item)

        # Delete deprecated /Catalog /Dests and /Names /Dests
        if "/Dests" in pdf.Root:
            del pdf.Root["/Dests"]
        if "/Names" in pdf.Root and "/Dests" in pdf.Root["/Names"]:
            del pdf.Root["/Names"]["/Dests"]
            if len(pdf.Root["/Names"]) == 0:
                del pdf.Root["/Names"]

        # Normalize negative /CapHeight across all pages & Form XObjects
        seen_fonts: set[int] = set()
        capheight_fixed = 0
        for page in pdf.pages:
            if "/Resources" in page.obj:
                capheight_fixed += _normalize_capheights(page.obj["/Resources"], seen_fonts)

        with pdf.open_metadata() as meta:
            meta["dc:title"] = "The Unstoppable River: The Science, History, and Mystery of Time"
            meta["dc:creator"] = ["The Unstoppable River Book Project"]
            meta["dc:description"] = (
                "Complete 7-Part, 23-Chapter Grand Folio (245 x 295 mm) illustrated atlas of Time: "
                "Horology & Optical/Nuclear Clocks, Deep Time, Biological & Subjective Time, "
                "Relativity, Entropy & Quantum Arrows, Time Travel, and the Semi-Infinite Life."
            )

        pdf.save(final_pdf_path, linearize=True)

    print(
        f"Post-processed full book PDF saved to {final_pdf_path} "
        f"({final_pdf_path.stat().st_size:,} bytes) | "
        f"pages={len(page_map)}, rewritten_links={rewritten_links}, capheight_normalized={capheight_fixed}"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--partial", action="store_true", help="Allow building while some Parts are still pending")
    args = parser.parse_args()

    out_html, pages, page_map = build_html(allow_partial=args.partial)
    raw_pdf = DIST_DIR / ".the_unstoppable_river.raw.pdf"
    final_pdf = DIST_DIR / "the_unstoppable_river.pdf"
    render_raw_pdf(out_html, raw_pdf, len(pages))
    postprocess_pdf(raw_pdf, final_pdf, page_map, allow_partial=args.partial)
    raw_pdf.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
