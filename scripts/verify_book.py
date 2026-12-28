#!/usr/bin/env python3
"""Strict automated QA verification gate for the complete Grand Folio book PDF."""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw
import pikepdf

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "dist" / "the_unstoppable_river.pdf"
QA_DIR = ROOT / "dist" / "qa_book_renders"
QA_DIR.mkdir(parents=True, exist_ok=True)


def walk_fonts(resources: pikepdf.Object, found: dict[tuple[int, int], pikepdf.Object]) -> None:
    if not isinstance(resources, pikepdf.Dictionary):
        return
    if "/Font" in resources and isinstance(resources["/Font"], pikepdf.Dictionary):
        for _, fobj in resources["/Font"].items():
            if isinstance(fobj, pikepdf.Dictionary) and fobj.is_indirect:
                found[fobj.objgen] = fobj
    if "/XObject" in resources and isinstance(resources["/XObject"], pikepdf.Dictionary):
        for _, xobj in resources["/XObject"].items():
            if isinstance(xobj, pikepdf.Stream) and xobj.get("/Subtype") == pikepdf.Name("/Form"):
                if "/Resources" in xobj:
                    walk_fonts(xobj["/Resources"], found)


def verify_pdf_structure(pdf_path: Path, min_pages: int = 100) -> int:
    with pikepdf.open(pdf_path) as pdf:
        page_count = len(pdf.pages)
        print(f"[QA] Pages: {page_count}")
        assert page_count >= min_pages, f"Expected >= {min_pages} pages, got {page_count}"

        # Rule 1a: Zero deprecated /Dests
        assert "/Dests" not in pdf.Root, "FAIL: /Catalog /Dests still present!"
        if "/Names" in pdf.Root:
            assert "/Dests" not in pdf.Root["/Names"], "FAIL: /Catalog /Names /Dests still present!"
        print("[QA] Rule 1a PASS: Zero deprecated /Dests tables.")

        # Rule 1b: Every internal /Link has explicit /GoTo /XYZ 0 top null
        page_objgens = {p.obj.objgen: idx + 1 for idx, p in enumerate(pdf.pages)}
        link_count = 0
        for idx, page in enumerate(pdf.pages, start=1):
            mbox = [float(x) for x in page.obj.get("/MediaBox")]
            annots = page.obj.get("/Annots", [])
            for a in annots:
                if a.get("/Subtype") != pikepdf.Name("/Link"):
                    continue
                act = a.get("/A")
                if isinstance(act, pikepdf.Dictionary) and act.get("/S") == pikepdf.Name("/URI"):
                    continue
                assert "/Dest" not in a, f"FAIL: Page {idx} link still has /Dest"
                assert isinstance(act, pikepdf.Dictionary), f"FAIL: Page {idx} link missing /A"
                assert act.get("/S") == pikepdf.Name("/GoTo"), f"FAIL: Page {idx} link /S != /GoTo"
                d = act.get("/D")
                assert isinstance(d, pikepdf.Array) and len(d) == 5, f"FAIL: Invalid /D array on page {idx}"
                assert d[0].objgen in page_objgens, f"FAIL: Link on page {idx} targets invalid page"
                assert d[1] == pikepdf.Name("/XYZ"), f"FAIL: Link on page {idx} not /XYZ"
                assert float(d[2]) == 0.0 and float(d[3]) > 0 and d[4] is None, f"FAIL: Invalid /XYZ args: {d}"
                rect = [float(x) for x in a.get("/Rect")]
                assert (rect[2] - rect[0]) > 1 and (rect[3] - rect[1]) > 1, f"FAIL: Zero-size /Rect on page {idx}"
                assert rect[0] >= mbox[0] - 2 and rect[2] <= mbox[2] + 2, f"FAIL: /Rect X out of MediaBox on page {idx}"
                link_count += 1
        assert link_count >= 50, f"Expected >= 50 internal navigation links, found {link_count}"
        print(f"[QA] Rule 1b PASS: {link_count} internal /Link annotations verified (/GoTo /XYZ 0 top null).")

        # Rule 1c: Outlines exist
        assert "/Outlines" in pdf.Root, "FAIL: PDF /Outlines missing!"
        print("[QA] Rule 1c PASS: Hierarchical PDF /Outlines present.")

        # Rule 2: 0 /Type3 fonts, all /Type0 CIDFonts with valid metrics & positive /CapHeight
        fonts: dict[tuple[int, int], pikepdf.Object] = {}
        for page in pdf.pages:
            if "/Resources" in page.obj:
                walk_fonts(page.obj["/Resources"], fonts)

        type0_cnt, type3_cnt = 0, 0
        for objgen, fobj in fonts.items():
            sub = str(fobj.get("/Subtype"))
            base = str(fobj.get("/BaseFont", "?"))
            if sub == "/Type3":
                type3_cnt += 1
                print(f"  [ERROR] Found Type3 font: {base} ({objgen})")
            elif sub == "/Type0":
                type0_cnt += 1
                for df in fobj.get("/DescendantFonts", []):
                    fd = df.get("/FontDescriptor")
                    if fd:
                        ascent = float(fd.get("/Ascent", 0))
                        descent = float(fd.get("/Descent", 0))
                        cap = float(fd.get("/CapHeight", 0))
                        assert ascent > 0, f"FAIL: Non-positive /Ascent on {base}: {ascent}"
                        assert descent < 0, f"FAIL: Non-negative /Descent on {base}: {descent}"
                        assert cap > 0, f"FAIL: Non-positive /CapHeight on {base}: {cap}"
        assert type3_cnt == 0, f"FAIL: Found {type3_cnt} /Type3 fonts (must be 0)!"
        assert type0_cnt > 0, "FAIL: No /Type0 fonts found!"
        print(f"[QA] Rule 2 PASS: {type0_cnt} unique /Type0 CIDFonts, 0 /Type3 fonts, all /CapHeight > 0.")
        return page_count


def verify_poppler_and_render(pdf_path: Path, page_count: int, render_pages: list[int] | None = None) -> None:
    # 1. Verify Page 3 TOC resolves internal links cleanly via Poppler pdftohtml
    out = subprocess.check_output(
        ["pdftohtml", "-xml", "-i", "-stdout", "-f", "3", "-l", "3", str(pdf_path)],
        text=True,
    )
    anchor_hits = out.count('href="')
    assert anchor_hits >= 15, f"FAIL: Expected >= 15 resolved TOC links on Page 3, found {anchor_hits}"
    print(f"[QA] Poppler pdftohtml PASS: Page 3 TOC resolves {anchor_hits} target links cleanly.")

    # 2. Render selected pages (or all pages if render_pages is None)
    dpi = 130
    for old in QA_DIR.glob("*.png"):
        old.unlink()
    if render_pages is None:
        subprocess.check_call(["pdftoppm", "-png", "-r", str(dpi), str(pdf_path), str(QA_DIR / "page")])
        pngs = sorted(QA_DIR.glob("page-*.png"))
        print(f"[QA] Rendered all {len(pngs)} pages to {QA_DIR}")
    else:
        for pg in render_pages:
            if 1 <= pg <= page_count:
                subprocess.check_call(
                    ["pdftoppm", "-png", "-r", str(dpi), "-f", str(pg), "-l", str(pg), str(pdf_path), str(QA_DIR / "page")]
                )
        pngs = sorted(QA_DIR.glob("page-*.png"))
        print(f"[QA] Rendered {len(pngs)} selected QA pages to {QA_DIR}")

    # 3. Text-selection bbox check on first available hero prose page (default Page 8)
    check_pg = 8 if page_count >= 8 else 4
    subprocess.check_call(
        ["pdftoppm", "-png", "-r", str(dpi), "-f", str(check_pg), "-l", str(check_pg), str(pdf_path), str(QA_DIR / "bbox_src")]
    )
    src_png = sorted(QA_DIR.glob("bbox_src-*.png"))[0]
    bbox_xml = subprocess.check_output(
        ["pdftotext", "-bbox-layout", "-f", str(check_pg), "-l", str(check_pg), str(pdf_path), "-"],
        text=True,
    )
    root = ET.fromstring(bbox_xml)
    ns = {"x": "http://www.w3.org/1999/xhtml"}
    img = Image.open(src_png).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    scale = dpi / 72.0
    word_cnt = 0
    for w in root.findall(".//x:word", ns):
        x0 = float(w.attrib["xMin"]) * scale
        y0 = float(w.attrib["yMin"]) * scale
        x1 = float(w.attrib["xMax"]) * scale
        y1 = float(w.attrib["yMax"]) * scale
        draw.rectangle([x0, y0, x1, y1], fill=(30, 53, 107, 45), outline=(30, 53, 107, 145), width=1)
        word_cnt += 1
    out_bbox = QA_DIR / f"qa_bbox_page{check_pg}.png"
    Image.alpha_composite(img, overlay).convert("RGB").save(out_bbox)
    src_png.unlink(missing_ok=True)
    print(f"[QA] Text-selection bbox overlay saved ({word_cnt} words): {out_bbox}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-pages", type=int, default=100)
    parser.add_argument("--render-all", action="store_true")
    parser.add_argument("--pages", type=str, default="", help="Comma-separated page numbers to render")
    args = parser.parse_args()

    page_count = verify_pdf_structure(PDF_PATH, min_pages=args.min_pages)
    if args.render_all:
        render_list = None
    elif args.pages:
        render_list = [int(x.strip()) for x in args.pages.split(",") if x.strip()]
    else:
        render_list = [1, 3, 5, 6, 7, 8]
    verify_poppler_and_render(PDF_PATH, page_count, render_pages=render_list)
    print("\nALL FULL-BOOK PDF PUBLISHING QA GATES PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
