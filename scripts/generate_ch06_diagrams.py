#!/usr/bin/env python3
"""Generate museum-grade, borderless Tufte/DK vector SVG diagrams for Sample Chapter 6.

Design philosophy:
- Zero rounded boxes, zero widget chrome, zero drop shadows.
- Transparent backgrounds floating directly on warm archival cotton paper (#FBF9F4)
  or deep observatory obsidian (#0A0C0B).
- Classical fine-press typography (EB Garamond + IBM Plex Sans + IBM Plex Mono).
"""

from pathlib import Path
import math

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "diagrams"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Gallery Palette (Observatory Atlas — Part II: Deep Ultramarine & Burnished Brass)
INK = "#141821"
INK_SOFT = "#3B404C"
MUTED = "#6E6A60"
RULE = "#CFC9BC"
RULE_FAINT = "#E3DDD0"
INDIGO = "#1E356B"
INDIGO_DEEP = "#111E40"
TEAL = "#1C5D5E"
SAGE = "#355E4B"
BRASS = "#9E6F21"
BRASS_LIGHT = "#D4AF6A"
CARMINE = "#8E242B"

FONT_DISPLAY = "'DisplaySerif', 'EB Garamond', Georgia, serif"
FONT_SANS = "'BookSans', 'IBM Plex Sans', sans-serif"
FONT_MONO = "'BookMono', 'IBM Plex Mono', monospace"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_radiometric_tufte_svg() -> str:
    """Page 9: Borderless Tufte decay curve (left) + 5 overlapping natural chronometers (right)."""
    W, H = 940, 295
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Radiometric decay curve and five overlapping natural clocks">',
        # Top subtle hairline header
        f'<line x1="0" y1="0.8" x2="{W}" y2="0.8" stroke="{INK}" stroke-width="1.2"/>',
        f'<text x="0" y="20" font-family="{FONT_SANS}" font-size="9.5" font-weight="600" letter-spacing="1.6" fill="{BRASS}">FIGURE 6.1  •  NATURE’S OVERLAPPING ATOMIC &amp; ORGANIC CHRONOMETERS</text>',
    ]

    # --- LEFT: Decay Curve (x: 42..415, y: 54..242) ---
    lines.append(f'<text x="0" y="42" font-family="{FONT_DISPLAY}" font-size="15.5" font-style="italic" fill="{INK}">A. Exponential radioisotope decay, N(t) = N₀ · (½)<tspan dy="-5" font-size="9.5">t/t½</tspan><tspan dy="5"></tspan></text>')
    gx, gy, gw, gh = 44, 62, 370, 178

    # Minimal L-axes (Tufte style: no enclosing box)
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')

    for frac in [0.25, 0.5, 0.75, 1.0]:
        yy = gy + gh * (1 - frac)
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')
        lines.append(f'<text x="{gx - 8}" y="{yy + 3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{MUTED}">{int(frac*100)}%</text>')
    lines.append(f'<text x="{gx - 8}" y="{gy + gh + 3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{MUTED}">0%</text>')

    for hl in range(0, 6):
        xx = gx + (hl / 5.0) * gw
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 5}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{xx:.1f}" y="{gy + gh + 18}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{MUTED}">{hl} t½</text>')
    lines.append(f'<text x="{gx + gw/2:.1f}" y="{gy + gh + 36}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.2" fill="{MUTED}">Elapsed half-lives</text>')

    pts_p, pts_d = [], []
    for i in range(101):
        t = 5.0 * i / 100.0
        p = 0.5 ** t
        d = 1.0 - p
        xx = gx + (t / 5.0) * gw
        pts_p.append(f"{xx:.1f},{gy + gh * (1 - p):.1f}")
        pts_d.append(f"{xx:.1f},{gy + gh * (1 - d):.1f}")

    lines.append(f'<polyline points="{" ".join(pts_p)}" fill="none" stroke="{INDIGO}" stroke-width="2.4"/>')
    lines.append(f'<polyline points="{" ".join(pts_d)}" fill="none" stroke="{BRASS}" stroke-width="2.1" stroke-dasharray="5 3"/>')

    # Direct inline curve annotations (no legend box!)
    x1 = gx + (1.0 / 5.0) * gw
    y50 = gy + gh * 0.5
    lines.append(f'<line x1="{x1:.1f}" y1="{y50:.1f}" x2="{x1:.1f}" y2="{gy + gh}" stroke="{CARMINE}" stroke-width="0.8" stroke-dasharray="2 2"/>')
    lines.append(f'<circle cx="{x1:.1f}" cy="{y50:.1f}" r="4.2" fill="#FBF9F4" stroke="{CARMINE}" stroke-width="2"/>')
    lines.append(f'<text x="{x1 + 9:.1f}" y="{y50 + 3.5:.1f}" font-family="{FONT_SANS}" font-size="9" font-weight="600" fill="{CARMINE}">1 half-life (50 : 50)</text>')

    # Label daughter curve cleanly near t=3.6
    lines.append(f'<text x="{gx + gw - 4:.1f}" y="{gy + 26}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.3" font-weight="600" fill="{BRASS}">Daughter product (²⁰⁶Pb)</text>')
    # Label parent curve cleanly near t=3.6
    lines.append(f'<text x="{gx + gw - 4:.1f}" y="{gy + gh - 26}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.3" font-weight="600" fill="{INDIGO}">Parent isotope (²³⁸U)</text>')

    # Subtle vertical hairline divider between A and B
    lines.append(f'<line x1="452" y1="36" x2="452" y2="{H - 12}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- RIGHT: Five Overlapping Natural Clocks (x: 478..940) ---
    rx = 478
    lines.append(f'<text x="{rx}" y="42" font-family="{FONT_DISPLAY}" font-size="15.5" font-style="italic" fill="{INK}">B. Five independent clocks cross-checking deep time (log scale)</text>')

    ax0, aw = rx + 132, W - (rx + 132) - 24
    ay_top, ay_bot = 68, 240

    def clk_x(yr: float) -> float:
        return ax0 + ((math.log10(yr) - 1.0) / 9.0) * aw

    lines.append(f'<line x1="{ax0}" y1="{ay_bot}" x2="{ax0 + aw}" y2="{ay_bot}" stroke="{INK}" stroke-width="1"/>')
    for exp in [1, 3, 5, 7, 9, 10]:
        tx = clk_x(10 ** exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{ay_top}" x2="{tx:.1f}" y2="{ay_bot + 4}" stroke="{RULE_FAINT}" stroke-width="0.9"/>')
        lbl = {1: "10 yr", 3: "1 kyr", 5: "100 kyr", 7: "10 Myr", 9: "1 Gyr", 10: "10 Gyr"}[exp]
        anch = "end" if exp == 10 else "middle"
        tx_lbl = tx + 16 if exp == 10 else tx
        lines.append(f'<text x="{tx_lbl:.1f}" y="{ay_bot + 18}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{lbl}</text>')

    clocks = [
        ("Tree rings", "Annual growth", 10, 1.4e4, SAGE, "to ~14,000 yr"),
        ("Radiocarbon ¹⁴C", "t½ = 5,730 yr", 100, 5.0e4, TEAL, "to ~50,000 yr"),
        ("Antarctic ice cores", "Trapped air", 500, 1.5e6, "#3C6487", "to ~1.5 Myr"),
        ("Potassium–argon", "t½ = 1.25 Gyr", 1.0e5, 4.6e9, BRASS, "100 kyr – 4.6 Gyr"),
        ("Uranium–lead", "t½ = 4.47 Gyr", 1.0e6, 4.56e9, INDIGO, "4.404 Gyr zircons"),
    ]
    row_step = 34
    for i, (name, sub, lo, hi, col, note) in enumerate(clocks):
        cy = ay_top + 14 + i * row_step
        x_lo, x_hi = clk_x(lo), clk_x(hi)
        lines.append(f'<text x="{ax0 - 10}" y="{cy + 2}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.8" font-weight="600" fill="{INK}">{esc(name)}</text>')
        lines.append(f'<text x="{ax0 - 10}" y="{cy + 13}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{esc(sub)}</text>')
        lines.append(f'<rect x="{x_lo:.1f}" y="{cy - 4}" width="{max(6, x_hi - x_lo):.1f}" height="12" fill="{col}"/>')
        if x_hi + 88 < W:
            lines.append(f'<text x="{x_hi + 8:.1f}" y="{cy + 5.5}" font-family="{FONT_SANS}" font-size="8.6" font-weight="600" fill="{col}">{esc(note)}</text>')
        else:
            lines.append(f'<text x="{x_lo + 7:.1f}" y="{cy + 5.5}" font-family="{FONT_SANS}" font-size="8.4" font-weight="600" fill="#FBF9F4">{esc(note)}</text>')

    lines.append(f'<text x="{rx}" y="{ay_bot + 36}" font-family="{FONT_SANS}" font-size="8.9" font-style="italic" fill="{MUTED}">Overlapping spans let geochronologists cross-calibrate every epoch independently.</text>')
    lines.append("</svg>")
    return "\n".join(lines)


def build_cosmic_calendar_atlas_svg() -> str:
    """Page 10: Borderless fine-press 12-Month Cosmic Calendar (3 cols x 4 rows, generous museum whitespace)."""
    W, H = 900, 620
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="The Cosmic Calendar: 13.8 billion years compressed into twelve months">',
    ]

    months = [
        ("JANUARY", "13.8 – 12.6 Gyr", INDIGO_DEEP, [
            ("Jan 1, 00:00", "Big Bang & cosmic inflation"),
            ("Jan 1, 00:14", "Cosmic Microwave Background"),
            ("Jan 10", "First stars & galaxies (JWST)"),
        ]),
        ("FEBRUARY", "12.6 – 11.5 Gyr", INDIGO_DEEP, [
            ("Feb", "Early galaxy assembly & primordial"),
            ("", "quasar supermassive black holes"),
        ]),
        ("MARCH", "11.5 – 10.3 Gyr", INDIGO_DEEP, [
            ("Mar 15", "Proto-Milky Way halo forms by"),
            ("", "accreting ancient dwarf galaxies"),
        ]),
        ("APRIL", "10.3 – 9.2 Gyr", INDIGO, [
            ("Apr", "Peak star-formation rate across"),
            ("", "the cosmos (“Cosmic Noon”)"),
        ]),
        ("MAY", "9.2 – 8.0 Gyr", INDIGO, [
            ("May 1", "Milky Way spiral disk settles;"),
            ("", "generations of stars enrich gas"),
        ]),
        ("JUNE", "8.0 – 6.9 Gyr", INDIGO, [
            ("Jun", "Supernovae & neutron-star mergers"),
            ("", "seed clouds with C, O, Si, Fe, Au"),
        ]),
        ("JULY", "6.9 – 5.7 Gyr", "#2F4E75", [
            ("Jul", "Dark energy begins gradually"),
            ("", "overtaking cosmic gravity"),
        ]),
        ("AUGUST", "5.7 – 4.6 Gyr", "#2F4E75", [
            ("Aug", "Pre-solar molecular nebula"),
            ("", "collapses in the Orion Spur"),
        ]),
        ("SEPTEMBER", "4.6 – 3.4 Gyr", TEAL, [
            ("Sep 2", "Sun & Earth form (4.54 Gyr)"),
            ("Sep 6", "Oldest Jack Hills zircons (4.40 Gyr)"),
            ("Sep 14", "Earliest microbial life (~4.0 Gyr)"),
        ]),
        ("OCTOBER", "3.4 – 2.3 Gyr", TEAL, [
            ("Oct 12", "Photosynthetic cyanobacteria"),
            ("Oct 29", "Great Oxidation Event (~2.4 Gyr)"),
        ]),
        ("NOVEMBER", "2.3 – 1.1 Gyr", SAGE, [
            ("Nov 9", "Complex eukaryotic cells appear"),
            ("Nov 28", "Multicellular life emerges"),
        ]),
        ("DECEMBER", "1.1 Gyr – Present", BRASS, [
            ("Dec 17", "Cambrian Explosion (539 Myr)"),
            ("Dec 25–30", "Dinosaurs (impact Dec 30, 06:24)"),
            ("Dec 31, 23:48", "Homo sapiens arrives (300 kyr)"),
        ]),
    ]

    cols = 3
    col_gap, row_gap = 28, 22
    cw = (W - (cols - 1) * col_gap) / cols
    ch = 136

    for idx, (mname, span, accent, events) in enumerate(months):
        r, c = divmod(idx, cols)
        x = c * (cw + col_gap)
        y = r * (ch + row_gap)
        is_dec = mname == "DECEMBER"

        if is_dec:
            # Subtle archival linen highlight for December (sharp 0px corners, no heavy border)
            lines.append(f'<rect x="{x - 8:.1f}" y="{y - 6:.1f}" width="{cw + 16:.1f}" height="{ch + 10:.1f}" fill="#F2ECE0"/>')

        # Crisp top architectural rule
        lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + cw:.1f}" y2="{y:.1f}" stroke="{accent}" stroke-width="2.4"/>')
        lines.append(f'<text x="{x:.1f}" y="{y + 22:.1f}" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{accent}">{mname}</text>')
        lines.append(f'<text x="{x + cw:.1f}" y="{y + 21.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.0" fill="{MUTED}">{esc(span)}</text>')
        lines.append(f'<line x1="{x:.1f}" y1="{y + 30:.1f}" x2="{x + cw:.1f}" y2="{y + 30:.1f}" stroke="{RULE}" stroke-width="0.6"/>')

        ey = y + 50
        for date_lbl, desc in events:
            if date_lbl:
                lines.append(f'<circle cx="{x + 3.5:.1f}" cy="{ey - 3.5:.1f}" r="2.3" fill="{accent}"/>')
                combined = len(date_lbl) + 2 + len(desc)
                if combined <= 42:
                    lines.append(
                        f'<text x="{x + 12:.1f}" y="{ey:.1f}" font-family="{FONT_SANS}" font-size="10.2" fill="{INK_SOFT}">'
                        f'<tspan font-weight="600" fill="{INK}">{esc(date_lbl)}:</tspan> {esc(desc)}</text>'
                    )
                    ey += 22
                else:
                    lines.append(f'<text x="{x + 12:.1f}" y="{ey:.1f}" font-family="{FONT_SANS}" font-size="10.2" font-weight="600" fill="{INK}">{esc(date_lbl)}:</text>')
                    lines.append(f'<text x="{x + 12:.1f}" y="{ey + 13.5:.1f}" font-family="{FONT_SANS}" font-size="10.0" fill="{INK_SOFT}">{esc(desc)}</text>')
                    ey += 30
            else:
                lines.append(f'<text x="{x + 12:.1f}" y="{ey - 5:.1f}" font-family="{FONT_SANS}" font-size="10.0" fill="{INK_SOFT}">{esc(desc)}</text>')
                ey += 18

    lines.append("</svg>")
    return "\n".join(lines)


def build_final_minute_svg() -> str:
    """Page 11 Bottom: Ultra-clean minimalist horizontal ruler of the Final 60 Seconds of Dec 31."""
    W, H = 900, 178
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="The final 60 seconds of December 31 on the Cosmic Calendar">',
    ]
    bx, bw, by = 32, W - 64, 92

    # Clean thin architectural baseline + glowing brass/carmine final 12 seconds segment
    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="2.5"/>')
    x_48 = bx + (48.0 / 60.0) * bw
    lines.append(f'<line x1="{x_48:.1f}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{BRASS}" stroke-width="3.5"/>')
    x_59 = bx + (59.0 / 60.0) * bw
    lines.append(f'<line x1="{x_59:.1f}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{CARMINE}" stroke-width="5.5"/>')

    # Fine 1-second minor vernier ticks + 10-second major ticks
    for s in range(0, 61):
        tx = bx + (s / 60.0) * bw
        if s % 10 == 0:
            lines.append(f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INK}" stroke-width="1.1"/>')
            lbl = "24:00:00" if s == 60 else f"23:59:{s:02d}"
            anch = "start" if s == 0 else ("end" if s == 60 else "middle")
            lines.append(f'<text x="{tx:.1f}" y="{by + 22}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="9.0" fill="{MUTED}">{lbl}</text>')
        elif s % 5 == 0:
            lines.append(f'<line x1="{tx:.1f}" y1="{by - 3.5}" x2="{tx:.1f}" y2="{by + 3.5}" stroke="{MUTED}" stroke-width="0.7"/>')

    milestones = [
        (3.0, "above", 0, "start", "23:59:03", "Ice Age cave art", "~25,000 yr ago", INDIGO),
        (32.6, "above", -42, "middle", "23:59:32", "Agriculture & first villages", "~12,000 yr ago", TEAL),
        (48.1, "below", -235, "end", "23:59:48", "Invention of writing & Bronze Age", "~5,200 yr ago", BRASS),
        (54.3, "above", 76, "end", "23:59:54", "Classical Greece, Buddha & Rome", "~2,500 yr ago", "#A64B2A"),
        (59.5, "below", 7, "end", "23:59:59", "FINAL SECOND: Modern science, Relativity & you", "1589 – 2026 CE", CARMINE),
    ]

    for sec, pos, xoff, anch, ts, l1, l2, col in milestones:
        mx = bx + (sec / 60.0) * bw
        lx = mx + xoff
        lines.append(f'<circle cx="{mx:.1f}" cy="{by}" r="4.8" fill="#FBF9F4" stroke="{col}" stroke-width="2.2"/>')
        if pos == "above":
            lines.append(f'<polyline points="{mx:.1f},{by - 5} {mx:.1f},{by - 18} {lx:.1f},{by - 22}" fill="none" stroke="{col}" stroke-width="1.05"/>')
            lines.append(f'<text x="{lx:.1f}" y="{by - 43}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" fill="{col}">{ts}</text>')
            lines.append(f'<text x="{lx:.1f}" y="{by - 30}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.8" font-weight="600" fill="{INK}">{esc(l1)} <tspan font-weight="400" fill="{MUTED}">({esc(l2)})</tspan></text>')
        else:
            lines.append(f'<polyline points="{mx:.1f},{by + 5} {mx:.1f},{by + 36} {lx:.1f},{by + 42}" fill="none" stroke="{col}" stroke-width="1.05"/>')
            lines.append(f'<text x="{lx:.1f}" y="{by + 57}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" fill="{col}">{ts}</text>')
            lines.append(f'<text x="{lx:.1f}" y="{by + 71}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.8" font-weight="600" fill="{INK}">{esc(l1)} <tspan font-weight="400" fill="{MUTED}">({esc(l2)})</tspan></text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_linear_vs_log_tufte_svg() -> str:
    """Page 12 Top: Borderless gallery-grade Linear Truth vs. Logarithmic Lens comparison."""
    W, H = 900, 264
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Linear versus Logarithmic comparison of 13.8 billion years">',
    ]
    lx, lw = 12, W - 24

    # --- TRACK A: LINEAR ---
    ly = 34
    lines.append(f'<text x="{lx}" y="15" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" letter-spacing="1.0" fill="{INK}">A. TRUE LINEAR SCALE</text>')
    lines.append(f'<text x="{lx + lw}" y="15" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" fill="{CARMINE}">Homo sapiens = 0.0022% of width (0.02 px — invisible without zoom)</text>')

    def lin_x(gyr_ago: float) -> float:
        return lx + ((13.8 - gyr_ago) / 13.8) * lw

    x_earth, x_life, x_camb, x_now = lin_x(4.54), lin_x(4.0), lin_x(0.539), lin_x(0.0)
    lines.append(f'<rect x="{lx}" y="{ly}" width="{x_earth - lx:.1f}" height="23" fill="{INDIGO_DEEP}"/>')
    lines.append(f'<rect x="{x_earth:.1f}" y="{ly}" width="{x_life - x_earth:.1f}" height="23" fill="{INDIGO}"/>')
    lines.append(f'<rect x="{x_life:.1f}" y="{ly}" width="{x_camb - x_life:.1f}" height="23" fill="{TEAL}"/>')
    lines.append(f'<rect x="{x_camb:.1f}" y="{ly}" width="{x_now - x_camb:.1f}" height="23" fill="{BRASS}"/>')
    lines.append(f'<rect x="{x_now - 2.2:.1f}" y="{ly - 4}" width="2.4" height="31" fill="{CARMINE}"/>')

    lines.append(f'<text x="{(lx + x_earth)/2:.1f}" y="{ly + 15}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.8" font-weight="600" fill="#FBF9F4">Before Earth (9.26 Gyr — 67%)</text>')
    lines.append(f'<text x="{(x_life + x_camb)/2:.1f}" y="{ly + 15}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.5" font-weight="600" fill="#FBF9F4">Microbial Earth (3.46 Gyr)</text>')

    # Clean Cambrian above golden tail
    lines.append(f'<line x1="{x_camb:.1f}" y1="{ly}" x2="{x_camb:.1f}" y2="{ly - 7}" stroke="{BRASS}" stroke-width="1.1"/>')
    lines.append(f'<text x="{x_now - 6:.1f}" y="{ly - 9}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.8" font-weight="600" fill="{BRASS}">Cambrian (539 Myr)</text>')

    # Clean non-overlapping markers under linear bar
    lines.append(f'<line x1="{lin_x(13.8):.1f}" y1="{ly + 23}" x2="{lin_x(13.8):.1f}" y2="{ly + 32}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<text x="{lin_x(13.8):.1f}" y="{ly + 43}" text-anchor="start" font-family="{FONT_SANS}" font-size="9.2" font-weight="600" fill="{INK}">Big Bang <tspan font-family="{FONT_MONO}" font-weight="400" fill="{MUTED}">13.8 Gyr</tspan></text>')

    lines.append(f'<line x1="{x_earth:.1f}" y1="{ly + 23}" x2="{x_earth:.1f}" y2="{ly + 32}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<text x="{x_earth - 4:.1f}" y="{ly + 43}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.2" font-weight="600" fill="{INK}">Earth forms <tspan font-family="{FONT_MONO}" font-weight="400" fill="{MUTED}">4.54 Gyr</tspan></text>')

    lines.append(f'<text x="{x_now:.1f}" y="{ly + 43}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.1" font-weight="700" fill="{CARMINE}">Dinosaurs + all human history → right edge</text>')

    # Subtle separator hairline
    lines.append(f'<line x1="{lx}" y1="95" x2="{lx + lw}" y2="95" stroke="{RULE_FAINT}" stroke-width="1"/>')

    # --- TRACK B: LOGARITHMIC ---
    by = 178
    lines.append(f'<text x="{lx}" y="116" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" letter-spacing="1.0" fill="{INK}">B. LOGARITHMIC LENS</text>')
    lines.append(f'<text x="{lx + lw}" y="116" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" fill="{INDIGO}">Each equal step zooms 10× closer to today (years before present)</text>')

    min_exp, max_exp = 1.0, 10.2

    def log_x(yrs: float) -> float:
        return lx + ((max_exp - math.log10(yrs)) / (max_exp - min_exp)) * lw

    lines.append(f'<line x1="{lx}" y1="{by}" x2="{lx + lw}" y2="{by}" stroke="{INDIGO}" stroke-width="1.8"/>')

    log_events = [
        (1.38e10, "above", 0, "Big Bang", "13.8 Gyr", INDIGO_DEEP),
        (4.54e9, "below", 0, "Earth Forms", "4.54 Gyr", INDIGO),
        (5.39e8, "above", 0, "Cambrian Life", "539 Myr", TEAL),
        (6.6e7, "below", 0, "K–Pg Impact", "66 Myr", TEAL),
        (2.8e6, "above", 0, "Genus Homo", "2.8 Myr", SAGE),
        (3.0e5, "below", 0, "Homo sapiens", "300 kyr", BRASS),
        (1.2e4, "above", 0, "Agriculture", "12 kyr", BRASS),
        (5.2e3, "below", 0, "Writing", "5.2 kyr", "#A64B2A"),
        (3.7e2, "above", 0, "Pendulum", "1656 CE", "#A64B2A"),
        (7.1e1, "below", 14, "Atomic Clock", "1955 CE", CARMINE),
        (1.0e1, "above", 0, "Now", "2026 CE", CARMINE),
    ]

    # Draw stems first so axis tick labels stay cleanly legible on top
    for yrs, side, xoff, title, sub, col in log_events:
        mx = log_x(yrs)
        tx_lbl = mx + xoff
        anch = "start" if yrs > 1e10 else ("end" if yrs < 15 else "middle")
        if side == "above":
            lines.append(f'<line x1="{mx:.1f}" y1="{by - 5}" x2="{mx:.1f}" y2="{by - 19}" stroke="{col}" stroke-width="1.1"/>')
            lines.append(f'<text x="{tx_lbl:.1f}" y="{by - 34}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" fill="{col}">{esc(title)}</text>')
            lines.append(f'<text x="{tx_lbl:.1f}" y="{by - 22}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.4" fill="{INK_SOFT}">{esc(sub)}</text>')
        else:
            if xoff != 0:
                lines.append(f'<polyline points="{mx:.1f},{by + 5} {mx:.1f},{by + 25} {tx_lbl:.1f},{by + 34}" fill="none" stroke="{col}" stroke-width="1.1"/>')
            else:
                lines.append(f'<line x1="{mx:.1f}" y1="{by + 5}" x2="{mx:.1f}" y2="{by + 34}" stroke="{col}" stroke-width="1.1"/>')
            lines.append(f'<text x="{tx_lbl:.1f}" y="{by + 48}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" fill="{col}">{esc(title)}</text>')
            lines.append(f'<text x="{tx_lbl:.1f}" y="{by + 60}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.4" fill="{INK_SOFT}">{esc(sub)}</text>')

    for exp in range(10, 0, -1):
        tx = log_x(10 ** exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INDIGO}" stroke-width="1"/>')
        t_anch = "end" if exp == 1 else "middle"
        tx_pos = tx - 2 if exp == 2 else tx
        # Crisp paper-colored vector rect behind tick labels (never stroke <text> in Chromium PDF!)
        if t_anch == "end":
            lines.append(f'<rect x="{tx_pos - 30:.1f}" y="{by + 10}" width="32" height="14" fill="#FBF9F4"/>')
        else:
            lines.append(f'<rect x="{tx_pos - 22:.1f}" y="{by + 10}" width="44" height="14" fill="#FBF9F4"/>')
        if exp >= 4:
            lines.append(f'<text x="{tx_pos:.1f}" y="{by + 20}" text-anchor="{t_anch}" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">10<tspan dy="-3.5" font-size="6.6">{exp}</tspan><tspan dy="3.5"> yr</tspan></text>')
        else:
            lines.append(f'<text x="{tx_pos:.1f}" y="{by + 20}" text-anchor="{t_anch}" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{10**exp:,} yr</text>')

    # Draw milestone nodes cleanly on top of the axis
    for yrs, side, xoff, title, sub, col in log_events:
        mx = log_x(yrs)
        lines.append(f'<circle cx="{mx:.1f}" cy="{by}" r="4.2" fill="#FBF9F4" stroke="{col}" stroke-width="2.1"/>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_zircon_anatomy_overlay_svg() -> str:
    """Page 8: DK Museum floating specimen leader-line callouts over the glowing Jack Hills zircon on obsidian."""
    W, H = 900, 620
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Annotated anatomy of a 4.404 billion year old Jack Hills Hadean zircon crystal">',
    ]

    callouts = [
        (
            395, 290, 260, 125, 195, "end",
            "4.404 GYR CORE",
            "Oldest intact mineral fragment",
            "ever recovered on Earth",
        ),
        (
            520, 232, 650, 100, 710, "start",
            "OSCILLATORY ZONING",
            "Concentric growth bands crystallizing",
            "inside Earth’s first continental magma",
        ),
        (
            625, 295, 695, 265, 725, "start",
            "URANIUM–LEAD SEAL",
            "Lattice welcomes U⁴⁺ ions while",
            "rejecting initial Pb²⁺ at formation",
        ),
        (
            485, 392, 635, 505, 695, "start",
            "LIQUID OCEAN SIGNATURE",
            "Elevated oxygen-18 (δ¹⁸O) proves cool",
            "surface water 140 Myr after Earth formed",
        ),
        (
            325, 365, 230, 500, 195, "end",
            "DUAL-CLOCK CONCORDIA",
            "²³⁸U/²⁰⁶Pb and ²³⁵U/²⁰⁷Pb verified",
            "along micro-fractures to rule out leakage",
        ),
    ]

    for tx, ty, ex, ey, lx, anch, title, d1, d2 in callouts:
        lines.append(f'<circle cx="{tx}" cy="{ty}" r="7" fill="none" stroke="{BRASS_LIGHT}" stroke-width="1" opacity="0.7"/>')
        lines.append(f'<circle cx="{tx}" cy="{ty}" r="2.6" fill="#FBF9F4"/>')
        lines.append(f'<polyline points="{tx},{ty} {ex},{ey} {lx},{ey}" fill="none" stroke="{BRASS_LIGHT}" stroke-width="1.15"/>')
        tx_lbl = lx - 8 if anch == "end" else lx + 8
        lines.append(f'<text x="{tx_lbl}" y="{ey - 4}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" letter-spacing="1.2" fill="{BRASS_LIGHT}">{esc(title)}</text>')
        lines.append(f'<text x="{tx_lbl}" y="{ey + 12}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.8" fill="#E8E4DA">{esc(d1)}</text>')
        lines.append(f'<text x="{tx_lbl}" y="{ey + 26}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.8" fill="#B7B4AC">{esc(d2)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_ladder_locator_svg() -> str:
    """Page 5 Footer: Horizontal 65-order Ladder of Time locator showing Part II's sweep."""
    W, H = 820, 68
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="65 orders of magnitude time locator bar">',
    ]
    bx, bw, by = 6, W - 12, 26
    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="1.4"/>')

    def sx(exp_sec: float) -> float:
        return bx + ((exp_sec - (-44.0)) / (108.0 - (-44.0))) * bw

    x_lo, x_hi = sx(9.0), sx(17.7)
    lines.append(f'<rect x="{x_lo:.1f}" y="{by - 4}" width="{max(16, x_hi - x_lo):.1f}" height="8" fill="{BRASS}"/>')

    # Offset Human life leftward & Age of universe rightward for clean zero-overlap legibility
    ticks = [
        (-44, "10⁻⁴⁴ s", "Planck time", "start", 0),
        (-18, "10⁻¹⁸ s", "Attosecond", "middle", 0),
        (0, "1 s", "Heartbeat", "middle", -14),
        (9.4, "80 yr", "Human life", "end", -3),
        (17.64, "13.8 Gyr", "Age of universe", "start", 3),
        (107.5, "10¹⁰⁰ yr", "Black Hole Era", "end", 0),
    ]
    for exp, top_lbl, bot_lbl, anch, dx in ticks:
        tx = sx(exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INK}" stroke-width="1"/>')
        lines.append(f'<text x="{tx + dx:.1f}" y="{by - 11}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.6" fill="{INK}">{top_lbl}</text>')
        lines.append(f'<text x="{tx + dx:.1f}" y="{by + 20}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.4" fill="{MUTED}">{bot_lbl}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    files = {
        "ch06_radiometric_tufte.svg": build_radiometric_tufte_svg(),
        "ch06_cosmic_calendar_atlas.svg": build_cosmic_calendar_atlas_svg(),
        "ch06_final_minute.svg": build_final_minute_svg(),
        "ch06_linear_vs_log_tufte.svg": build_linear_vs_log_tufte_svg(),
        "ch06_zircon_anatomy.svg": build_zircon_anatomy_overlay_svg(),
        "ch06_ladder_locator.svg": build_ladder_locator_svg(),
    }
    for name, content in files.items():
        path = OUT_DIR / name
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
