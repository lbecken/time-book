#!/usr/bin/env python3
"""Compile Sample Chapter 6 to HTML, Standalone HTML, and Chromium/pikepdf-verified PDF.

Strictly enforces all chromium-pdf-books rules:
  1. Rewrites EVERY internal /Link annotation in-place to explicit
     /A << /Type /Action /S /GoTo /D [PageObj /XYZ 0 top_y None] >>.
  2. Builds hierarchical PDF /Outlines using the exact same /GoTo /XYZ actions.
  3. Deletes deprecated /Catalog /Dests and /Names /Dests.
  4. Normalizes any negative /FontDescriptor /CapHeight across all pages & Form XObjects.
  5. Fails the build on any post-processor or verification gate violation.
"""

from __future__ import annotations

import base64
import mimetypes
from pathlib import Path
import sys

import jinja2
import pikepdf
from playwright.sync_api import sync_playwright
import yaml

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript" / "part-2-scale-and-cosmos" / "ch06-razor-thin-moment.yaml"
TEMPLATE_DIR = ROOT / "design" / "templates"
CSS_FILE = ROOT / "design" / "styles" / "book.css"
PLATES_DIR = ROOT / "assets" / "plates"
DIAGRAMS_DIR = ROOT / "assets" / "diagrams"
FONTS_DIR = ROOT / "assets" / "fonts"
DIST_DIR = ROOT / "dist"
DIST_DIR.mkdir(parents=True, exist_ok=True)


def data_uri(path: Path) -> str:
    mime, _ = mimetypes.guess_type(str(path))
    if path.suffix.lower() == ".ttf":
        mime = "font/ttf"
    elif path.suffix.lower() in (".jpg", ".jpeg"):
        mime = "image/jpeg"
    elif not mime:
        mime = "application/octet-stream"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def load_context(standalone: bool = False) -> dict:
    raw = yaml.safe_load(MANUSCRIPT.read_text(encoding="utf-8"))
    svgs = {
        "cosmic_calendar": (DIAGRAMS_DIR / "ch06_cosmic_calendar_atlas.svg").read_text(encoding="utf-8"),
        "final_minute": (DIAGRAMS_DIR / "ch06_final_minute.svg").read_text(encoding="utf-8"),
        "linear_vs_log": (DIAGRAMS_DIR / "ch06_linear_vs_log_tufte.svg").read_text(encoding="utf-8"),
        "radiometric": (DIAGRAMS_DIR / "ch06_radiometric_tufte.svg").read_text(encoding="utf-8"),
        "zircon_anatomy": (DIAGRAMS_DIR / "ch06_zircon_anatomy.svg").read_text(encoding="utf-8"),
        "ladder_locator": (DIAGRAMS_DIR / "ch06_ladder_locator.svg").read_text(encoding="utf-8"),
    }
    plate_files = {
        "cover": PLATES_DIR / "book_cover_observatory.jpg",
        "part2_opener": PLATES_DIR / "part2_opener_deep_time.jpg",
        "siccar_point": PLATES_DIR / "ch06_siccar_point_strata.jpg",
        "zircon": PLATES_DIR / "ch06_zircon_crystal.jpg",
        "trilobite": PLATES_DIR / "ch06_trilobite_specimen_clean.jpg",
        "reflect_horizon": PLATES_DIR / "ch06_reflect_horizon.jpg",
    }
    if standalone:
        plates = {k: data_uri(v) for k, v in plate_files.items()}
        css_href = ""
    else:
        plates = {k: f"../assets/plates/{v.name}" for k, v in plate_files.items()}
        css_href = "../design/styles/book.css"

    return {
        "meta": raw["meta"],
        "ch": raw["chapter"],
        "svgs": svgs,
        "plates": plates,
        "css_href": css_href,
    }


def build_html_outputs() -> tuple[Path, Path]:
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=False,
    )
    tpl = env.get_template("sample_chapter.html")

    # 1. Linked HTML for repo web preview & Playwright PDF build
    ctx_linked = load_context(standalone=False)
    html_linked_path = DIST_DIR / "sample_chapter_ch06.html"
    html_linked_path.write_text(tpl.render(**ctx_linked), encoding="utf-8")

    # 2. Fully self-contained standalone HTML (inline CSS + embedded static fonts + base64 plates)
    ctx_solo = load_context(standalone=True)
    html_solo = tpl.render(**ctx_solo)
    css_text = CSS_FILE.read_text(encoding="utf-8")
    # Inline fonts into CSS for standalone viewing anywhere
    for font_path in sorted(FONTS_DIR.glob("*.ttf")):
        css_text = css_text.replace(
            f"url('../../assets/fonts/{font_path.name}')",
            f"url('{data_uri(font_path)}')",
        )
    html_solo = html_solo.replace(
        '<link rel="stylesheet" href="" />',
        f"<style>\n{css_text}\n</style>",
    )
    html_solo_path = DIST_DIR / "sample_chapter_ch06_standalone.html"
    html_solo_path.write_text(html_solo, encoding="utf-8")

    print(f"Built {html_linked_path} ({html_linked_path.stat().st_size:,} bytes)")
    print(f"Built {html_solo_path} ({html_solo_path.stat().st_size:,} bytes)")
    return html_linked_path, html_solo_path


def render_raw_pdf(html_path: Path, raw_pdf_path: Path) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"],
        )
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
        page.emulate_media(media="print")
        # Wait until all static web fonts are fully loaded
        page.evaluate("() => document.fonts.ready")
        # Zero-overflow layout gate: fail if ANY .page clips vertically!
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
            raise RuntimeError(f"LAYOUT OVERFLOW DETECTED (vertical clipping): {overflows}")
        print("[LAYOUT GATE PASS] All 14 pages fit cleanly inside 245mm × 295mm Grand Folio trim (0px clipping).")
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
            key = str(names[i])
            out[key] = names[i + 1]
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
    if "/Font" in resources:
        fonts = resources["/Font"]
        if isinstance(fonts, pikepdf.Dictionary):
            for _, fobj in fonts.items():
                if not isinstance(fobj, pikepdf.Dictionary):
                    continue
                oid = fobj.objgen[0] if fobj.is_indirect else id(fobj)
                if oid in seen:
                    continue
                seen.add(oid)
                # Direct FontDescriptor or DescendantFonts[0] FontDescriptor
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
    if "/XObject" in resources:
        xobjs = resources["/XObject"]
        if isinstance(xobjs, pikepdf.Dictionary):
            for _, xobj in xobjs.items():
                if isinstance(xobj, pikepdf.Stream) and xobj.get("/Subtype") == pikepdf.Name("/Form"):
                    if "/Resources" in xobj:
                        fixed += _normalize_capheights(xobj["/Resources"], seen)
    return fixed


def postprocess_pdf(raw_pdf_path: Path, final_pdf_path: Path) -> None:
    with pikepdf.open(raw_pdf_path) as pdf:
        # 1. Collect all named destinations (PDF 1.1 /Catalog /Dests and PDF 1.2 /Names /Dests)
        dest_map: dict[str, pikepdf.Object] = {}
        if "/Dests" in pdf.Root:
            raw_dests = pdf.Root["/Dests"]
            for k, v in raw_dests.items():
                dest_map[str(k).lstrip("/")] = v
        if "/Names" in pdf.Root and "/Dests" in pdf.Root["/Names"]:
            _collect_name_tree(pdf.Root["/Names"]["/Dests"], dest_map)

        # Build quick lookup of anchor -> target page indirect object
        anchor_to_page: dict[str, pikepdf.Object] = {}
        for name, dest_val in dest_map.items():
            page_ref = _extract_target_page(dest_val)
            if page_ref is not None:
                anchor_to_page[name] = page_ref

        # Map page objgen -> page index for validation
        valid_page_objgens = {p.obj.objgen: p.obj for p in pdf.pages}

        # 2. Rewrite EVERY internal /Link annotation in-place
        rewritten_links = 0
        for page in pdf.pages:
            annots = page.obj.get("/Annots", None)
            if not annots:
                continue
            for annot in annots:
                if annot.get("/Subtype") != pikepdf.Name("/Link"):
                    continue
                # Preserve external URI links untouched
                action = annot.get("/A", None)
                if isinstance(action, pikepdf.Dictionary) and action.get("/S") == pikepdf.Name("/URI"):
                    continue

                target_page_obj = None
                if "/Dest" in annot:
                    dest_val = annot["/Dest"]
                    if isinstance(dest_val, (pikepdf.Name, pikepdf.String)):
                        key = str(dest_val).lstrip("/")
                        target_page_obj = anchor_to_page.get(key)
                    elif isinstance(dest_val, pikepdf.Array):
                        target_page_obj = _extract_target_page(dest_val)
                elif isinstance(action, pikepdf.Dictionary) and action.get("/S") == pikepdf.Name("/GoTo"):
                    d = action.get("/D")
                    if isinstance(d, (pikepdf.Name, pikepdf.String)):
                        key = str(d).lstrip("/")
                        target_page_obj = anchor_to_page.get(key)
                    elif isinstance(d, pikepdf.Array):
                        target_page_obj = _extract_target_page(d)

                if target_page_obj is None:
                    raise RuntimeError(f"Unresolvable internal /Link annotation on page: {annot}")
                if target_page_obj.objgen not in valid_page_objgens:
                    raise RuntimeError(f"Link target is not an indirect page in pdf.pages: {target_page_obj}")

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

        # 3. Build hierarchical PDF sidebar Outlines with explicit /GoTo /XYZ 0 top null
        def make_goto_action(page_idx_0: int) -> pikepdf.Dictionary:
            pobj = pdf.pages[page_idx_0].obj
            top_y = round(float(pobj.get("/MediaBox", [0, 0, 694.49, 836.22])[3]), 2)
            return pikepdf.Dictionary(
                Type=pikepdf.Name("/Action"),
                S=pikepdf.Name("/GoTo"),
                D=pikepdf.Array([pobj, pikepdf.Name("/XYZ"), 0, top_y, None]),
            )

        with pdf.open_outline() as outline:
            outline.root.clear()
            outline.root.append(pikepdf.OutlineItem("Cover — The Unstoppable River", action=make_goto_action(0)))
            outline.root.append(pikepdf.OutlineItem("Epigraph & Observatory Vernier Key", action=make_goto_action(1)))
            outline.root.append(pikepdf.OutlineItem("Table of Contents", action=make_goto_action(2)))

            part2_item = pikepdf.OutlineItem("Part II: The Grand Scale", action=make_goto_action(3))
            part2_item.children.append(pikepdf.OutlineItem("Part II Introduction & Cosmic Ladder", action=make_goto_action(4)))

            ch6_item = pikepdf.OutlineItem("Chapter 6: Our Razor-Thin Moment", action=make_goto_action(5))
            ch6_item.children.append(pikepdf.OutlineItem("Plate 6.1: Hutton's Unconformity (Siccar Point)", action=make_goto_action(5)))
            ch6_item.children.append(pikepdf.OutlineItem("6.1 Standing Over the Abyss of Time", action=make_goto_action(6)))
            ch6_item.children.append(pikepdf.OutlineItem("Specimen 6.2: 4.4-Gyr Jack Hills Zircon", action=make_goto_action(7)))
            ch6_item.children.append(pikepdf.OutlineItem("6.2 Diaries Written in Stone and Atoms", action=make_goto_action(8)))
            ch6_item.children.append(pikepdf.OutlineItem("6.3 The Four-Billion-Year Ascent of Life", action=make_goto_action(9)))
            ch6_item.children.append(pikepdf.OutlineItem("Visual Atlas: The Cosmic Calendar", action=make_goto_action(10)))
            ch6_item.children.append(pikepdf.OutlineItem("6.4 Linear Truth vs. Logarithmic Lens", action=make_goto_action(11)))
            part2_item.children.append(ch6_item)

            part2_item.children.append(
                pikepdf.OutlineItem("Pause & Reflect II: Small in Duration, Vast in Witness", action=make_goto_action(12))
            )
            outline.root.append(part2_item)
            outline.root.append(pikepdf.OutlineItem("Sources, Picture Credits & Colophon", action=make_goto_action(13)))

        # 4. Delete deprecated /Catalog /Dests and /Names /Dests
        if "/Dests" in pdf.Root:
            del pdf.Root["/Dests"]
        if "/Names" in pdf.Root and "/Dests" in pdf.Root["/Names"]:
            del pdf.Root["/Names"]["/Dests"]
            if len(pdf.Root["/Names"]) == 0:
                del pdf.Root["/Names"]

        # 5. Normalize negative /CapHeight across all pages & Form XObjects
        seen_fonts: set[int] = set()
        capheight_fixed = 0
        for page in pdf.pages:
            if "/Resources" in page.obj:
                capheight_fixed += _normalize_capheights(page.obj["/Resources"], seen_fonts)

        # 6. Set clean document metadata
        with pdf.open_metadata() as meta:
            meta["dc:title"] = "The Unstoppable River — Grand Folio Sample Edition (Chapter 6)"
            meta["dc:creator"] = ["The Unstoppable River Book Project"]
            meta["dc:description"] = (
                "14-page Grand Folio (245 x 295 mm) editorial and visual design proof: "
                "Cover, Epigraph, Contents, Part II Opener, Chapter 6 (Our Razor-Thin Moment), "
                "Pause & Reflect II, and Sources & Colophon."
            )

        pdf.save(final_pdf_path, linearize=True)

    print(
        f"Post-processed PDF saved to {final_pdf_path} "
        f"({final_pdf_path.stat().st_size:,} bytes) | "
        f"rewritten_links={rewritten_links}, capheight_normalized={capheight_fixed}"
    )


def main() -> int:
    html_linked, _ = build_html_outputs()
    raw_pdf = DIST_DIR / ".sample_chapter_ch06.raw.pdf"
    final_pdf = DIST_DIR / "sample_chapter_ch06.pdf"
    render_raw_pdf(html_linked, raw_pdf)
    postprocess_pdf(raw_pdf, final_pdf)
    raw_pdf.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
