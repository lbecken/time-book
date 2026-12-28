#!/usr/bin/env python3
"""Generate museum-grade Tufte/DK vector SVG diagrams for Part II (Chapters 4, 5 & 7).

Produces 3 new SVGs in assets/diagrams/ without modifying any ch06_*.svg files:
  - ch04_65_orders_tower.svg    (900 x 710) — Full-page 152-order Logarithmic Tower of Duration
  - ch05_cosmic_epochs.svg      (900 x 260) — Cosmic Expansion & Thermal History (10^-44 s to 13.787 Gyr)
  - ch07_five_ages_universe.svg (900 x 265) — Adams & Laughlin's Five Ages of the Universe (eta = log10(t/yr))

Strict Chromium/Skia PDF Rules:
  - ZERO paint-order="stroke" or stroke="..." on <text> elements (prevents /Type3 font fallback).
  - Use <tspan dy="-3.5" font-size="..."> for all exponents & subscripts (never missing Unicode glyphs).
  - Transparent backgrounds floating directly on archival cotton paper (#FBF9F4); sharp 0px geometry.
"""

from __future__ import annotations

import math

from diagrams_lib import (
    BRASS,
    FONT_DISPLAY,
    FONT_MONO,
    FONT_SANS,
    INK,
    INK_SOFT,
    LINEN,
    MUTED,
    P2_DEEP,
    P2_INDIGO,
    P4_TEAL,
    P5_CARMINE,
    P6_VIOLET,
    P7_FOREST,
    PAPER,
    RULE,
    RULE_FAINT,
    SLATE_BLUE,
    esc,
    figure_header,
    svg_open,
    write_svg,
)


def fmt_pow10(exp: int, suffix: str = "", fs_sub: float = 6.8) -> str:
    """Render 10^exp with pure vector <tspan> superscripts (zero missing Unicode minus glyphs)."""
    sign = "−" if exp < 0 else ""
    digits = str(abs(exp))
    out = f'10<tspan dy="-3.4" font-size="{fs_sub:.1f}">{sign}{digits}</tspan><tspan dy="3.4">'
    if suffix:
        out += esc(suffix)
    out += "</tspan>"
    return out


def build_ch04_65_orders_tower_svg() -> str:
    """Ch. 4 Visual Atlas (900 x 710): Paired Observatory Tower spanning 152 orders of magnitude."""
    W, H = 900, 710
    lines = [
        svg_open(
            W,
            H,
            "The Logarithmic Tower of Duration spanning 152 orders of magnitude from 10^-44 s Planck time to 10^100 yr Black Hole evaporation",
        ),
    ]

    # Top subtle hairline framing the two observatory columns
    lines.append(f'<line x1="0" y1="0.8" x2="{W}" y2="0.8" stroke="{INK}" stroke-width="1.2"/>')

    # Column A Header (Left: 10^-44 s -> 1 s, 44 orders)
    lx_spine = 104
    lines.append(
        f'<text x="0" y="19" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" '
        f'letter-spacing="1.4" fill="{P2_INDIGO}">A. QUANTUM &amp; SUB-SECOND DESCENT</text>'
    )
    lines.append(
        f'<text x="424" y="19" text-anchor="end" font-family="{FONT_MONO}" font-size="8.6" '
        f'fill="{MUTED}">44 orders ({fmt_pow10(-44, " s", 6.4)} → 1 s)</text>'
    )
    lines.append(f'<line x1="0" y1="27" x2="424" y2="27" stroke="{RULE}" stroke-width="0.7"/>')

    # Column B Header (Right: 1 s -> 13.787 Gyr -> 10^100 yr, 108 orders)
    rx0 = 468
    rx_spine = rx0 + 104
    lines.append(
        f'<text x="{rx0}" y="19" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" '
        f'letter-spacing="1.4" fill="{BRASS}">B. HUMAN, GEOLOGICAL &amp; COSMIC ASCENT</text>'
    )
    lines.append(
        f'<text x="{W}" y="19" text-anchor="end" font-family="{FONT_MONO}" font-size="8.6" '
        f'fill="{MUTED}">108 orders (1 s → {fmt_pow10(100, " yr", 6.4)})</text>'
    )
    lines.append(f'<line x1="{rx0}" y1="27" x2="{W}" y2="27" stroke="{RULE}" stroke-width="0.7"/>')

    # Center faint vertical divider
    lines.append(f'<line x1="446" y1="10" x2="446" y2="696" stroke="{RULE_FAINT}" stroke-width="0.9"/>')

    # =========================================================================
    # LEFT TOWER: log10(t/s) from -44 (top y=48) to 0 (bottom y=676)
    # =========================================================================
    ly_top, ly_bot = 48.0, 676.0

    def left_y(exp_s: float) -> float:
        return ly_top + ((exp_s - (-44.0)) / 44.0) * (ly_bot - ly_top)

    # Regime vertical color ribbons along left of spine
    left_regimes = [
        (-44.0, -32.0, P6_VIOLET, "QUANTUM GRAVITY"),
        (-32.0, -21.0, P2_DEEP, "PARTICLE & NUCLEAR"),
        (-21.0, -12.0, P2_INDIGO, "ATTO / FEMTO"),
        (-12.0, -2.0, P4_TEAL, "ELECTRONICS"),
        (-2.0, 0.0, BRASS, "NEURAL"),
    ]
    for e0, e1, col, rlbl in left_regimes:
        y0, y1 = left_y(e0), left_y(e1)
        lines.append(f'<rect x="{lx_spine - 7}" y="{y0:.1f}" width="4.5" height="{max(2.0, y1 - y0):.1f}" fill="{col}" opacity="0.88"/>')
        if (y1 - y0) >= 62:
            ym = (y0 + y1) / 2.0
            lines.append(
                f'<text x="12" y="{ym:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.2" font-weight="700" letter-spacing="1.2" fill="{col}" '
                f'transform="rotate(-90 12 {ym:.1f})">{esc(rlbl)}</text>'
            )

    # Left main vertical meridian spine + decade ticks every 4 orders
    lines.append(f'<line x1="{lx_spine}" y1="{ly_top:.1f}" x2="{lx_spine}" y2="{ly_bot:.1f}" stroke="{INK}" stroke-width="1.3"/>')
    for exp in range(-44, 1, 2):
        ty = left_y(exp)
        is_maj = (exp % 4 == 0)
        tlen = 6 if is_maj else 3
        lines.append(f'<line x1="{lx_spine - tlen}" y1="{ty:.1f}" x2="{lx_spine + tlen}" y2="{ty:.1f}" stroke="{INK if is_maj else RULE}" stroke-width="{0.9 if is_maj else 0.6}"/>')
        if is_maj:
            lbl = "1 s" if exp == 0 else fmt_pow10(exp, " s", 6.2)
            lines.append(
                f'<text x="{lx_spine - 12}" y="{ty + 3.0:.1f}" text-anchor="end" '
                f'font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{lbl}</text>'
            )

    # Left landmarks: (exp_s, label_y_override_or_None, color, badge_time, title, detail, highlight_band)
    left_landmarks = [
        (-43.27, 48, P6_VIOLET, "5.39×10−44 s", "Planck Time", "Quantum-gravity floor where smooth spacetime dissolves", True),
        (-34.0, 188, P2_DEEP, "10−36 – 10−32 s", "Cosmic Inflation", "Primordial space stretches by at least 10²⁶×", False),
        (-23.0, 340, P2_INDIGO, "~10−23 s", "Nuclear Crossing", "Light traverses a proton; strong-force hadron lifetimes", False),
        (-18.61, 394, P5_CARMINE, "247 zs (2.47×10−19 s)", "Shortest Time Measured", "X-ray photon crosses an H₂ bond (Grundmann et al., 2020)", True),
        (-18.0, 442, P2_INDIGO, "10−18 s (1 as)", "Attosecond Electron Clock", "Electrons orbit & tunnel in atoms (2023 Nobel Prize)", False),
        (-15.0, 484, SLATE_BLUE, "10−15 s (1 fs)", "Femtosecond Chemistry", "Chemical bonds snap & form in mid-flight (Zewail, 1999)", False),
        (-9.0, 568, P4_TEAL, "10−9 s (1 ns)", "Nanosecond Horizon", "Light travels 29.98 cm (~1 foot); ~3 CPU clock cycles", False),
        (-1.10, 628, P7_FOREST, "~80 ms (8×10−2 s)", "Neural Binding Window", "Brain fuses separate sights & sounds into one present", False),
        (0.0, 676, BRASS, "100 s (1.0 s)", "Human Heartbeat", "Resting pulse & seconds pendulum — gateway to Column B", True),
    ]

    for exp_s, ly_lbl, col, t_code, title, detail, hi in left_landmarks:
        my = left_y(exp_s)
        lx_txt = lx_spine + 32
        if hi:
            lines.append(f'<rect x="{lx_txt - 6}" y="{ly_lbl - 14}" width="{424 - (lx_txt - 6)}" height="32" fill="{LINEN}"/>')
            lines.append(f'<line x1="{lx_txt - 6}" y1="{ly_lbl - 14}" x2="{lx_txt - 6}" y2="{ly_lbl + 18}" stroke="{col}" stroke-width="2.2"/>')
        # Leader line from true log position my to label baseline ly_lbl
        if abs(ly_lbl - my) < 2.0:
            lines.append(f'<line x1="{lx_spine + 5}" y1="{my:.1f}" x2="{lx_txt - 8}" y2="{ly_lbl:.1f}" stroke="{col}" stroke-width="1.0"/>')
        else:
            lines.append(f'<polyline points="{lx_spine + 5},{my:.1f} {lx_spine + 16},{my:.1f} {lx_spine + 22},{ly_lbl:.1f} {lx_txt - 8},{ly_lbl:.1f}" fill="none" stroke="{col}" stroke-width="1.0"/>')
        lines.append(f'<circle cx="{lx_spine}" cy="{my:.1f}" r="3.6" fill="{PAPER}" stroke="{col}" stroke-width="2.0"/>')

        # Format title + mono code cleanly (convert raw 10−XX inside t_code into tspan!)
        t_svg = _format_inline_exponents(t_code, 6.4)
        d_svg = _format_inline_exponents(detail, 6.4)
        lines.append(
            f'<text x="{lx_txt}" y="{ly_lbl - 2}" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="{INK}">'
            f'{esc(title)}  <tspan font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{col}">{t_svg}</tspan></text>'
        )
        lines.append(
            f'<text x="{lx_txt}" y="{ly_lbl + 11.5}" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">{d_svg}</text>'
        )

    # Geometric midpoint marker between Planck (-43.27) and Universe (+17.64): midpoint = -12.82 (~1.5e-13 s)
    y_mid = left_y(-12.82)
    y_mid_lbl = 526.0
    lines.append(f'<polygon points="{lx_spine},{y_mid - 4:.1f} {lx_spine + 4},{y_mid:.1f} {lx_spine},{y_mid + 4:.1f} {lx_spine - 4},{y_mid:.1f}" fill="{BRASS}"/>')
    lines.append(f'<polyline points="{lx_spine + 5},{y_mid:.1f} {lx_spine + 14},{y_mid:.1f} {lx_spine + 20},{y_mid_lbl - 3:.1f} {lx_spine + 28},{y_mid_lbl - 3:.1f}" fill="none" stroke="{BRASS}" stroke-width="0.9" stroke-dasharray="2.5 2"/>')
    lines.append(f'<text x="{lx_spine + 32}" y="{y_mid_lbl:.1f}" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{BRASS}">Log midpoint of cosmic past (~10<tspan dy="-2.5" font-size="5.8">−13</tspan><tspan dy="2.5"> s)</tspan></text>')

    # =========================================================================
    # RIGHT TOWER PART 1: log10(t/s) from 0 (top y=48) to +18 (y=498) — 18 orders
    # =========================================================================
    ry_top, ry_present = 48.0, 498.0

    def right_past_y(exp_s: float) -> float:
        return ry_top + (exp_s / 18.0) * (ry_present - ry_top)

    right_regimes = [
        (0.0, 9.5, BRASS, "HUMAN LIFE"),
        (9.5, 13.0, P7_FOREST, "HISTORY"),
        (13.0, 17.64, P4_TEAL, "DEEP TIME"),
    ]
    for e0, e1, col, rlbl in right_regimes:
        y0, y1 = right_past_y(e0), right_past_y(e1)
        lines.append(f'<rect x="{rx_spine - 7}" y="{y0:.1f}" width="4.5" height="{max(2.0, y1 - y0):.1f}" fill="{col}" opacity="0.88"/>')
        if (y1 - y0) >= 62:
            ym = (y0 + y1) / 2.0
            lines.append(
                f'<text x="{rx0 + 12}" y="{ym:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.2" font-weight="700" letter-spacing="1.2" fill="{col}" '
                f'transform="rotate(-90 {rx0 + 12} {ym:.1f})">{esc(rlbl)}</text>'
            )

    lines.append(f'<line x1="{rx_spine}" y1="{ry_top:.1f}" x2="{rx_spine}" y2="{ry_present:.1f}" stroke="{INK}" stroke-width="1.3"/>')
    for exp in range(0, 19, 1):
        ty = right_past_y(exp)
        is_maj = (exp % 3 == 0)
        tlen = 6 if is_maj else 3
        lines.append(f'<line x1="{rx_spine - tlen}" y1="{ty:.1f}" x2="{rx_spine + tlen}" y2="{ty:.1f}" stroke="{INK if is_maj else RULE}" stroke-width="{0.9 if is_maj else 0.6}"/>')
        if is_maj:
            lbl = "1 s" if exp == 0 else fmt_pow10(exp, " s", 6.2)
            lines.append(
                f'<text x="{rx_spine - 12}" y="{ty + 3.0:.1f}" text-anchor="end" '
                f'font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{lbl}</text>'
            )

    right_past_landmarks = [
        (0.0, 48, BRASS, "1 s", "1 Second (from Col. A)", "Resting heartbeat — gateway from micro to macro", False),
        (4.936, 152, SLATE_BLUE, "8.64×104 s", "1 Solar Day", "One full axial rotation of Earth", False),
        (7.499, 212, SLATE_BLUE, "3.16×107 s", "1 Julian Year", "One complete orbit around the Sun", False),
        (9.402, 266, BRASS, "~80 yr (2.5×109 s)", "Human Lifespan", "Roughly 4,000 weeks — our lived corridor of time", True),
        (11.215, 316, P7_FOREST, "5,200 yr (1.6×1011 s)", "Recorded History", "From Mesopotamian cuneiform to modern science", False),
        (12.976, 360, P7_FOREST, "300 kyr (9.5×1012 s)", "Homo sapiens", "Anatomically modern humans (Jebel Irhoud fossils)", False),
        (15.32, 408, P4_TEAL, "66 Myr (2.1×1015 s)", "K–Pg Extinction", "Chicxulub impact ends non-avian dinosaurs", False),
        (17.156, 452, P2_INDIGO, "4.54 Gyr (1.43×1017 s)", "Age of Earth", "Solar nebula collapse; 4.404 Gyr Jack Hills zircons", False),
        (17.639, 498, P5_CARMINE, "13.787 Gyr (4.35×1017 s)", "Age of the Universe", "PRESENT COSMIC EPOCH — 62 orders above Planck time", True),
    ]

    for exp_s, ry_lbl, col, t_code, title, detail, hi in right_past_landmarks:
        my = right_past_y(exp_s)
        rx_txt = rx_spine + 32
        if hi:
            lines.append(f'<rect x="{rx_txt - 6}" y="{ry_lbl - 14}" width="{W - (rx_txt - 6)}" height="32" fill="{LINEN}"/>')
            lines.append(f'<line x1="{rx_txt - 6}" y1="{ry_lbl - 14}" x2="{rx_txt - 6}" y2="{ry_lbl + 18}" stroke="{col}" stroke-width="2.2"/>')
        if abs(ry_lbl - my) < 2.0:
            lines.append(f'<line x1="{rx_spine + 5}" y1="{my:.1f}" x2="{rx_txt - 8}" y2="{ry_lbl:.1f}" stroke="{col}" stroke-width="1.0"/>')
        else:
            lines.append(f'<polyline points="{rx_spine + 5},{my:.1f} {rx_spine + 16},{my:.1f} {rx_spine + 22},{ry_lbl:.1f} {rx_txt - 8},{ry_lbl:.1f}" fill="none" stroke="{col}" stroke-width="1.0"/>')
        lines.append(f'<circle cx="{rx_spine}" cy="{my:.1f}" r="3.6" fill="{PAPER}" stroke="{col}" stroke-width="2.0"/>')

        t_svg = _format_inline_exponents(t_code, 6.4)
        d_svg = _format_inline_exponents(detail, 6.4)
        lines.append(
            f'<text x="{rx_txt}" y="{ry_lbl - 2}" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="{INK}">'
            f'{esc(title)}  <tspan font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{col}">{t_svg}</tspan></text>'
        )
        lines.append(
            f'<text x="{rx_txt}" y="{ry_lbl + 11.5}" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">{d_svg}</text>'
        )

    # =========================================================================
    # SCALE BREAK AT PRESENT -> DEEP FUTURE COMPRESSED BAND (90 FURTHER ORDERS!)
    # =========================================================================
    y_brk = 532.0
    lines.append(f'<line x1="{rx0}" y1="{y_brk:.1f}" x2="{W}" y2="{y_brk:.1f}" stroke="{BRASS}" stroke-width="0.9" stroke-dasharray="4 3"/>')
    lines.append(f'<rect x="{rx_spine - 54}" y="{y_brk - 7:.1f}" width="186" height="14" fill="{PAPER}"/>')
    lines.append(
        f'<text x="{rx_spine + 39}" y="{y_brk + 3:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
        f'font-size="7.4" font-weight="700" letter-spacing="1.2" fill="{BRASS}">DEEP FUTURE • +90 ORDERS</text>'
    )

    # Deep Future vertical spine: log10(t/yr) from 14 (y=558) to 105 (y=678)
    ry_f0, ry_f1 = 558.0, 678.0

    def right_fut_y(exp_yr: float) -> float:
        return ry_f0 + ((exp_yr - 14.0) / (105.0 - 14.0)) * (ry_f1 - ry_f0)

    lines.append(f'<rect x="{rx_spine - 7}" y="{ry_f0:.1f}" width="4.5" height="{ry_f1 - ry_f0:.1f}" fill="{P2_DEEP}" opacity="0.9"/>')
    lines.append(
        f'<text x="{rx0 + 12}" y="{(ry_f0 + ry_f1)/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
        f'font-size="7.2" font-weight="700" letter-spacing="1.2" fill="{P2_DEEP}" '
        f'transform="rotate(-90 {rx0 + 12} {(ry_f0 + ry_f1)/2:.1f})">DEEP FUTURE</text>'
    )
    lines.append(f'<line x1="{rx_spine}" y1="{ry_f0:.1f}" x2="{rx_spine}" y2="{ry_f1:.1f}" stroke="{INK}" stroke-width="1.3"/>')

    # Axis ticks for Deep Future in years (10^14 yr, 10^40 yr, 10^100 yr)
    for exp_yr in [14, 40, 70, 100]:
        ty = right_fut_y(exp_yr)
        lines.append(f'<line x1="{rx_spine - 6}" y1="{ty:.1f}" x2="{rx_spine + 6}" y2="{ty:.1f}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(
            f'<text x="{rx_spine - 12}" y="{ty + 3.0:.1f}" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{fmt_pow10(exp_yr, " yr", 6.2)}</text>'
        )

    fut_landmarks = [
        (14.0, 560, BRASS, "1014 yr (~3×1021 s)", "Stelliferous Era Ends", "Last long-lived red dwarf stars burn out"),
        (40.0, 600, P4_TEAL, "1040 yr (~1048 s)", "Degenerate Era Ends", "Dead stellar remnants dissolve (if protons decay)"),
        (100.0, 642, P6_VIOLET, "10100 yr (~10108 s)", "Black Hole Evaporation", "Supermassive black holes vanish via Hawking glow"),
        (105.0, 680, INK, "> 10101 yr", "Dark Era (Heat Death)", "Diffuse sea of photons & leptons near max entropy"),
    ]
    for exp_yr, ry_lbl, col, t_code, title, detail in fut_landmarks:
        my = right_fut_y(exp_yr)
        rx_txt = rx_spine + 32
        if abs(ry_lbl - my) < 2.0:
            lines.append(f'<line x1="{rx_spine + 5}" y1="{my:.1f}" x2="{rx_txt - 8}" y2="{ry_lbl:.1f}" stroke="{col}" stroke-width="1.0"/>')
        else:
            lines.append(f'<polyline points="{rx_spine + 5},{my:.1f} {rx_spine + 16},{my:.1f} {rx_spine + 22},{ry_lbl:.1f} {rx_txt - 8},{ry_lbl:.1f}" fill="none" stroke="{col}" stroke-width="1.0"/>')
        lines.append(f'<circle cx="{rx_spine}" cy="{my:.1f}" r="3.6" fill="{PAPER}" stroke="{col}" stroke-width="2.0"/>')
        t_svg = _format_inline_exponents(t_code, 6.4)
        lines.append(
            f'<text x="{rx_txt}" y="{ry_lbl - 2}" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="{INK}">'
            f'{esc(title)}  <tspan font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{col}">{t_svg}</tspan></text>'
        )
        lines.append(
            f'<text x="{rx_txt}" y="{ry_lbl + 11.5}" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">{esc(detail)}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines)


def _format_inline_exponents(text: str, fs_sub: float = 6.4) -> str:
    """Convert shorthand powers like 10−44, 10100, H₂, 10²⁶ inside labels to safe vector <tspan>s."""
    # Replace specific patterns cleanly without ever emitting missing Unicode superscript minus
    replacements = [
        ("10−44", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−44</tspan><tspan dy="3.2"></tspan>'),
        ("10−36", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−36</tspan><tspan dy="3.2"></tspan>'),
        ("10−32", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−32</tspan><tspan dy="3.2"></tspan>'),
        ("10−23", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−23</tspan><tspan dy="3.2"></tspan>'),
        ("10−19", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−19</tspan><tspan dy="3.2"></tspan>'),
        ("10−18", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−18</tspan><tspan dy="3.2"></tspan>'),
        ("10−15", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−15</tspan><tspan dy="3.2"></tspan>'),
        ("10−9", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−9</tspan><tspan dy="3.2"></tspan>'),
        ("10−2", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">−2</tspan><tspan dy="3.2"></tspan>'),
        ("100 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">0</tspan><tspan dy="3.2"> s</tspan>'),
        ("104 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">4</tspan><tspan dy="3.2"> s</tspan>'),
        ("107 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">7</tspan><tspan dy="3.2"> s</tspan>'),
        ("109 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">9</tspan><tspan dy="3.2"> s</tspan>'),
        ("1011 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">11</tspan><tspan dy="3.2"> s</tspan>'),
        ("1012 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">12</tspan><tspan dy="3.2"> s</tspan>'),
        ("1015 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">15</tspan><tspan dy="3.2"> s</tspan>'),
        ("1017 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">17</tspan><tspan dy="3.2"> s</tspan>'),
        ("1021 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">21</tspan><tspan dy="3.2"> s</tspan>'),
        ("1048 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">48</tspan><tspan dy="3.2"> s</tspan>'),
        ("10108 s", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">108</tspan><tspan dy="3.2"> s</tspan>'),
        ("1014 yr", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">14</tspan><tspan dy="3.2"> yr</tspan>'),
        ("1040 yr", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">40</tspan><tspan dy="3.2"> yr</tspan>'),
        ("10100 yr", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">100</tspan><tspan dy="3.2"> yr</tspan>'),
        ("10101 yr", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">101</tspan><tspan dy="3.2"> yr</tspan>'),
        ("10²⁶", f'10<tspan dy="-3.2" font-size="{fs_sub:.1f}">26</tspan><tspan dy="3.2"></tspan>'),
        ("H₂", f'H<tspan dy="2.4" font-size="{fs_sub:.1f}">2</tspan><tspan dy="-2.4"></tspan>'),
    ]
    out = esc(text)
    for k, v in replacements:
        out = out.replace(esc(k), v)
    return out


def build_ch05_cosmic_epochs_svg() -> str:
    """Ch. 5 (900 x 260): Logarithmic Cosmic Thermal History & Epochs from Planck Wall to 13.787 Gyr."""
    W, H = 900, 260
    lines = [
        svg_open(
            W,
            H,
            "Cosmic expansion and thermal cooling history from the Planck wall at 10^-44 seconds to 13.787 billion years",
        ),
    ]
    figure_header(
        lines,
        W,
        "FIGURE 5.1  •  THERMAL & EXPANSION CHRONICLE OF THE UNIVERSE (LOG TIME)",
        "As space expands across 62 orders of magnitude, temperature plunges from 10³² K to 2.725 K",
        accent=P2_INDIGO,
    )

    gx, gw = 48.0, W - 70.0
    # Log time axis: -44 to +18 (62 decades)
    def tx(exp_s: float) -> float:
        return gx + ((exp_s - (-44.0)) / (18.0 - (-44.0))) * gw

    # Upper thermal cooling curve: log10(T/K) from 0 (y=123) to 32 (y=60)
    cy_top, cy_bot = 60.0, 123.0

    def ty(log_temp: float) -> float:
        return cy_bot - (log_temp / 32.0) * (cy_bot - cy_top)

    # Subtle horizontal temp gridlines
    for lt, lbl in [(30, "10^30 K"), (20, "10^20 K"), (10, "10^10 K"), (0, "1 K")]:
        yy = ty(lt)
        lines.append(f'<line x1="{gx:.1f}" y1="{yy:.1f}" x2="{gx + gw:.1f}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')
        lbl_svg = "1 K" if lt == 0 else fmt_pow10(lt, " K", 6.0)
        lines.append(f'<text x="{gx - 7:.1f}" y="{yy + 3.0:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">{lbl_svg}</text>')

    # Thermal trajectory points: (log10(t/s), log10(T/K))
    temp_pts = [
        (-43.27, 32.15),  # Planck ~1.4e32 K
        (-36.0, 27.5),    # Inflation onset
        (-32.0, 27.0),    # Reheating
        (-11.0, 15.5),    # Electroweak
        (-5.0, 12.2),     # Quark-Hadron transition
        (0.0, 10.0),      # 1 s neutrino decoupling
        (2.26, 9.0),      # 3 min Nucleosynthesis ~10^9 K
        (13.08, 3.48),    # 380 kyr CMB ~3,000 K
        (15.80, 1.5),     # 200 Myr Cosmic Dawn ~30 K
        (17.64, 0.435),   # Today 2.725 K
    ]
    poly = " ".join(f"{tx(e):.1f},{ty(lt):.1f}" for e, lt in temp_pts)
    lines.append(f'<polyline points="{poly}" fill="none" stroke="{P2_INDIGO}" stroke-width="2.2"/>')

    # Inline temperature callouts along the cooling curve
    curve_dots = [
        (-43.27, 32.15, "1.4×10^32 K", 7, -2, "start", P6_VIOLET),
        (-5.0, 12.2, "10^12 K", 0, -9, "middle", P2_INDIGO),
        (2.26, 9.0, "10^9 K", 8, -8, "start", SLATE_BLUE),
        (13.08, 3.48, "3,000 K", 0, -9, "middle", P4_TEAL),
        (17.64, 0.435, "2.725 K", -4, -10, "end", P5_CARMINE),
    ]
    for e, lt, raw, dx, dy, anch, col in curve_dots:
        px, py = tx(e), ty(lt)
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="{PAPER}" stroke="{col}" stroke-width="1.8"/>')
        lbl_svg = (
            raw.replace("10^32", fmt_pow10(32, "", 6.0))
            .replace("10^12", fmt_pow10(12, "", 6.0))
            .replace("10^9", fmt_pow10(9, "", 6.0))
        )
        lines.append(
            f'<text x="{px + dx:.1f}" y="{py + dy:.1f}" text-anchor="{anch}" '
            f'font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{col}">{lbl_svg}</text>'
        )

    # Middle Colored Epoch Ribbon (y = 136..158)
    ry, rh = 136.0, 22.0
    bands = [
        (-44.0, -32.0, P6_VIOLET, "INFLATION"),
        (-32.0, 2.3, P2_DEEP, "PARTICLE & BBN ERA"),
        (2.3, 13.08, SLATE_BLUE, "OPAQUE PLASMA"),
        (13.08, 15.80, P4_TEAL, ""),
        (15.80, 17.64, BRASS, ""),
    ]
    for e0, e1, col, blbl in bands:
        x0, x1 = tx(e0), tx(e1)
        lines.append(f'<rect x="{x0:.1f}" y="{ry:.1f}" width="{max(2.0, x1 - x0):.1f}" height="{rh:.1f}" fill="{col}"/>')
        if blbl and (x1 - x0) > 74:
            lines.append(
                f'<text x="{(x0 + x1)/2:.1f}" y="{ry + 14.2:.1f}" text-anchor="middle" '
                f'font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.0" fill="{PAPER}">{esc(blbl)}</text>'
            )

    # Label narrow right ribbons (Dark Ages & Galaxies) cleanly above or on right margin
    x_dark = (tx(13.08) + tx(15.80)) / 2
    lines.append(f'<text x="{x_dark:.1f}" y="{ry - 4:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" fill="{P4_TEAL}">DARK AGES</text>')

    # Main Log Time Axis (y = 168)
    ay = 168.0
    lines.append(f'<line x1="{gx:.1f}" y1="{ay:.1f}" x2="{gx + gw:.1f}" y2="{ay:.1f}" stroke="{INK}" stroke-width="1.1"/>')
    axis_ticks = [
        (-44, fmt_pow10(-44, " s", 6.2), "start"),
        (-32, fmt_pow10(-32, " s", 6.2), "middle"),
        (-18, fmt_pow10(-18, " s", 6.2), "middle"),
        (-5, fmt_pow10(-5, " s", 6.2), "middle"),
        (2.26, "3 min", "middle"),
        (13.08, "380 kyr", "middle"),
        (17.64, "13.8 Gyr", "end"),
    ]
    for e, lbl_svg, anch in axis_ticks:
        px = tx(e)
        lines.append(f'<line x1="{px:.1f}" y1="{ay - 4:.1f}" x2="{px:.1f}" y2="{ay + 4:.1f}" stroke="{INK}" stroke-width="1.0"/>')
        lines.append(f'<text x="{px:.1f}" y="{ay + 16:.1f}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{lbl_svg}</text>')

    # Lower 5 decisive transition callouts (y = 200..252), cleanly staggered horizontally with zero overlap
    callouts = [
        (-43.27, 48.0, "start", "Planck Wall", "Gravity & quantum unite", P6_VIOLET),
        (-34.0, 210.0, "middle", "Inflation (10^26×)", "Seeds galaxy ripples", P2_DEEP),
        (-5.0, 465.0, "middle", "Quark → Hadron", "Protons & neutrons lock", P2_INDIGO),
        (2.26, 610.0, "middle", "Nucleosynthesis", "75% H, 25% He forged", SLATE_BLUE),
        (13.08, 745.0, "middle", "CMB Released", "Universe turns clear", P4_TEAL),
        (17.64, 878.0, "end", "Stars, Sun & Now", "JWST Dawn → 13.787 Gyr", P5_CARMINE),
    ]
    for e, lx_pos, anch, t1, t2, col in callouts:
        px = tx(e)
        lines.append(f'<circle cx="{px:.1f}" cy="{ay:.1f}" r="3.2" fill="{PAPER}" stroke="{col}" stroke-width="1.8"/>')
        lines.append(f'<polyline points="{px:.1f},{ay + 19:.1f} {px:.1f},{ay + 27:.1f} {lx_pos:.1f},{ay + 35:.1f}" fill="none" stroke="{col}" stroke-width="0.9"/>')
        t1_svg = esc(t1).replace("10^26", fmt_pow10(26, "", 6.0))
        lines.append(f'<text x="{lx_pos:.1f}" y="{ay + 49:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{col}">{t1_svg}</text>')
        lines.append(f'<text x="{lx_pos:.1f}" y="{ay + 61:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">{esc(t2)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch07_five_ages_universe_svg() -> str:
    """Ch. 7 (900 x 265): Adams & Laughlin's Five Ages of the Universe on cosmological decade axis eta."""
    W, H = 900, 265
    lines = [
        svg_open(
            W,
            H,
            "The Five Ages of the Universe by Adams and Laughlin across cosmological decades from eta equals minus 50 to 110",
        ),
    ]
    figure_header(
        lines,
        W,
        "FIGURE 7.1  •  THE FIVE AGES OF THE UNIVERSE (COSMOLOGICAL DECADE η = LOG₁₀[t / YR])",
        "After Fred Adams & Gregory Laughlin (1997): our luminous Stelliferous Era occupies barely 8 of 160 logarithmic decades",
        accent=P2_INDIGO,
    )

    gx, gw = 38.0, W - 62.0
    eta_min, eta_max = -52.0, 114.0

    def ex(eta: float) -> float:
        return gx + ((eta - eta_min) / (eta_max - eta_min)) * gw

    # Five proportional architectural era blocks (y = 104..136)
    ry, rh = 104.0, 32.0
    x_now = ex(10.14)
    eras = [
        (-52.0, 5.6, P2_DEEP, "I. PRIMORDIAL", "Plasma & CMB", "−50 < η < 5"),
        (5.6, 14.0, BRASS, "II. STELLIFEROUS", "Shining Stars", "6 < η < 14"),
        (14.0, 40.0, P4_TEAL, "III. DEGENERATE", "White Dwarfs & Remnants", "15 < η < 39"),
        (40.0, 100.5, P6_VIOLET, "IV. BLACK HOLE ERA", "Hawking Evaporation", "40 < η < 100"),
        (100.5, 114.0, INK, "V. DARK", "Photons", "η > 101"),
    ]

    for e0, e1, col, name, sub, span_lbl in eras:
        x0, x1 = ex(e0), ex(e1)
        bw = x1 - x0
        lines.append(f'<rect x="{x0:.1f}" y="{ry:.1f}" width="{bw:.1f}" height="{rh:.1f}" fill="{col}"/>')
        # Subtle white hairline separator between eras
        if e0 > eta_min:
            lines.append(f'<line x1="{x0:.1f}" y1="{ry:.1f}" x2="{x0:.1f}" y2="{ry + rh:.1f}" stroke="{PAPER}" stroke-width="1.4"/>')
        xc = (x0 + x1) / 2.0
        if bw >= 95:
            lines.append(
                f'<text x="{xc:.1f}" y="{ry + 14.5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="8.6" font-weight="700" letter-spacing="0.9" fill="{PAPER}">{esc(name)}</text>'
            )
            lines.append(
                f'<text x="{xc:.1f}" y="{ry + 26.5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.6" fill="#E8E4DA">{esc(sub)}</text>'
            )
        elif bw >= 48:
            # Dark Era at right edge
            lines.append(
                f'<text x="{xc:.1f}" y="{ry + 14.5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="8.0" font-weight="700" letter-spacing="0.5" fill="{PAPER}">{esc(name)}</text>'
            )
            lines.append(
                f'<text x="{xc:.1f}" y="{ry + 26.5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.2" fill="#D5D2CA">{esc(sub)}</text>'
            )
            lines.append(
                f'<text x="{xc:.1f}" y="{ry - 7:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.8" font-weight="600" fill="{col}">{esc(span_lbl)}</text>'
            )
        else:
            # Narrow Stelliferous Era (eta 5.6..14): place label cleanly LEFT of the red needle!
            lines.append(
                f'<text x="{x_now - 9:.1f}" y="{ry - 32:.1f}" text-anchor="end" font-family="{FONT_SANS}" '
                f'font-size="8.2" font-weight="700" letter-spacing="0.7" fill="{BRASS}">{esc(name)}</text>'
            )
            lines.append(
                f'<text x="{x_now - 9:.1f}" y="{ry - 21:.1f}" text-anchor="end" font-family="{FONT_SANS}" '
                f'font-size="7.4" fill="{INK_SOFT}">{esc(sub)} ({esc(span_lbl)})</text>'
            )
            lines.append(f'<line x1="{x0:.1f}" y1="{ry - 12:.1f}" x2="{x1:.1f}" y2="{ry - 12:.1f}" stroke="{BRASS}" stroke-width="1.2"/>')
            lines.append(f'<line x1="{x0:.1f}" y1="{ry - 12:.1f}" x2="{x0:.1f}" y2="{ry - 7:.1f}" stroke="{BRASS}" stroke-width="1.0"/>')
            lines.append(f'<line x1="{x1:.1f}" y1="{ry - 12:.1f}" x2="{x1:.1f}" y2="{ry - 7:.1f}" stroke="{BRASS}" stroke-width="1.0"/>')

        # Range captions above wide eras
        if bw >= 95:
            lines.append(
                f'<text x="{xc:.1f}" y="{ry - 7:.1f}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.8" font-weight="600" fill="{col}">{esc(span_lbl)}</text>'
            )

    # Prominent "WE ARE HERE" needle at eta = 10.14 (13.787 Gyr) — label cleanly RIGHT of needle!
    lines.append(f'<line x1="{x_now:.1f}" y1="60" x2="{x_now:.1f}" y2="{ry + rh + 14:.1f}" stroke="{P5_CARMINE}" stroke-width="1.6"/>')
    lines.append(f'<polygon points="{x_now:.1f},{ry - 5:.1f} {x_now + 4.5:.1f},{ry:.1f} {x_now:.1f},{ry + 5:.1f} {x_now - 4.5:.1f},{ry:.1f}" fill="{P5_CARMINE}"/>')
    lines.append(
        f'<text x="{x_now + 8:.1f}" y="68" text-anchor="start" font-family="{FONT_SANS}" '
        f'font-size="8.4" font-weight="700" fill="{P5_CARMINE}">WE ARE HERE (η = 10.14 • 13.787 Gyr)</text>'
    )

    # Main Cosmological Decade Axis (y = 152)
    ay = 152.0
    lines.append(f'<line x1="{gx:.1f}" y1="{ay:.1f}" x2="{gx + gw:.1f}" y2="{ay:.1f}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(f'<text x="10" y="{ay + 16:.1f}" text-anchor="start" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{MUTED}">η =</text>')
    for eta in [-50, -30, -10, 0, 10, 20, 40, 60, 80, 100]:
        px = ex(eta)
        lines.append(f'<line x1="{px:.1f}" y1="{ay - 4.5:.1f}" x2="{px:.1f}" y2="{ay + 4.5:.1f}" stroke="{INK}" stroke-width="1.0"/>')
        lbl = f"−{abs(eta)}" if eta < 0 else str(eta)
        lines.append(f'<text x="{px:.1f}" y="{ay + 16:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{INK}">{lbl}</text>')

    # Lower physical milestone anchors pinned to true eta coordinates (y = 186..256)
    milestones = [
        (-50.8, 38.0, "start", "Planck Time", "10−44 s (η ≈ −51)", P2_DEEP),
        (5.58, 220.0, "middle", "CMB Released", "380 kyr (η = 5.6)", SLATE_BLUE),
        (10.14, 348.0, "middle", "Today / Earth", "13.8 Gyr (η = 10.1)", P5_CARMINE),
        (14.0, 468.0, "middle", "Last Red Dwarfs", "1014 yr — stars die", BRASS),
        (40.0, 588.0, "middle", "Proton Decay?", "1040 yr — matter fades", P4_TEAL),
        (67.3, 718.0, "middle", "1 M_Sun Black Hole", "1067 yr evaporates", P6_VIOLET),
        (100.0, 876.0, "end", "10^11 M_Sun Giant", "10100 yr Hawking end", INK),
    ]
    for eta, lx_pos, anch, t1, t2, col in milestones:
        px = ex(eta)
        lines.append(f'<circle cx="{px:.1f}" cy="{ay:.1f}" r="3.2" fill="{PAPER}" stroke="{col}" stroke-width="1.8"/>')
        lines.append(f'<polyline points="{px:.1f},{ay + 20:.1f} {px:.1f},{ay + 28:.1f} {lx_pos:.1f},{ay + 36:.1f}" fill="none" stroke="{col}" stroke-width="0.9"/>')
        t1_svg = (
            esc(t1)
            .replace("M_Sun", 'M<tspan dy="2.4" font-size="6.0">Sun</tspan><tspan dy="-2.4"></tspan>')
            .replace("10^11", fmt_pow10(11, "", 6.0))
        )
        t2_svg = _format_inline_exponents(t2, 6.0).replace("1067", fmt_pow10(67, "", 6.0))
        lines.append(f'<text x="{lx_pos:.1f}" y="{ay + 50:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{col}">{t1_svg}</text>')
        lines.append(f'<text x="{lx_pos:.1f}" y="{ay + 62:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="7.7" fill="{INK_SOFT}">{t2_svg}</text>')

    # Quiet bottom note on stable protons -> Iron Stars
    lines.append(
        f'<text x="{gx:.1f}" y="256" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{MUTED}">'
        f'Note: If protons never decay, quantum tunneling transforms stellar husks into cold iron stars around η ≈ 1,500 '
        f'({fmt_pow10(1500, " yr", 5.8)}), far off the right edge of this scale.</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    write_svg("ch04_65_orders_tower.svg", build_ch04_65_orders_tower_svg())
    write_svg("ch05_cosmic_epochs.svg", build_ch05_cosmic_epochs_svg())
    write_svg("ch07_five_ages_universe.svg", build_ch07_five_ages_universe_svg())


if __name__ == "__main__":
    main()
