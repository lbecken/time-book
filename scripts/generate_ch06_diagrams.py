#!/usr/bin/env python3
"""Generate publication-grade vector SVG diagrams for Chapter 6 (Deep Time)."""

from pathlib import Path
import math

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "diagrams"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Book design palette (Part II: Cosmic Indigo + Archival Brass + Ivory)
BG = "#FAF8F3"
CARD = "#FFFFFF"
INK = "#1B1F26"
MUTED = "#555E6D"
RULE = "#D9D2C5"
INDIGO = "#2B3A8A"
INDIGO_DARK = "#192356"
INDIGO_LIGHT = "#E6E9F6"
GOLD = "#B47B17"
GOLD_LIGHT = "#F8EFE0"
TEAL = "#0E7470"
CORAL = "#C44D2D"
CRIMSON = "#9B1C31"
SAGE = "#2A6049"

FONT_SANS = "'BookSans', 'IBM Plex Sans', sans-serif"
FONT_SERIF = "'BookSerif', 'IBM Plex Serif', serif"
FONT_MONO = "'BookMono', 'IBM Plex Mono', monospace"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_cosmic_calendar_svg() -> str:
    """Diagram 1: The Cosmic Calendar (13.8 Gyr = 1 Year) + Zoom on Dec 31 Final Minute."""
    W, H = 960, 610
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="The Cosmic Calendar mapping 13.8 billion years onto a single calendar year">',
        "<defs>",
        '  <linearGradient id="indigoGrad" x1="0" y1="0" x2="1" y2="0">',
        f'    <stop offset="0%" stop-color="{INDIGO_DARK}"/>',
        f'    <stop offset="100%" stop-color="{INDIGO}"/>',
        "  </linearGradient>",
        '  <linearGradient id="goldBar" x1="0" y1="0" x2="1" y2="0">',
        '    <stop offset="0%" stop-color="#2B3A8A"/>',
        '    <stop offset="58%" stop-color="#5B4B9A"/>',
        '    <stop offset="86%" stop-color="#B47B17"/>',
        '    <stop offset="100%" stop-color="#C44D2D"/>',
        "  </linearGradient>",
        "</defs>",
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="8" fill="{BG}" stroke="{RULE}" stroke-width="1.2"/>',
        f'<rect x="0" y="0" width="{W}" height="54" rx="8" fill="url(#indigoGrad)"/>',
        f'<rect x="0" y="38" width="{W}" height="16" fill="url(#indigoGrad)"/>',
        f'<text x="24" y="23" font-family="{FONT_SANS}" font-size="10.8" font-weight="600" letter-spacing="1.5" fill="#D5DCF8">VISUAL ATLAS • SCALE COMPRESSION (1 DAY = 37.8 MILLION YEARS)</text>',
        f'<text x="24" y="43" font-family="{FONT_SERIF}" font-size="18.5" font-weight="700" fill="#FFFFFF">The Cosmic Calendar: 13.8 Billion Years in a Single Year</text>',
        f'<text x="{W - 24}" y="40" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" fill="#E8D2A6">1 sec = 437.5 yr  |  1 min = 26,250 yr</text>',
    ]

    months = [
        ("JANUARY", "13.8–12.6 Gyr", INDIGO, [
            ("Jan 1, 00:00", "Big Bang & Inflation"),
            ("Jan 1, 00:14", "Cosmic Microwave Background"),
            ("Jan 10", "First Stars & Galaxies (JWST)"),
        ]),
        ("FEBRUARY", "12.6–11.5 Gyr", INDIGO, [
            ("Feb", "Early galaxy assembly &"),
            ("", "quasar supermassive black holes"),
        ]),
        ("MARCH", "11.5–10.3 Gyr", INDIGO, [
            ("Mar 15", "Proto-Milky Way halo begins"),
            ("", "accreting dwarf galaxies"),
        ]),
        ("APRIL", "10.3–9.2 Gyr", INDIGO, [
            ("Apr", "Peak cosmic star formation"),
            ("", "('Cosmic Noon' epoch)"),
        ]),
        ("MAY", "9.2–8.0 Gyr", "#3B4B9A", [
            ("May 1", "Milky Way spiral disk forms;"),
            ("", "heavy elements enrich gas"),
        ]),
        ("JUNE", "8.0–6.9 Gyr", "#3B4B9A", [
            ("Jun", "Supernovae seed interstellar"),
            ("", "clouds with C, O, Si, and Fe"),
        ]),
        ("JULY", "6.9–5.7 Gyr", "#3B4B9A", [
            ("Jul", "Dark energy begins competing"),
            ("", "with cosmic gravitational pull"),
        ]),
        ("AUGUST", "5.7–4.6 Gyr", "#3B4B9A", [
            ("Aug", "Pre-solar molecular cloud"),
            ("", "collapses in Orion Spur"),
        ]),
        ("SEPTEMBER", "4.6–3.4 Gyr", TEAL, [
            ("Sep 2", "Sun & Earth form (4.54 Gyr)"),
            ("Sep 6", "Jack Hills zircons (4.40 Gyr)"),
            ("Sep 14", "Earliest life on Earth (~4.0 Gyr)"),
        ]),
        ("OCTOBER", "3.4–2.3 Gyr", TEAL, [
            ("Oct 12", "Photosynthetic cyanobacteria"),
            ("Oct 29", "Great Oxidation (~2.4 Gyr)"),
        ]),
        ("NOVEMBER", "2.3–1.1 Gyr", SAGE, [
            ("Nov 9", "Complex eukaryotic cells"),
            ("Nov 28", "Multicellularity emerges"),
        ]),
        ("DECEMBER", "1.1 Gyr – Now", GOLD, [
            ("Dec 17", "Cambrian Explosion (539 Myr)"),
            ("Dec 25–30", "Dinosaurs (impact Dec 30)"),
            ("Dec 31, 23:48", "Homo sapiens (300,000 yr)"),
        ]),
    ]

    cols = 4
    margin_x = 22
    gap_x, gap_y = 12, 9
    card_w = (W - 2 * margin_x - (cols - 1) * gap_x) / cols
    card_h = 104
    start_y = 63

    for idx, (mname, era, accent, events) in enumerate(months):
        r, c = divmod(idx, cols)
        x = margin_x + c * (card_w + gap_x)
        y = start_y + r * (card_h + gap_y)
        is_dec = mname == "DECEMBER"
        fill = GOLD_LIGHT if is_dec else CARD
        stroke = GOLD if is_dec else RULE
        sw = 2.0 if is_dec else 1.0

        lines.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{card_w:.1f}" height="{card_h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        lines.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{card_w:.1f}" height="22" rx="5" fill="{accent}"/>')
        lines.append(f'<rect x="{x:.1f}" y="{y + 14:.1f}" width="{card_w:.1f}" height="8" fill="{accent}"/>')
        lines.append(f'<text x="{x + 9:.1f}" y="{y + 15:.1f}" font-family="{FONT_SANS}" font-size="10.6" font-weight="700" letter-spacing="0.8" fill="#FFFFFF">{mname}</text>')
        lines.append(f'<text x="{x + card_w - 8:.1f}" y="{y + 14.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.5" fill="#E8ECF8">{esc(era)}</text>')

        ey = y + 36
        for date_lbl, desc in events:
            if date_lbl:
                lines.append(f'<circle cx="{x + 11:.1f}" cy="{ey - 3.2:.1f}" r="2.3" fill="{accent}"/>')
                combined_len = len(date_lbl) + 2 + len(desc)
                if combined_len <= 34:
                    lines.append(
                        f'<text x="{x + 18:.1f}" y="{ey:.1f}" font-family="{FONT_SANS}" font-size="9.0" fill="{MUTED}">'
                        f'<tspan font-weight="700" fill="{INK}">{esc(date_lbl)}:</tspan> {esc(desc)}</text>'
                    )
                    ey += 16.5
                else:
                    lines.append(
                        f'<text x="{x + 18:.1f}" y="{ey:.1f}" font-family="{FONT_SANS}" font-size="9.0" font-weight="700" fill="{INK}">{esc(date_lbl)}:</text>'
                    )
                    lines.append(
                        f'<text x="{x + 18:.1f}" y="{ey + 10.8:.1f}" font-family="{FONT_SANS}" font-size="8.8" fill="{MUTED}">{esc(desc)}</text>'
                    )
                    ey += 23.0
            else:
                lines.append(f'<text x="{x + 18:.1f}" y="{ey - 3.5:.1f}" font-family="{FONT_SANS}" font-size="8.9" fill="{MUTED}">{esc(desc)}</text>')
                ey += 14.5

    # Connector funnel from December card down to the Final Minute Zoom Panel
    dec_x = margin_x + 3 * (card_w + gap_x)
    dec_bottom = start_y + 2 * (card_h + gap_y) + card_h
    zoom_y = 415
    lines.append(f'<polygon points="{dec_x + card_w - 28:.1f},{dec_bottom:.1f} {dec_x + card_w - 6:.1f},{dec_bottom:.1f} {W - 22},{zoom_y} 22,{zoom_y}" fill="{GOLD}" opacity="0.13"/>')
    lines.append(f'<line x1="{dec_x + card_w - 28:.1f}" y1="{dec_bottom:.1f}" x2="22" y2="{zoom_y}" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    lines.append(f'<line x1="{dec_x + card_w - 6:.1f}" y1="{dec_bottom:.1f}" x2="{W - 22}" y2="{zoom_y}" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="4 3"/>')

    # Zoom Box: Final 60 Seconds of Dec 31
    zoom_h = 178
    lines.append(f'<rect x="22" y="{zoom_y}" width="{W - 44}" height="{zoom_h}" rx="7" fill="{CARD}" stroke="{GOLD}" stroke-width="1.6"/>')
    lines.append(f'<rect x="22" y="{zoom_y}" width="{W - 44}" height="28" rx="7" fill="{INDIGO_DARK}"/>')
    lines.append(f'<rect x="22" y="{zoom_y + 18}" width="{W - 44}" height="10" fill="{INDIGO_DARK}"/>')
    lines.append(f'<text x="36" y="{zoom_y + 18.5}" font-family="{FONT_SANS}" font-size="11.2" font-weight="700" letter-spacing="1.0" fill="#F6D58E">MAGNIFIED ×525,600  •  THE FINAL 60 SECONDS OF DECEMBER 31 (23:59:00 – 24:00:00)</text>')

    bx, bw, by = 52, W - 104, zoom_y + 87
    lines.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="12" rx="6" fill="url(#goldBar)"/>')

    for sec in range(0, 61, 10):
        tx = bx + (sec / 60.0) * bw
        lines.append(f'<line x1="{tx:.1f}" y1="{by - 4}" x2="{tx:.1f}" y2="{by + 16}" stroke="{INK}" stroke-width="1"/>')
        lbl = "24:00:00" if sec == 60 else f"23:59:{sec:02d}"
        lines.append(f'<text x="{tx:.1f}" y="{by + 29}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" fill="{MUTED}">{lbl}</text>')

    # Carefully separated callouts with clean angled leaders where milestones crowd near midnight!
    zoom_milestones = [
        (3.0, "above", 0, "start", "23:59:03", "Cave paintings &", "Ice Age art (~25 kyr)", INDIGO),
        (32.6, "above", -12, "middle", "23:59:32", "Agriculture & first", "villages (~12 kyr)", "#5B4B9A"),
        (48.1, "below", -80, "end", "23:59:48", "Invention of writing", "& Bronze Age (~5.2 kyr)", GOLD),
        (54.3, "above", 18, "end", "23:59:54", "Classical Greece, Buddha,", "Rome & Silk Road (~2.5 kyr)", CORAL),
        (59.3, "below", 4, "end", "23:59:59", "FINAL SECOND: Modern Science,", "Relativity, Space Age & You", CRIMSON),
    ]

    for sec, pos, xoff, anchor, ts, l1, l2, col in zoom_milestones:
        mx = bx + (sec / 60.0) * bw
        lx = mx + xoff
        lines.append(f'<circle cx="{mx:.1f}" cy="{by + 6}" r="5.5" fill="#FFFFFF" stroke="{col}" stroke-width="2.5"/>')
        if pos == "above":
            lines.append(f'<polyline points="{mx:.1f},{by} {mx:.1f},{by - 12} {lx:.1f},{by - 16}" fill="none" stroke="{col}" stroke-width="1.3"/>')
            lines.append(f'<text x="{lx:.1f}" y="{by - 33}" text-anchor="{anchor}" font-family="{FONT_SANS}" font-size="9.6" font-weight="700" fill="{col}">{ts} — {esc(l1)}</text>')
            lines.append(f'<text x="{lx:.1f}" y="{by - 20}" text-anchor="{anchor}" font-family="{FONT_SANS}" font-size="9.3" fill="{INK}">{esc(l2)}</text>')
        else:
            lines.append(f'<polyline points="{mx:.1f},{by + 12} {mx:.1f},{by + 42} {lx:.1f},{by + 46}" fill="none" stroke="{col}" stroke-width="1.3"/>')
            lines.append(f'<text x="{lx:.1f}" y="{by + 58}" text-anchor="{anchor}" font-family="{FONT_SANS}" font-size="9.6" font-weight="700" fill="{col}">{ts} — {esc(l1)}</text>')
            lines.append(f'<text x="{lx:.1f}" y="{by + 71}" text-anchor="{anchor}" font-family="{FONT_SANS}" font-size="9.3" fill="{INK}">{esc(l2)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_linear_vs_log_svg() -> str:
    """Diagram 2: Linear vs. Logarithmic Deep Time Comparison (Zero overlapping labels)."""
    W, H = 960, 385
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Comparison of Linear versus Logarithmic representations of 13.8 billion years">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="8" fill="{BG}" stroke="{RULE}" stroke-width="1.2"/>',
        f'<text x="24" y="27" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" letter-spacing="1.4" fill="{INDIGO}">SCALE PERCEPTION  •  WHY LINEAR INTUITION BREAKS IN DEEP TIME</text>',
        f'<text x="24" y="49" font-family="{FONT_SERIF}" font-size="17.8" font-weight="700" fill="{INK}">The Same 13.8 Billion Years: Linear Truth vs. Logarithmic Lens</text>',
        f'<line x1="24" y1="59" x2="{W - 24}" y2="59" stroke="{RULE}" stroke-width="1"/>',
    ]

    # TRACK A: LINEAR SCALE
    lx, lw, ly = 44, W - 88, 108
    lines.append(f'<text x="{lx}" y="79" font-family="{FONT_SANS}" font-size="11.2" font-weight="700" fill="{INK}">A. TRUE LINEAR SCALE — Every pixel equals ~15.8 million years</text>')
    lines.append(f'<text x="{lx + lw}" y="79" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="{CORAL}">Homo sapiens = 0.0022% of bar width (invisible without zoom)</text>')

    def lin_x(gyr_ago: float) -> float:
        return lx + ((13.8 - gyr_ago) / 13.8) * lw

    x_earth = lin_x(4.54)
    x_life = lin_x(4.0)
    x_camb = lin_x(0.539)
    x_now = lin_x(0.0)

    lines.append(f'<rect x="{lx}" y="{ly}" width="{x_earth - lx:.1f}" height="30" rx="4" fill="{INDIGO_DARK}"/>')
    lines.append(f'<rect x="{x_earth:.1f}" y="{ly}" width="{x_life - x_earth:.1f}" height="30" fill="{INDIGO}"/>')
    lines.append(f'<rect x="{x_life:.1f}" y="{ly}" width="{x_camb - x_life:.1f}" height="30" fill="{TEAL}"/>')
    lines.append(f'<rect x="{x_camb:.1f}" y="{ly}" width="{x_now - x_camb:.1f}" height="30" fill="{GOLD}"/>')
    lines.append(f'<rect x="{x_now - 2:.1f}" y="{ly - 4}" width="2.4" height="38" fill="{CRIMSON}"/>')

    lines.append(f'<text x="{(lx + x_earth)/2:.1f}" y="{ly + 19}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" font-weight="600" fill="#FFFFFF">Cosmic History Before Earth (9.26 Gyr — 67%)</text>')
    lines.append(f'<text x="{(x_life + x_camb)/2:.1f}" y="{ly + 19}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.8" font-weight="600" fill="#FFFFFF">Microbial Earth (3.46 Gyr)</text>')

    # Clean Cambrian label tucked directly ABOVE the golden Phanerozoic slice
    lines.append(f'<line x1="{x_camb:.1f}" y1="{ly}" x2="{x_camb:.1f}" y2="{ly - 9}" stroke="{GOLD}" stroke-width="1.2"/>')
    lines.append(f'<text x="{x_now - 4:.1f}" y="{ly - 11}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{GOLD}">Cambrian Explosion (539 Myr)</text>')

    # Clean non-overlapping markers below Track A
    for g, t1, t2, anch in [(13.8, "Big Bang", "13.8 Gyr ago", "start"), (4.54, "Earth forms", "4.54 Gyr ago", "middle")]:
        mx = lin_x(g)
        lines.append(f'<line x1="{mx:.1f}" y1="{ly + 30}" x2="{mx:.1f}" y2="{ly + 40}" stroke="{MUTED}" stroke-width="1"/>')
        lines.append(f'<text x="{mx:.1f}" y="{ly + 52}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.3" font-weight="700" fill="{INK}">{t1}</text>')
        lines.append(f'<text x="{mx:.1f}" y="{ly + 64}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{t2}</text>')

    # Crimson razor-thin callout badge
    lines.append(f'<rect x="{x_now - 230:.1f}" y="{ly + 40}" width="230" height="29" rx="4" fill="#FCEAEA" stroke="{CRIMSON}" stroke-width="1"/>')
    lines.append(f'<text x="{x_now - 115:.1f}" y="{ly + 52.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.0" font-weight="700" fill="{CRIMSON}">ALL HUMANITY + DINOSAURS</text>')
    lines.append(f'<text x="{x_now - 115:.1f}" y="{ly + 64}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{INK}">Squeezed into right edge (H. sapiens = 0.02 px)</text>')

    # TRACK B: LOGARITHMIC SCALE
    by = 268
    lines.append(f'<line x1="24" y1="191" x2="{W - 24}" y2="191" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 4"/>')
    lines.append(f'<text x="{lx}" y="213" font-family="{FONT_SANS}" font-size="11.2" font-weight="700" fill="{INK}">B. LOGARITHMIC SCALE — Each equal step zooms 10× closer to the present</text>')
    lines.append(f'<text x="{lx + lw}" y="213" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="{INDIGO}">Years Before Present (log₁₀ scale)</text>')

    min_exp, max_exp = 1.0, 10.2

    def log_x(years_ago: float) -> float:
        e = math.log10(years_ago)
        return lx + ((max_exp - e) / (max_exp - min_exp)) * lw

    lines.append(f'<rect x="{lx}" y="{by}" width="{lw}" height="10" rx="5" fill="{INDIGO_LIGHT}" stroke="{INDIGO}" stroke-width="1"/>')

    for exp in range(10, 0, -1):
        tx = log_x(10 ** exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{by - 5}" x2="{tx:.1f}" y2="{by + 15}" stroke="{INDIGO}" stroke-width="1" opacity="0.55"/>')
        if exp >= 4:
            lines.append(f'<text x="{tx:.1f}" y="{by + 28}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.0" fill="{MUTED}">10<tspan dy="-3.5" font-size="6.8">{exp}</tspan><tspan dy="3.5"> yr</tspan></text>')
        else:
            lines.append(f'<text x="{tx:.1f}" y="{by + 28}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.0" fill="{MUTED}">{10**exp:,} yr</text>')

    log_events = [
        (1.38e10, "above", "Big Bang", "13.8 Gyr", INDIGO_DARK),
        (4.54e9, "below", "Earth Forms", "4.54 Gyr", INDIGO),
        (5.39e8, "above", "Cambrian Life", "539 Myr", TEAL),
        (6.6e7, "below", "K–Pg Impact", "66 Myr", TEAL),
        (2.8e6, "above", "Genus Homo", "2.8 Myr", SAGE),
        (3.0e5, "below", "Homo sapiens", "300 kyr", GOLD),
        (1.2e4, "above", "Agriculture", "12 kyr", GOLD),
        (5.2e3, "below", "Writing", "5.2 kyr", CORAL),
        (3.7e2, "above", "Pendulum Clock", "1656 CE", CORAL),
        (7.1e1, "below", "Atomic Clock", "1955 CE", CRIMSON),
        (1.0e1, "above", "Now", "2026 CE", CRIMSON),
    ]

    for yrs, side, title, sub, col in log_events:
        mx = log_x(yrs)
        lines.append(f'<circle cx="{mx:.1f}" cy="{by + 5}" r="4.6" fill="#FFFFFF" stroke="{col}" stroke-width="2.3"/>')
        anch = "start" if yrs > 1e10 else ("end" if yrs < 15 else "middle")
        if side == "above":
            lines.append(f'<line x1="{mx:.1f}" y1="{by}" x2="{mx:.1f}" y2="{by - 15}" stroke="{col}" stroke-width="1.2"/>')
            lines.append(f'<text x="{mx:.1f}" y="{by - 30}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" fill="{col}">{esc(title)}</text>')
            lines.append(f'<text x="{mx:.1f}" y="{by - 18}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.4" fill="{INK}">{esc(sub)}</text>')
        else:
            lines.append(f'<line x1="{mx:.1f}" y1="{by + 10}" x2="{mx:.1f}" y2="{by + 42}" stroke="{col}" stroke-width="1.2"/>')
            lines.append(f'<text x="{mx:.1f}" y="{by + 55}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" fill="{col}">{esc(title)}</text>')
            lines.append(f'<text x="{mx:.1f}" y="{by + 67}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.4" fill="{INK}">{esc(sub)}</text>')

    lines.append(f'<text x="24" y="{H - 11}" font-family="{FONT_SANS}" font-size="9.0" font-style="italic" fill="{MUTED}">Note: Logarithmic compression expands human prehistory and recorded history so we can study them—at the cost of hiding how astonishingly young we are.</text>')
    lines.append("</svg>")
    return "\n".join(lines)


def build_radiometric_clocks_svg() -> str:
    """Diagram 3: Radiometric Decay Curve & Nature's Five Chronometers (clean non-overlapping legend)."""
    W, H = 960, 315
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Radiometric decay curves and effective dating spans of five natural chronometers">',
        f'<rect x="0" y="0" width="{W}" height="{H}" rx="8" fill="{BG}" stroke="{RULE}" stroke-width="1.2"/>',
        f'<text x="22" y="24" font-family="{FONT_SANS}" font-size="10.0" font-weight="700" letter-spacing="1.4" fill="{INDIGO}">HOW NATURE KEEPS ITS OWN DIARY  •  QUANTUM &amp; NATURAL CHRONOMETERS</text>',
        f'<text x="22" y="44" font-family="{FONT_SERIF}" font-size="17.0" font-weight="700" fill="{INK}">Exponential Radioactive Decay and the Overlapping Clocks of Deep Time</text>',
        f'<line x1="22" y1="53" x2="{W - 22}" y2="53" stroke="{RULE}" stroke-width="1"/>',
    ]

    # LEFT PANEL: Decay Curve
    lines.append(f'<rect x="22" y="63" width="430" height="238" rx="6" fill="{CARD}" stroke="{RULE}" stroke-width="1"/>')
    lines.append(f'<text x="36" y="80" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" fill="{INK}">A. Radioisotope Half-Life Curve: N(t) = N₀ · (½)^(t / t½)</text>')

    gx, gy, gw, gh = 70, 95, 360, 158
    for frac in [0.0, 0.25, 0.5, 0.75, 1.0]:
        yy = gy + gh * (1 - frac)
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE}" stroke-width="0.8" stroke-dasharray="3 3"/>')
        lines.append(f'<text x="{gx - 8}" y="{yy + 3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.8" fill="{MUTED}">{int(frac*100)}%</text>')

    for hl in range(0, 6):
        xx = gx + (hl / 5.0) * gw
        lines.append(f'<line x1="{xx:.1f}" y1="{gy}" x2="{xx:.1f}" y2="{gy + gh}" stroke="{RULE}" stroke-width="0.8"/>')
        lines.append(f'<text x="{xx:.1f}" y="{gy + gh + 15}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" fill="{MUTED}">{hl} t½</text>')

    lines.append(f'<text x="{gx + gw/2:.1f}" y="{gy + gh + 32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.2" font-weight="600" fill="{MUTED}">Elapsed Half-Lives</text>')

    pts_parent, pts_daughter = [], []
    for i in range(101):
        t = 5.0 * i / 100.0
        p = 0.5 ** t
        d = 1.0 - p
        xx = gx + (t / 5.0) * gw
        pts_parent.append(f"{xx:.1f},{gy + gh * (1 - p):.1f}")
        pts_daughter.append(f"{xx:.1f},{gy + gh * (1 - d):.1f}")

    lines.append(f'<polyline points="{" ".join(pts_parent)}" fill="none" stroke="{INDIGO}" stroke-width="2.6"/>')
    lines.append(f'<polyline points="{" ".join(pts_daughter)}" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-dasharray="6 3"/>')

    x1 = gx + (1.0 / 5.0) * gw
    y50 = gy + gh * 0.5
    lines.append(f'<circle cx="{x1:.1f}" cy="{y50:.1f}" r="4.8" fill="#FFFFFF" stroke="{CRIMSON}" stroke-width="2.1"/>')
    lines.append(f'<text x="{x1 + 9:.1f}" y="{y50 + 3.5:.1f}" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{CRIMSON}">1 half-life (50:50)</text>')

    # Crisp legend box nestled cleanly in the wide open center-right zone (between the two curves!)
    leg_x, leg_y = gx + 178, gy + 56
    lines.append(f'<rect x="{leg_x}" y="{leg_y}" width="176" height="44" rx="4" fill="#FFFFFF" fill-opacity="0.92" stroke="{RULE}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{leg_x + 10}" y1="{leg_y + 15}" x2="{leg_x + 30}" y2="{leg_y + 15}" stroke="{INDIGO}" stroke-width="2.6"/>')
    lines.append(f'<text x="{leg_x + 36}" y="{leg_y + 18.5}" font-family="{FONT_SANS}" font-size="8.8" font-weight="600" fill="{INDIGO}">Parent Isotope (²³⁸U)</text>')
    lines.append(f'<line x1="{leg_x + 10}" y1="{leg_y + 32}" x2="{leg_x + 30}" y2="{leg_y + 32}" stroke="{GOLD}" stroke-width="2.4" stroke-dasharray="6 3"/>')
    lines.append(f'<text x="{leg_x + 36}" y="{leg_y + 35.5}" font-family="{FONT_SANS}" font-size="8.8" font-weight="600" fill="{GOLD}">Daughter Product (²⁰⁶Pb)</text>')

    # RIGHT PANEL: Five Overlapping Natural Clocks
    rx, rw = 468, 470
    lines.append(f'<rect x="{rx}" y="63" width="{rw}" height="238" rx="6" fill="{CARD}" stroke="{RULE}" stroke-width="1"/>')
    lines.append(f'<text x="{rx + 14}" y="80" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" fill="{INK}">B. Five Overlapping Natural Clocks (Years, Log Scale)</text>')

    ax0, aw = rx + 136, rw - 154
    ay_top, ay_bot = 98, 255

    def clk_x(yr: float) -> float:
        e = math.log10(yr)
        return ax0 + ((e - 1.0) / 9.0) * aw

    for exp in [1, 3, 5, 7, 9, 10]:
        tx = clk_x(10 ** exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{ay_top}" x2="{tx:.1f}" y2="{ay_bot}" stroke="{RULE}" stroke-width="0.9" stroke-dasharray="3 3"/>')
        lbl = {1: "10 yr", 3: "1 kyr", 5: "100 kyr", 7: "10 Myr", 9: "1 Gyr", 10: "10 Gyr"}[exp]
        lines.append(f'<text x="{tx:.1f}" y="{ay_bot + 14}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" fill="{MUTED}">{lbl}</text>')

    clocks = [
        ("Tree Rings", "Annual growth", 10, 1.4e4, SAGE, "to ~14,000 yr"),
        ("Radiocarbon (¹⁴C)", "t½ = 5,730 yr", 100, 5.0e4, TEAL, "to ~50,000 yr"),
        ("Antarctic Ice Cores", "Trapped air", 500, 1.5e6, "#3B6E9C", "to ~1.5 Myr"),
        ("Potassium–Argon", "t½ = 1.25 Gyr", 1.0e5, 4.6e9, GOLD, "100 kyr – 4.6 Gyr"),
        ("Uranium–Lead", "t½ = 4.47 Gyr", 1.0e6, 4.56e9, INDIGO, "4.404 Gyr zircons"),
    ]

    row_step = 30.5
    for i, (name, sub, lo, hi, col, note) in enumerate(clocks):
        cy = ay_top + 13 + i * row_step
        x_lo, x_hi = clk_x(lo), clk_x(hi)
        lines.append(f'<text x="{ax0 - 9}" y="{cy + 1}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="{INK}">{esc(name)}</text>')
        lines.append(f'<text x="{ax0 - 9}" y="{cy + 11.5}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{esc(sub)}</text>')
        lines.append(f'<rect x="{x_lo:.1f}" y="{cy - 4}" width="{max(6, x_hi - x_lo):.1f}" height="14" rx="3.5" fill="{col}" opacity="0.88"/>')
        if x_hi + 82 < rx + rw:
            lines.append(f'<text x="{x_hi + 6:.1f}" y="{cy + 6.5}" font-family="{FONT_SANS}" font-size="8.3" font-weight="600" fill="{col}">{esc(note)}</text>')
        else:
            lines.append(f'<text x="{x_lo + 6:.1f}" y="{cy + 6.5}" font-family="{FONT_SANS}" font-size="8.2" font-weight="600" fill="#FFFFFF">{esc(note)}</text>')

    lines.append(f'<text x="{rx + 14}" y="{ay_bot + 33}" font-family="{FONT_SANS}" font-size="8.6" font-style="italic" fill="{MUTED}">Independent methods cross-check one another where their ranges overlap.</text>')
    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    files = {
        "ch06_cosmic_calendar.svg": build_cosmic_calendar_svg(),
        "ch06_linear_vs_log_zoom.svg": build_linear_vs_log_svg(),
        "ch06_radiometric_clocks.svg": build_radiometric_clocks_svg(),
    }
    for name, content in files.items():
        path = OUT_DIR / name
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
