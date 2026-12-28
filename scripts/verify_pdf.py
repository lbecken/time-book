#!/usr/bin/env python3
"""Strict automated QA verification gate for Chromium-rendered PDF books."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw
import pikepdf

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "dist" / "sample_chapter_ch06.pdf"
QA_DIR = ROOT / "dist" / "qa_renders"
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


def verify_pdf_structure(pdf_path: Path) -> None:
    with pikepdf.open(pdf_path) as pdf:
        page_count = len(pdf.pages)
        print(f"[QA] Pages: {page_count}")
        assert page_count == 14, f"Expected exactly 14 pages in Grand Folio sample edition, got {page_count}"

        # Rule 1a: No deprecated /Dests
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
                assert float(d[2]) == 0.0 and float(d[3]) > 0 and d[4] is None, f"FAIL: Link /XYZ args invalid: {d}"
                rect = [float(x) for x in a.get("/Rect")]
                assert (rect[2] - rect[0]) > 1 and (rect[3] - rect[1]) > 1, f"FAIL: Zero-size /Rect on page {idx}"
                assert rect[0] >= mbox[0] - 2 and rect[2] <= mbox[2] + 2, f"FAIL: /Rect X out of MediaBox on page {idx}"
                link_count += 1
        assert link_count >= 18, f"Expected >= 18 internal navigation links, found {link_count}"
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
                dfs = fobj.get("/DescendantFonts", [])
                for df in dfs:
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


def verify_poppler_and_render(pdf_path: Path) -> None:
    # 1. Verify pdftohtml resolves TOC links cleanly on Page 3
    out = subprocess.check_output(
        ["pdftohtml", "-xml", "-i", "-stdout", "-f", "3", "-l", "3", str(pdf_path)],
        text=True,
    )
    for pg in (1, 4, 6, 13, 14):
        assert f'#{pg}"' in out, f"FAIL: pdftohtml TOC target #{pg} did not resolve on Page 3!"
    print("[QA] Poppler pdftohtml PASS: Page 3 TOC links cleanly resolve to target pages #1, #4, #6, #13, #14.")

    # 2. Render all 14 pages to PNG at 140 DPI for full visual inspection
    dpi = 140
    prefix = QA_DIR / "page"
    for old in QA_DIR.glob("*.png"):
        old.unlink()
    subprocess.check_call(["pdftoppm", "-png", "-r", str(dpi), str(pdf_path), str(prefix)])
    pngs = sorted(QA_DIR.glob("page-*.png"))
    assert len(pngs) == 14, f"Expected 14 rendered PNGs, got {len(pngs)}"
    print(f"[QA] Rendered {len(pngs)} page PNGs to {QA_DIR}")

    # 3. Text-selection geometry spot check on dense text page (Page 7 — Chapter 6 Hero)
    p7_png = QA_DIR / "page-07.png"
    if not p7_png.exists():
        p7_png = QA_DIR / "page-7.png"
    bbox_xml = subprocess.check_output(
        ["pdftotext", "-bbox-layout", "-f", "7", "-l", "7", str(pdf_path), "-"],
        text=True,
    )
    root = ET.fromstring(bbox_xml)
    ns = {"x": "http://www.w3.org/1999/xhtml"}
    img = Image.open(p7_png).convert("RGBA")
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
    out_bbox = QA_DIR / "qa_bbox_page7.png"
    Image.alpha_composite(img, overlay).convert("RGB").save(out_bbox)
    print(f"[QA] Text-selection bbox overlay saved ({word_cnt} words): {out_bbox}")


def main() -> int:
    verify_pdf_structure(PDF_PATH)
    verify_poppler_and_render(PDF_PATH)
    print("\nALL PDF PUBLISHING QA GATES PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
