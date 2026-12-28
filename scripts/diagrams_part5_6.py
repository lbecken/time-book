#!/usr/bin/env python3
"""Generate museum-grade vector SVG diagrams for Part V (The Hidden Arrow) & Part VI (Bending the River).

Generates 9 SVGs into assets/diagrams/:
  Part V:
    1. p5_ladder_locator.svg
    2. ch15_boltzmann_entropy.svg
    3. ch16_seven_arrows_atlas.svg
    4. ch17_quantum_arrows_pw.svg
  Part VI:
    5. p6_ladder_locator.svg
    6. ch18_twin_paradox_1g.svg
    7. ch19_wormhole_callouts.svg
    8. ch19_wormhole_desync.svg
    9. ch20_paradox_matrix.svg

Strict Chromium/Skia PDF Rules:
  - ZERO stroke="..." or paint-order="stroke" on <text> elements (0 /Type3 fonts).
  - Transparent backgrounds floating on #FBF9F4 cotton or #0A0C0B obsidian.
  - Sharp 0px architectural geometry (no rounded UI cards, no drop shadows).
  - Superscripts & subscripts rendered with <tspan dy="..."> for static TTF fidelity.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diagrams_lib import (
    BRASS,
    BRASS_LIGHT,
    FONT_DISPLAY,
    FONT_MONO,
    FONT_SANS,
    INK,
    INK_SOFT,
    LINEN,
    MUTED,
    P2_INDIGO,
    P3_CORAL,
    P4_TEAL,
    P5_CARMINE,
    P6_VIOLET,
    P7_FOREST,
    PAPER,
    RULE,
    RULE_FAINT,
    SLATE_BLUE,
    build_dark_callout_overlay,
    build_ladder_locator_svg,
    esc,
    figure_header,
    svg_open,
    write_svg,
)


def sup(text: str, sz: float = 6.8, dy: float = -3.6) -> str:
    return f'<tspan dy="{dy}" font-size="{sz}">{esc(text)}</tspan><tspan dy="{-dy}"></tspan>'


def sub(text: str, sz: float = 6.8, dy: float = 2.8) -> str:
    return f'<tspan dy="{dy}" font-size="{sz}">{esc(text)}</tspan><tspan dy="{-dy}"></tspan>'


# ---------------------------------------------------------------------------
# 1 & 5. Part V & Part VI Cosmic Time Ladder Locators
# ---------------------------------------------------------------------------

def build_p5_ladder_locator() -> str:
    return build_ladder_locator_svg(
        -44.0,
        17.64,
        "Part V time scale locator spanning Planck quantum gravity (10^-44 s) to the Big Bang Past Hypothesis (13.8 Gyr)",
    )


def build_p6_ladder_locator() -> str:
    return build_ladder_locator_svg(
        -1.7,
        14.2,
        "Part VI time scale locator spanning Sergei Krikalev's 0.02 s time dilation to relativistic voyages across 2.5 million light-years",
    )


# ---------------------------------------------------------------------------
# 2. Ch. 15 — Boltzmann Entropy: Microstates vs. Macrostates (900 x 268)
# ---------------------------------------------------------------------------

def build_ch15_boltzmann_entropy() -> str:
    W, H = 900, 268
    lines = [svg_open(W, H, "Boltzmann statistical entropy: gas expansion microstates and combinatorial multiplicity curve")]
    figure_header(
        lines,
        W,
        "FIGURE 15.1  •  BOLTZMANN’S STATISTICAL ENGINE: MICROSTATES (Ω) VS. MACROSTATES",
        "",
        accent=P5_CARMINE,
    )

    # --- LEFT PANEL: Three Chamber States (x: 0..436) ---
    lines.append(
        f'<text x="0" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'A. Spontaneous expansion of gas into empty space</text>'
    )

    # Deterministic dot layouts for 24 molecules inside a 112x88 chamber
    left_packed = [
        (0.11, 0.14), (0.21, 0.16), (0.32, 0.13), (0.42, 0.18),
        (0.14, 0.29), (0.26, 0.27), (0.38, 0.31), (0.10, 0.44),
        (0.22, 0.41), (0.33, 0.46), (0.44, 0.42), (0.15, 0.57),
        (0.27, 0.59), (0.39, 0.56), (0.11, 0.71), (0.23, 0.73),
        (0.35, 0.69), (0.44, 0.74), (0.16, 0.85), (0.29, 0.86),
        (0.41, 0.88), (0.18, 0.36), (0.31, 0.22), (0.20, 0.66),
    ]
    spreading = [
        (0.10, 0.16), (0.24, 0.14), (0.39, 0.20), (0.56, 0.24),
        (0.14, 0.34), (0.31, 0.32), (0.48, 0.36), (0.64, 0.33),
        (0.11, 0.52), (0.27, 0.49), (0.43, 0.55), (0.58, 0.48),
        (0.17, 0.68), (0.34, 0.66), (0.51, 0.70), (0.67, 0.62),
        (0.12, 0.84), (0.29, 0.83), (0.46, 0.86), (0.62, 0.80),
        (0.74, 0.44), (0.21, 0.25), (0.37, 0.43), (0.53, 0.15),
    ]
    equil = [
        (0.10, 0.15), (0.28, 0.14), (0.46, 0.18), (0.64, 0.15), (0.83, 0.17),
        (0.18, 0.31), (0.37, 0.29), (0.57, 0.33), (0.76, 0.30), (0.91, 0.34),
        (0.11, 0.48), (0.30, 0.50), (0.48, 0.47), (0.68, 0.51), (0.87, 0.49),
        (0.20, 0.66), (0.40, 0.68), (0.58, 0.65), (0.78, 0.69), (0.90, 0.72),
        (0.13, 0.85), (0.34, 0.86), (0.62, 0.84), (0.84, 0.87),
    ]

    chambers = [
        (0, "t = 0  •  CONFINED", "Ω = 1  |  S = 0", "All molecules left", left_packed, True, P2_INDIGO),
        (158, "t = 1  •  EXPANDING", "Ω ≈ 10", "Partition removed", spreading, False, BRASS),
        (316, "t = 2  •  EQUILIBRIUM", "Ω ≈ 10", "50 : 50 macrostate", equil, False, P5_CARMINE),
    ]
    cw, ch, cy = 116, 92, 74
    for idx, (cx, head, om_lbl, note, pts, closed, col) in enumerate(chambers):
        lines.append(
            f'<text x="{cx}" y="{cy - 9}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" '
            f'letter-spacing="0.9" fill="{col}">{esc(head)}</text>'
        )
        # Subtle linen fill on left half at t=0
        if idx == 0:
            lines.append(f'<rect x="{cx}" y="{cy}" width="{cw/2:.1f}" height="{ch}" fill="{LINEN}"/>')
        else:
            lines.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="{LINEN}" opacity="0.55"/>')
        # Outer sharp box
        lines.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="none" stroke="{INK}" stroke-width="1.15"/>')
        # Center partition line (solid if closed, faint dashed if removed)
        mx = cx + cw / 2
        if closed:
            lines.append(f'<line x1="{mx:.1f}" y1="{cy}" x2="{mx:.1f}" y2="{cy + ch}" stroke="{INK}" stroke-width="1.6"/>')
        else:
            lines.append(
                f'<line x1="{mx:.1f}" y1="{cy}" x2="{mx:.1f}" y2="{cy + ch}" stroke="{RULE}" stroke-width="0.9" stroke-dasharray="3 3"/>'
            )
        # Dots
        for px, py in pts:
            dx = cx + 6 + px * (cw - 12)
            dy = cy + 6 + py * (ch - 12)
            lines.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="2.35" fill="{col}"/>')

        # Labels underneath
        if idx == 0:
            om_svg = f'Ω = 1  |  S = 0'
        elif idx == 1:
            om_svg = f'Ω ≈ 10{sup("24")}  |  S = 55 k{sub("B")}'
        else:
            om_svg = f'Ω ≈ 10{sup("29")}  |  S = 67 k{sub("B")}'
        lines.append(
            f'<text x="{cx}" y="{cy + ch + 18}" font-family="{FONT_SANS}" font-size="8.8" font-weight="600" fill="{INK}">{om_svg}</text>'
        )
        lines.append(
            f'<text x="{cx}" y="{cy + ch + 32}" font-family="{FONT_SANS}" font-size="8.3" fill="{MUTED}">{esc(note)} (N = 100)</text>'
        )

        # Forward arrow between chambers
        if idx < 2:
            ax1 = cx + cw + 7
            ax2 = cx + 158 - 7
            ay = cy + ch / 2
            lines.append(f'<line x1="{ax1}" y1="{ay:.1f}" x2="{ax2 - 4}" y2="{ay:.1f}" stroke="{P5_CARMINE}" stroke-width="1.4"/>')
            lines.append(f'<polygon points="{ax2},{ay:.1f} {ax2 - 6},{ay - 3.5:.1f} {ax2 - 6},{ay + 3.5:.1f}" fill="{P5_CARMINE}"/>')

    # Bottom explanatory line under Panel A
    lines.append(f'<line x1="0" y1="216" x2="432" y2="216" stroke="{RULE_FAINT}" stroke-width="0.9"/>')
    lines.append(
        f'<text x="0" y="233" font-family="{FONT_SANS}" font-size="8.7" fill="{INK_SOFT}">'
        f'<tspan font-weight="700" fill="{P5_CARMINE}">Thermodynamic arrow:</tspan> Microscopic collisions are fully reversible,</text>'
    )
    lines.append(
        f'<text x="0" y="247" font-family="{FONT_SANS}" font-size="8.7" fill="{INK_SOFT}">'
        f'yet equilibrium macrostates outnumber ordered ones by factors exceeding 10{sup("29")}.</text>'
    )

    # Vertical hairline divider
    lines.append(f'<line x1="454" y1="34" x2="454" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')

    # --- RIGHT PANEL: Exact Entropy Curve S(f) / (N k_B) (x: 478..900) ---
    rx = 478
    lines.append(
        f'<text x="{rx}" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'B. Entropy landscape S = k{sub("B", 9.0, 3.0)} ln Ω vs. left-half fraction f</text>'
    )
    gx, gy, gw, gh = rx + 42, 78, 368, 128

    # Highlight narrow equilibrium band around f = 0.5
    ex_lo = gx + 0.43 * gw
    ex_hi = gx + 0.57 * gw
    lines.append(f'<rect x="{ex_lo:.1f}" y="{gy}" width="{ex_hi - ex_lo:.1f}" height="{gh}" fill="{LINEN}"/>')
    lines.append(
        f'<line x1="{gx + 0.5 * gw:.1f}" y1="{gy}" x2="{gx + 0.5 * gw:.1f}" y2="{gy + gh}" '
        f'stroke="{P5_CARMINE}" stroke-width="0.9" stroke-dasharray="3 2"/>'
    )

    # Minimal L-axes + horizontal guides
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    for frac, lbl in [(0.0, "0"), (0.5, "0.35"), (1.0, "ln 2")]:
        yy = gy + gh * (1 - frac)
        if frac > 0:
            lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')
        lines.append(f'<text x="{gx - 7}" y="{yy + 3.2:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" fill="{MUTED}">{lbl}</text>')
    lines.append(
        f'<text x="{gx - 28}" y="{gy + gh / 2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" '
        f'fill="{MUTED}" transform="rotate(-90 {gx - 28} {gy + gh / 2:.1f})">S / N k{sub("B", 6.2, 2.2)}</text>'
    )

    # X ticks
    for fval, flbl in [(0.0, "0.0"), (0.25, "0.25"), (0.5, "0.50"), (0.75, "0.75"), (1.0, "1.0")]:
        tx = gx + fval * gw
        lines.append(f'<line x1="{tx:.1f}" y1="{gy + gh}" x2="{tx:.1f}" y2="{gy + gh + 4.5}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{tx:.1f}" y="{gy + gh + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" fill="{MUTED}">{flbl}</text>')
    lines.append(
        f'<text x="{gx + gw / 2:.1f}" y="{gy + gh + 32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{MUTED}">'
        f'Fraction of molecules in left half (f)</text>'
    )

    # Plot exact Shannon/Boltzmann entropy curve: -(f ln f + (1-f) ln(1-f)) / ln 2
    pts = []
    for i in range(121):
        f = i / 120.0
        if f <= 0.0 or f >= 1.0:
            val = 0.0
        else:
            val = -(f * math.log(f) + (1.0 - f) * math.log(1.0 - f)) / math.log(2.0)
        px = gx + f * gw
        py = gy + gh * (1.0 - val)
        pts.append(f"{px:.1f},{py:.1f}")
    lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{P5_CARMINE}" stroke-width="2.3"/>')

    # Direct inline annotations cleanly clear of the curve
    px_mid = gx + 0.5 * gw
    lines.append(f'<circle cx="{px_mid:.1f}" cy="{gy:.1f}" r="4.0" fill="{PAPER}" stroke="{P5_CARMINE}" stroke-width="2.1"/>')
    lines.append(
        f'<text x="{px_mid:.1f}" y="{gy - 17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.5" font-weight="700" fill="{P5_CARMINE}">'
        f'Equilibrium peak (f = 0.50)</text>'
    )
    lines.append(
        f'<text x="{px_mid:.1f}" y="{gy - 6.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">'
        f'Overwhelmingly dominates Ω</text>'
    )

    # Low-entropy start dot at f = 1.0 (all in left half)
    px_one = gx + gw
    py_zero = gy + gh
    lines.append(f'<circle cx="{px_one:.1f}" cy="{py_zero:.1f}" r="4.0" fill="{PAPER}" stroke="{P2_INDIGO}" stroke-width="2.1"/>')
    lines.append(f'<line x1="{px_one - 4:.1f}" y1="{py_zero - 4:.1f}" x2="{px_one - 34:.1f}" y2="{py_zero - 32:.1f}" stroke="{P2_INDIGO}" stroke-width="1"/>')
    lines.append(
        f'<text x="{px_one - 38:.1f}" y="{py_zero - 42:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.3" font-weight="700" fill="{P2_INDIGO}">'
        f't = 0 (all left, Ω = 1)</text>'
    )
    lines.append(
        f'<text x="{px_one - 38:.1f}" y="{py_zero - 31:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">'
        f'Requires past boundary condition</text>'
    )

    # Direction arrow climbing curve cleanly outside right arc
    lines.append(f'<line x1="{gx + 0.90 * gw:.1f}" y1="{gy + 0.36 * gh:.1f}" x2="{gx + 0.74 * gw:.1f}" y2="{gy + 0.11 * gh:.1f}" stroke="{BRASS}" stroke-width="1.3"/>')
    lines.append(
        f'<polygon points="{gx + 0.72 * gw:.1f},{gy + 0.08 * gh:.1f} {gx + 0.735 * gw:.1f},{gy + 0.16 * gh:.1f} {gx + 0.785 * gw:.1f},{gy + 0.11 * gh:.1f}" fill="{BRASS}"/>'
    )
    lines.append(
        f'<text x="{gx + 0.86 * gw:.1f}" y="{gy + 0.19 * gh:.1f}" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" fill="{BRASS}">ΔS &gt; 0</text>'
    )

    lines.append(
        f'<text x="{rx}" y="254" font-family="{FONT_SANS}" font-size="8.3" font-style="italic" fill="{MUTED}">'
        f'For 1 mole (N ≈ 6 × 10{sup("23")}), the peak narrows to 10{sup("-12")} width—rendering reversal astronomically unseen.</text>'
    )
    lines.append("</svg>")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 3. Ch. 16 — The Seven Arrows of Time Interlocking Synthesis Board (900 x 690)
# ---------------------------------------------------------------------------

def build_ch16_seven_arrows_atlas() -> str:
    W, H = 900, 690
    lines = [svg_open(W, H, "The Seven Arrows of Time interlocking synthesis board tracing macroscopic and quantum asymmetries to the Past Hypothesis")]

    # --- TOP APEX: THE PAST HYPOTHESIS (y: 4..100) ---
    lines.append(f'<rect x="0" y="6" width="{W}" height="92" fill="{LINEN}"/>')
    lines.append(f'<line x1="0" y1="6" x2="{W}" y2="6" stroke="{P5_CARMINE}" stroke-width="2.6"/>')
    lines.append(f'<line x1="0" y1="98" x2="{W}" y2="98" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(
        f'<text x="18" y="27" font-family="{FONT_SANS}" font-size="9.2" font-weight="700" letter-spacing="1.8" fill="{P5_CARMINE}">'
        f'MASTER COSMIC BOUNDARY CONDITION  •  THE PAST HYPOTHESIS (t = 0, 13.8 GYR AGO)</text>'
    )
    lines.append(
        f'<text x="18" y="51" font-family="{FONT_DISPLAY}" font-size="18.5" fill="{INK}">'
        f'An extraordinarily smooth, low-entropy Big Bang sets the downhill gradient for cosmic time</text>'
    )
    lines.append(
        f'<text x="18" y="72" font-family="{FONT_SANS}" font-size="9.4" fill="{INK_SOFT}">'
        f'Uniform primordial gravity (near-zero Weyl curvature) carried immense untapped gravitational entropy—phase-space odds estimated by Roger Penrose</text>'
    )
    lines.append(
        f'<text x="18" y="86" font-family="{FONT_SANS}" font-size="9.4" fill="{INK_SOFT}">'
        f'at <tspan font-weight="700" fill="{P5_CARMINE}">1 in 10{sup("10¹²³", 7.0, -3.5)}</tspan>. Microscopic laws stay time-symmetric; this single asymmetric starting boundary tilts nearly every macroscopic arrow.</text>'
    )

    # Descending connectors from Past Hypothesis to Row 1 (01 Thermodynamic & 02 Cosmological)
    # 01 center x = 216, 02 center x = 684
    for cx, col, lbl in [
        (216, P5_CARMINE, "LOW-ENTROPY GRADIENT"),
        (684, P2_INDIGO, "INITIAL EXPANSION VELOCITY"),
    ]:
        lines.append(f'<line x1="{cx}" y1="98" x2="{cx}" y2="128" stroke="{col}" stroke-width="1.8"/>')
        lines.append(f'<polygon points="{cx},134 {cx - 4.5},126 {cx + 4.5},126" fill="{col}"/>')
        lines.append(
            f'<text x="{cx + 9}" y="118" font-family="{FONT_SANS}" font-size="7.6" font-weight="700" letter-spacing="1.0" fill="{col}">{lbl}</text>'
        )

    def draw_arrow_block(
        x: float,
        y: float,
        w: float,
        h: float,
        num: str,
        title: str,
        domain: str,
        accent: str,
        body_lines: list[str],
        tag: str,
        tinted: bool = False,
    ) -> None:
        if tinted:
            lines.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{LINEN}" opacity="0.62"/>')
        lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + w:.1f}" y2="{y:.1f}" stroke="{accent}" stroke-width="2.4"/>')
        lines.append(f'<line x1="{x:.1f}" y1="{y + h:.1f}" x2="{x + w:.1f}" y2="{y + h:.1f}" stroke="{RULE}" stroke-width="0.75"/>')
        # Number + Title
        lines.append(
            f'<text x="{x + 10:.1f}" y="{y + 21:.1f}" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" fill="{accent}">{num}</text>'
        )
        lines.append(
            f'<text x="{x + 34:.1f}" y="{y + 21:.1f}" font-family="{FONT_SANS}" font-size="10.4" font-weight="700" letter-spacing="0.9" fill="{INK}">{esc(title)}</text>'
        )
        lines.append(
            f'<text x="{x + w - 10:.1f}" y="{y + 20.5:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.2" font-weight="600" fill="{MUTED}">{domain}</text>'
        )
        lines.append(f'<line x1="{x + 10:.1f}" y1="{y + 29:.1f}" x2="{x + w - 10:.1f}" y2="{y + 29:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')
        by = y + 46
        for bl in body_lines:
            lines.append(f'<text x="{x + 10:.1f}" y="{by:.1f}" font-family="{FONT_SANS}" font-size="9.2" fill="{INK_SOFT}">{bl}</text>')
            by += 15.2
        lines.append(
            f'<text x="{x + 10:.1f}" y="{y + h - 10:.1f}" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="0.8" fill="{accent}">{tag}</text>'
        )

    # --- ROW 1: THERMODYNAMIC (01) & COSMOLOGICAL (02) (y: 136..256) ---
    draw_arrow_block(
        0, 136, 434, 120,
        "01", "THERMODYNAMIC ARROW", "ΔS ≥ 0", P5_CARMINE,
        [
            "Isolated systems evolve overwhelmingly toward higher multiplicity (Ω).",
            "Heat flows hot → cold; stars fuse hydrogen; teacups shatter; cream mixes.",
            "Acts as the central engine powering radiative, biological &amp; memory arrows.",
        ],
        "PRIMARY MACROSCOPIC DRIVER  •  ENTROPY PRODUCTION",
        tinted=True,
    )
    draw_arrow_block(
        466, 136, 434, 120,
        "02", "COSMOLOGICAL ARROW", "a(t) EXPANSION", P2_INDIGO,
        [
            "Space itself expands from the hot Big Bang into dark-energy acceleration.",
            "Hubble expansion cools the cosmic microwave background (3,000 K → 2.7 K)",
            "and opens a cold night-sky sink that allows stars &amp; planets to radiate heat.",
        ],
        "SETS GLOBAL COLD SINK  •  LINKED TO THERMODYNAMIC ARROW",
    )
    # Mutual coupling arrow between 01 and 02
    lines.append(f'<line x1="436" y1="196" x2="464" y2="196" stroke="{BRASS}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    lines.append(f'<polygon points="434,196 440,193 440,199" fill="{BRASS}"/>')
    lines.append(f'<polygon points="466,196 460,193 460,199" fill="{BRASS}"/>')

    # --- DISTRIBUTION BUS from 01 Thermodynamic -> Row 2 (03, 04, 05) ---
    # Trunk drops from x=216, y=256 to y=282; horizontal bus spans x=142..758; drops to 03(142), 04(450), 05(758)
    lines.append(f'<line x1="216" y1="256" x2="216" y2="282" stroke="{P5_CARMINE}" stroke-width="1.8"/>')
    lines.append(f'<line x1="142" y1="282" x2="758" y2="282" stroke="{P5_CARMINE}" stroke-width="1.6"/>')
    for bx, col in [(142, BRASS), (450, P3_CORAL), (758, P4_TEAL)]:
        lines.append(f'<line x1="{bx}" y1="282" x2="{bx}" y2="304" stroke="{col}" stroke-width="1.6"/>')
        lines.append(f'<polygon points="{bx},310 {bx - 4.2},302 {bx + 4.2},302" fill="{col}"/>')
    lines.append(
        f'<rect x="302" y="274" width="296" height="15" fill="{PAPER}"/>'
    )
    lines.append(
        f'<text x="450" y="284.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.6" font-weight="700" letter-spacing="1.2" fill="{P5_CARMINE}">'
        f'THERMODYNAMIC DESCENT INTO MACROSCOPIC ARROWS</text>'
    )

    # --- ROW 2: RADIATIVE (03), PSYCHOLOGICAL (04), CAUSAL (05) (y: 312..446) ---
    w3 = 284
    gap3 = 24
    draw_arrow_block(
        0, 312, w3, 134,
        "03", "RADIATIVE ARROW", "EM &amp; WAVES", BRASS,
        [
            "Ripples spread outward from a stone;",
            "stars emit light rather than absorbing",
            "converging shells from empty space.",
            "Maxwell’s equations allow advanced",
            "waves, ruled out by low-entropy past.",
        ],
        "RETARDED WAVES ONLY",
    )
    draw_arrow_block(
        w3 + gap3, 312, w3, 134,
        "04", "PSYCHOLOGICAL ARROW", "MEMORY (~20 W)", P3_CORAL,
        [
            "We hold memories &amp; photographs of",
            "yesterday, never tomorrow. Writing",
            "durable neural traces dissipates heat",
            "into an entropy sink (Landauer cost),",
            "locking memory to rising entropy.",
        ],
        "RECORDS REQUIRE ENTROPY SINK",
    )
    draw_arrow_block(
        2 * (w3 + gap3), 312, w3, 134,
        "05", "CAUSAL ARROW", "INTERVENTION", P4_TEAL,
        [
            "Causes precede effects; present acts",
            "branch the future, not the past.",
            "Past is tightly anchored by the Past",
            "Hypothesis, while the unconstrained",
            "future stays open to small nudges.",
        ],
        "ASYMMETRIC COUNTERFACTUALS",
    )

    # Subtle quantum coupling connector down from Row 2 to Row 3 (07 Quantum Decoherence)
    lines.append(
        f'<line x1="684" y1="446" x2="684" y2="486" stroke="{P7_FOREST}" stroke-width="1.5" stroke-dasharray="4 3"/>'
    )
    lines.append(f'<polygon points="684,492 679.5,484 688.5,484" fill="{P7_FOREST}"/>')
    lines.append(
        f'<text x="694" y="472" font-family="{FONT_SANS}" font-size="7.6" font-weight="700" letter-spacing="0.9" fill="{P7_FOREST}">'
        f'ENVIRONMENTAL ENTANGLEMENT &amp; RECORDS</text>'
    )

    # Independent tag above 06 Particle Physics CP/T
    lines.append(f'<line x1="216" y1="471" x2="216" y2="486" stroke="{P6_VIOLET}" stroke-width="1.4" stroke-dasharray="2 3"/>')
    lines.append(f'<polygon points="216,492 211.5,484 220.5,484" fill="{P6_VIOLET}"/>')
    lines.append(
        f'<text x="216" y="465" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.6" font-weight="700" letter-spacing="1.0" fill="{P6_VIOLET}">'
        f'INDEPENDENT MICROSCOPIC DYNAMICAL ASYMMETRY (NOT ENTROPIC)</text>'
    )

    # --- ROW 3: WEAK-FORCE CP/T (06) & QUANTUM DECOHERENCE (07) (y: 494..622) ---
    draw_arrow_block(
        0, 494, 434, 128,
        "06", "WEAK-FORCE CP / T ARROW", "1964 &amp; 2012", P6_VIOLET,
        [
            "Only fundamental microscopic law that distinguishes forward from backward.",
            "Observed in neutral kaons (Cronin &amp; Fitch, 1964) and directly as T-violation",
            "in B-mesons (BaBar, 2012). Vital for matter–antimatter survival, yet far too",
            "rare &amp; weak to drive everyday thermodynamic irreversibility.",
        ],
        "TRUE MICRO-ASYMMETRY  •  TOO WEAK FOR MACROSCOPIC FLOW",
    )
    draw_arrow_block(
        466, 494, 434, 128,
        "07", "QUANTUM DECOHERENCE ARROW", f"10{sup('-20', 6.2, -2.8)} S / 2025", P7_FOREST,
        [
            "Ambient photons &amp; air molecules entangle superpositions in ~10" + sup("-20") + " s,",
            "broadcasting redundant classical records (Zurek’s Quantum Darwinism).",
            "Open-system physics (Al-Khalili &amp; Rocco, 2025) preserves global T-symmetry",
            "by permitting two opposing emergent arrows away from an initial state.",
        ],
        "BRIDGES QUANTUM SUPERPOSITION &amp; CLASSICAL RECORDS",
        tinted=True,
    )

    # --- BOTTOM SYNTHESIS AXIS (y: 642..688) ---
    lines.append(f'<line x1="0" y1="644" x2="{W}" y2="644" stroke="{INK}" stroke-width="1.2"/>')
    # Gradient-free stepped entropy bar showing cosmic arrow progression
    seg_w = 180
    colors = [P2_INDIGO, SLATE_BLUE, P4_TEAL, BRASS, P5_CARMINE]
    for i, col in enumerate(colors):
        lines.append(f'<rect x="{i * seg_w}" y="652" width="{seg_w - 2}" height="7" fill="{col}"/>')
    lines.append(f'<polygon points="{W},655.5 {W - 10},650.5 {W - 10},660.5" fill="{P5_CARMINE}"/>')
    lines.append(
        f'<text x="0" y="678" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{P2_INDIGO}">'
        f'PAST HYPOTHESIS (13.8 GYR • LOW S)</text>'
    )
    lines.append(
        f'<text x="450" y="678" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{INK}">'
        f'PRESENT EPOCH: STARS, LIFE, MEMORY &amp; CHOICE SURF THE GRADIENT</text>'
    )
    lines.append(
        f'<text x="{W}" y="678" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{P5_CARMINE}">'
        f'HEAT DEATH (&gt; 10{sup("100")} YR • MAX S)</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 4. Ch. 17 — Two Opposing Quantum Arrows & Page–Wootters Clock (900 x 270)
# ---------------------------------------------------------------------------

def build_ch17_quantum_arrows_pw() -> str:
    W, H = 900, 270
    lines = [svg_open(W, H, "Opposing quantum arrows of time in open systems (Al-Khalili & Rocco 2025) and Page-Wootters entanglement clock")]
    figure_header(
        lines,
        W,
        "FIGURE 17.1  •  DUAL QUANTUM ARROWS (2025) & THE PAGE–WOOTTERS ENTANGLEMENT CLOCK (1983)",
        "",
        accent=P5_CARMINE,
    )

    # --- PANEL A: Two Opposing Quantum Arrows (x: 0..438) ---
    lines.append(
        f'<text x="0" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'A. Open quantum system: two opposing arrows from t = 0</text>'
    )
    gx, gy, gw, gh = 38, 66, 386, 138
    mid_x = gx + gw / 2
    base_y = gy + gh

    # Axes: horizontal time axis at bottom, vertical symmetry line at t=0
    lines.append(f'<line x1="{gx}" y1="{base_y}" x2="{gx + gw}" y2="{base_y}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{mid_x:.1f}" y1="{gy}" x2="{mid_x:.1f}" y2="{base_y + 4}" stroke="{BRASS}" stroke-width="1.1" stroke-dasharray="3 2"/>')
    # Y-axis left hairline
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{base_y}" stroke="{RULE}" stroke-width="0.9"/>')
    lines.append(
        f'<text x="{gx - 12}" y="{gy + gh / 2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" '
        f'fill="{MUTED}" transform="rotate(-90 {gx - 12} {gy + gh / 2:.1f})">Entanglement entropy S</text>'
    )

    # Symmetric thermal-bath entropy rise curve: kept comfortably below top arrows
    pts_left, pts_right = [], []
    for i in range(61):
        u = i / 60.0  # 0 to 1
        s_val = 0.13 + 0.64 * (1.0 - math.exp(-(u * 2.4) ** 1.45))
        yy = base_y - s_val * gh
        pts_right.append(f"{mid_x + u * (gw / 2 - 10):.1f},{yy:.1f}")
        pts_left.append(f"{mid_x - u * (gw / 2 - 10):.1f},{yy:.1f}")

    lines.append(f'<polyline points="{" ".join(pts_left)}" fill="none" stroke="{P2_INDIGO}" stroke-width="2.4"/>')
    lines.append(f'<polyline points="{" ".join(pts_right)}" fill="none" stroke="{P5_CARMINE}" stroke-width="2.4"/>')

    # Minimum node at t = 0
    y0 = base_y - 0.13 * gh
    lines.append(f'<circle cx="{mid_x:.1f}" cy="{y0:.1f}" r="4.5" fill="{PAPER}" stroke="{BRASS}" stroke-width="2.2"/>')
    lines.append(
        f'<text x="{mid_x:.1f}" y="{base_y + 17}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{BRASS}">t = 0</text>'
    )
    lines.append(f'<text x="{gx + 4}" y="{base_y + 17}" font-family="{FONT_MONO}" font-size="8.4" fill="{P2_INDIGO}">← −t (Mirror Arrow)</text>')
    lines.append(f'<text x="{gx + gw - 4}" y="{base_y + 17}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" fill="{P5_CARMINE}">+t (Forward Arrow) →</text>')

    # Direction arrows floating cleanly above both branches
    lines.append(f'<line x1="{mid_x - 24:.1f}" y1="{gy + 19}" x2="{mid_x - 110:.1f}" y2="{gy + 19}" stroke="{P2_INDIGO}" stroke-width="1.3"/>')
    lines.append(f'<polygon points="{mid_x - 116:.1f},{gy + 19} {mid_x - 108:.1f},{gy + 15.5} {mid_x - 108:.1f},{gy + 22.5}" fill="{P2_INDIGO}"/>')
    lines.append(f'<text x="{mid_x - 70:.1f}" y="{gy + 11}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P2_INDIGO}">ARROW B (ΔS &gt; 0)</text>')

    lines.append(f'<line x1="{mid_x + 24:.1f}" y1="{gy + 19}" x2="{mid_x + 110:.1f}" y2="{gy + 19}" stroke="{P5_CARMINE}" stroke-width="1.3"/>')
    lines.append(f'<polygon points="{mid_x + 116:.1f},{gy + 19} {mid_x + 108:.1f},{gy + 15.5} {mid_x + 108:.1f},{gy + 22.5}" fill="{P5_CARMINE}"/>')
    lines.append(f'<text x="{mid_x + 70:.1f}" y="{gy + 11}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P5_CARMINE}">ARROW A (ΔS &gt; 0)</text>')

    lines.append(
        f'<text x="0" y="241" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">'
        f'<tspan font-weight="700" fill="{INK}">Guff, Shastry, Rocco &amp; Al-Khalili (2025):</tspan> Tracing out a thermal bath preserves</text>'
    )
    lines.append(
        f'<text x="0" y="255" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">'
        f'global T-symmetry by yielding two symmetric arrows diverging from t = 0.</text>'
    )

    # Vertical hairline divider
    lines.append(f'<line x1="454" y1="34" x2="454" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')

    # --- PANEL B: Page–Wootters Entanglement Clock (x: 474..900) ---
    rx = 474
    rw = W - rx
    lines.append(
        f'<text x="{rx}" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'B. Page–Wootters mechanism: internal time from entanglement</text>'
    )

    # Outer static universe enclosure (dashed hairline) — taller so wave labels sit cleanly inside
    bx, by, bw, bh = rx, 54, rw, 166
    lines.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{LINEN}" opacity="0.45"/>')
    lines.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="5 3"/>')
    lines.append(
        f'<text x="{bx + 12}" y="{by + 16}" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" letter-spacing="1.1" fill="{P2_INDIGO}">'
        f'GLOBAL TIMELESS STATE:  <tspan font-family="{FONT_DISPLAY}" font-size="10.5" fill="{INK}">Ĥ|Ψ⟩ = 0</tspan>  (STATIC OUTSIDE)</text>'
    )

    # Track labels on left inside box
    lines.append(f'<text x="{bx + 12}" y="{by + 56}" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{BRASS}">CLOCK C</text>')
    lines.append(f'<text x="{bx + 12}" y="{by + 68}" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Internal dial</text>')

    lines.append(f'<text x="{bx + 12}" y="{by + 126}" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{P5_CARMINE}">SYSTEM S</text>')
    lines.append(f'<text x="{bx + 12}" y="{by + 138}" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Evolving state</text>')

    # Three correlated entangled snapshots
    cols_x = [bx + 136, bx + 252, bx + 368]
    hand_angles = [-90, -15, 70]  # degrees
    wave_shifts = [-14, 0, 14]
    for i, (cx, ang, sh) in enumerate(zip(cols_x, hand_angles, wave_shifts), start=1):
        cy_c = by + 56
        lines.append(f'<circle cx="{cx}" cy="{cy_c}" r="17" fill="{PAPER}" stroke="{BRASS}" stroke-width="1.5"/>')
        lines.append(f'<circle cx="{cx}" cy="{cy_c}" r="1.8" fill="{INK}"/>')
        rad = math.radians(ang)
        hx = cx + 12.0 * math.cos(rad)
        hy = cy_c + 12.0 * math.sin(rad)
        lines.append(f'<line x1="{cx}" y1="{cy_c}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.7"/>')
        lines.append(
            f'<text x="{cx}" y="{cy_c - 21}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="10.2" fill="{BRASS}">'
            f'|t{sub(str(i), 7.0, 2.2)}⟩</text>'
        )

        # Entanglement wavy vertical link between Clock C and System S
        wy1, wy2 = cy_c + 19, by + 104
        wpts = []
        for k in range(13):
            frac = k / 12.0
            wy = wy1 + frac * (wy2 - wy1)
            wx = cx + 4.5 * math.sin(frac * 3 * math.pi)
            wpts.append(f"{wx:.1f},{wy:.1f}")
        lines.append(f'<polyline points="{" ".join(wpts)}" fill="none" stroke="{P7_FOREST}" stroke-width="1.25"/>')

        # System S wave packet at y = by + 124
        cy_s = by + 124
        lines.append(f'<line x1="{cx - 32}" y1="{cy_s + 8}" x2="{cx + 32}" y2="{cy_s + 8}" stroke="{RULE}" stroke-width="0.9"/>')
        ppts = []
        for k in range(29):
            u = -30 + k * (60 / 28.0)
            amp = 17.0 * math.exp(-((u - sh) ** 2) / 90.0)
            ppts.append(f"{cx + u:.1f},{cy_s + 8 - amp:.1f}")
        lines.append(f'<polyline points="{" ".join(ppts)}" fill="none" stroke="{P5_CARMINE}" stroke-width="2.0"/>')
        lines.append(
            f'<text x="{cx}" y="{cy_s + 24}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="10.0" fill="{P5_CARMINE}">'
            f'|ψ{sub("S", 6.8, 2.2)}(t{sub(str(i), 6.5, 2.2)})⟩</text>'
        )

        # Conditional step arrow between snapshots
        if i < 3:
            ax1, ax2 = cx + 23, cols_x[i] - 23
            lines.append(f'<line x1="{ax1}" y1="{cy_c}" x2="{ax2 - 4}" y2="{cy_c}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="2 2"/>')
            lines.append(f'<polygon points="{ax2},{cy_c} {ax2 - 5},{cy_c - 2.8} {ax2 - 5},{cy_c + 2.8}" fill="{MUTED}"/>')

    # Label entanglement between col 1 & 2
    lines.append(
        f'<text x="{bx + 194}" y="{by + 92}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" '
        f'letter-spacing="0.8" fill="{P7_FOREST}">ENTANGLED</text>'
    )

    # Wrap ket brackets in FONT_DISPLAY so zero Type3 fallback ever occurs inside SVG
    ket = f'<tspan font-family="{FONT_DISPLAY}" font-size="9.6">⟩</tspan>'
    lines.append(
        f'<text x="{rx}" y="241" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">'
        f'<tspan font-weight="700" fill="{INK}">Conditional evolution:</tspan> Projecting global |Ψ{ket} onto clock state |t{sub("C", 6.4, 2.0)}{ket} recovers</text>'
    )
    lines.append(
        f'<text x="{rx}" y="255" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">'
        f'ordinary Schrödinger dynamics |ψ{sub("S", 6.4, 2.0)}(t){ket} inside a globally timeless cosmos.</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 6. Ch. 18 — Twin Paradox Minkowski Diagram + Relativistic 1g Flight (900 x 272)
# ---------------------------------------------------------------------------

def build_ch18_twin_paradox_1g() -> str:
    W, H = 900, 272
    lines = [svg_open(W, H, "Twin Paradox Minkowski spacetime diagram showing simultaneity flip and 1g relativistic starship proper time curve")]
    figure_header(
        lines,
        W,
        "FIGURE 18.1  •  MAXIMAL AGING IN MINKOWSKI SPACETIME & RELATIVISTIC 1g INTERGALACTIC FLIGHT",
        "",
        accent=P6_VIOLET,
    )

    # --- PANEL A: Twin Paradox Minkowski Diagram (x: 0..436) ---
    lines.append(
        f'<text x="0" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'A. Twin Paradox at v = 0.8c (γ = 5/3): simultaneity jump</text>'
    )
    gx, gy, gw, gh = 54, 62, 342, 162
    # Scale: ct in [0, 10 yr] -> y from gy+gh to gy; x in [0, 6 ly] -> x from gx to gx+gw
    def sx(x_ly: float) -> float:
        return gx + (x_ly / 6.2) * gw

    def sy(ct_yr: float) -> float:
        return gy + gh - (ct_yr / 10.5) * gh

    # Shaded 6.4-year simultaneity gap along Earth's vertical worldline (t = 1.8 to 8.2)
    lines.append(
        f'<rect x="{sx(0) - 5:.1f}" y="{sy(8.2):.1f}" width="10" height="{sy(1.8) - sy(8.2):.1f}" fill="{LINEN}"/>'
    )
    lines.append(
        f'<line x1="{sx(0):.1f}" y1="{sy(1.8):.1f}" x2="{sx(0):.1f}" y2="{sy(8.2):.1f}" stroke="{P5_CARMINE}" stroke-width="3.6" opacity="0.35"/>'
    )

    # Axes
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')

    # Faint 45-degree light ray ct = x
    lines.append(
        f'<line x1="{sx(0):.1f}" y1="{sy(0):.1f}" x2="{sx(6.0):.1f}" y2="{sy(6.0):.1f}" '
        f'stroke="{RULE}" stroke-width="0.9" stroke-dasharray="3 3"/>'
    )
    lines.append(
        f'<text x="{sx(2.9):.1f}" y="{sy(2.0):.1f}" font-family="{FONT_MONO}" font-size="7.7" fill="{MUTED}">light cone (c)</text>'
    )

    # Y ticks (Earth years 0..10)
    for yr in [0, 2, 5, 8, 10]:
        yy = sy(yr)
        lines.append(f'<line x1="{gx - 4}" y1="{yy:.1f}" x2="{gx}" y2="{yy:.1f}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{gx - 8}" y="{yy + 3.2:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{yr} yr</text>')
    lines.append(
        f'<text x="{gx - 38}" y="{gy + gh / 2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" '
        f'fill="{MUTED}" transform="rotate(-90 {gx - 38} {gy + gh / 2:.1f})">Earth time ct</text>'
    )

    # X ticks
    for xly in [0, 2, 4, 6]:
        xx = sx(xly)
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 4}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{xx:.1f}" y="{gy + gh + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{xly} ly</text>')
    lines.append(f'<text x="{gx + gw / 2:.1f}" y="{gy + gh + 32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" fill="{MUTED}">Distance from Earth (x)</text>')

    # Tilted lines of simultaneity for outbound (slope = +v/c = +0.8) and inbound (slope = -0.8)
    for frac in [0.5, 1.0]:
        xb, tb = 4.0 * frac, 5.0 * frac
        t_int = tb - 0.8 * xb
        lines.append(
            f'<line x1="{sx(0):.1f}" y1="{sy(t_int):.1f}" x2="{sx(xb):.1f}" y2="{sy(tb):.1f}" '
            f'stroke="{BRASS}" stroke-width="1.05" stroke-dasharray="4 2.5"/>'
        )
    for frac in [0.0, 0.5]:
        xb, tb = 4.0 * (1.0 - frac), 5.0 + 5.0 * frac
        t_int = tb + 0.8 * xb
        if t_int <= 10.2:
            lines.append(
                f'<line x1="{sx(0):.1f}" y1="{sy(t_int):.1f}" x2="{sx(xb):.1f}" y2="{sy(tb):.1f}" '
                f'stroke="{P4_TEAL}" stroke-width="1.05" stroke-dasharray="4 2.5"/>'
            )

    # Stay-at-home Twin A worldline
    lines.append(f'<line x1="{sx(0):.1f}" y1="{sy(0):.1f}" x2="{sx(0):.1f}" y2="{sy(10):.1f}" stroke="{P4_TEAL}" stroke-width="2.6"/>')
    # Traveling Twin B worldline: (0,0) -> (4,5) -> (0,10)
    lines.append(
        f'<polyline points="{sx(0):.1f},{sy(0):.1f} {sx(4):.1f},{sy(5):.1f} {sx(0):.1f},{sy(10):.1f}" '
        f'fill="none" stroke="{P6_VIOLET}" stroke-width="2.5"/>'
    )
    # Turnaround & reunion nodes
    lines.append(f'<circle cx="{sx(4):.1f}" cy="{sy(5):.1f}" r="4.4" fill="{PAPER}" stroke="{P6_VIOLET}" stroke-width="2.2"/>')
    lines.append(f'<circle cx="{sx(0):.1f}" cy="{sy(10):.1f}" r="4.4" fill="{PAPER}" stroke="{P4_TEAL}" stroke-width="2.2"/>')

    # Clean direct annotations
    lines.append(
        f'<text x="{sx(4) + 10:.1f}" y="{sy(5) - 6:.1f}" font-family="{FONT_SANS}" font-size="8.5" font-weight="700" fill="{P6_VIOLET}">Turnaround (τ = 3 yr)</text>'
    )
    lines.append(
        f'<text x="{sx(4) + 10:.1f}" y="{sy(5) + 6:.1f}" font-family="{FONT_SANS}" font-size="8.0" fill="{INK_SOFT}">Switches inertial frame</text>'
    )
    lines.append(
        f'<text x="{sx(0) + 10:.1f}" y="{sy(10) - 2:.1f}" font-family="{FONT_SANS}" font-size="8.5" font-weight="700" fill="{P4_TEAL}">Reunion: Earth 10 yr vs. Ship 6 yr</text>'
    )
    lines.append(
        f'<text x="{sx(0) + 12:.1f}" y="{sy(5.1):.1f}" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" fill="{P5_CARMINE}">6.4 yr</text>'
    )
    lines.append(
        f'<text x="{sx(0) + 12:.1f}" y="{sy(4.2):.1f}" font-family="{FONT_SANS}" font-size="7.7" fill="{P5_CARMINE}">simultaneity</text>'
    )
    lines.append(
        f'<text x="{sx(0) + 12:.1f}" y="{sy(3.4):.1f}" font-family="{FONT_SANS}" font-size="7.7" fill="{P5_CARMINE}">jump on Earth</text>'
    )

    # Vertical hairline divider
    lines.append(f'<line x1="454" y1="34" x2="454" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')

    # --- PANEL B: Constant 1g Starship Proper Time vs. Distance (x: 476..900) ---
    rx = 476
    lines.append(
        f'<text x="{rx}" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'B. Shipboard proper time τ at constant 1g thrust (flip at midpoint)</text>'
    )
    bx, by, bw, bh = rx + 40, 66, 372, 152

    # Log distance D from 1 ly (10^0) to 10^7 ly; linear proper time tau from 0 to 35 yr
    def dx(dist_ly: float) -> float:
        return bx + (math.log10(dist_ly) / 7.0) * bw

    def dy(tau_yr: float) -> float:
        return by + bh - (tau_yr / 35.0) * bh

    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx}" y2="{by + bh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{bx}" y1="{by + bh}" x2="{bx + bw}" y2="{by + bh}" stroke="{INK}" stroke-width="1"/>')

    # Horizontal gridlines (ship years)
    for tyr in [0, 10, 20, 30]:
        yy = dy(tyr)
        if tyr > 0:
            lines.append(f'<line x1="{bx}" y1="{yy:.1f}" x2="{bx + bw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')
        lines.append(f'<text x="{bx - 7}" y="{yy + 3.2:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{tyr} yr</text>')
    lines.append(
        f'<text x="{bx - 32}" y="{by + bh / 2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" '
        f'fill="{MUTED}" transform="rotate(-90 {bx - 32} {by + bh / 2:.1f})">Ship time τ (one-way)</text>'
    )

    # X-axis log ticks
    for exp in range(0, 8):
        tx = dx(10 ** exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{by + bh}" x2="{tx:.1f}" y2="{by + bh + 4}" stroke="{INK}" stroke-width="0.9"/>')
        if exp in [0, 2, 4, 6, 7]:
            lbl = "1 ly" if exp == 0 else f'10{sup(str(exp), 6.4, -3.2)} ly'
            anch = "end" if exp == 7 else "middle"
            lines.append(f'<text x="{tx:.1f}" y="{by + bh + 16}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">{lbl}</text>')
    lines.append(
        f'<text x="{bx + bw / 2:.1f}" y="{by + bh + 32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" fill="{MUTED}">'
        f'Destination distance D (light-years, logarithmic)</text>'
    )

    # Exact relativistic 1g accelerate-half / decelerate-half curve:
    c_over_a = 0.96875
    cpts = []
    for i in range(141):
        exp = 7.0 * i / 140.0
        D = 10.0 ** exp
        tau = 2.0 * c_over_a * math.acosh(1.0 + D / (2.0 * c_over_a))
        cpts.append(f"{dx(D):.1f},{dy(tau):.1f}")
    lines.append(f'<polyline points="{" ".join(cpts)}" fill="none" stroke="{P6_VIOLET}" stroke-width="2.4"/>')

    # Key astrophysical milestones — cleanly positioned off axes and curve
    milestones = [
        (4.24, "Proxima Centauri", "3.6 yr ship", -2, -31, "start", P4_TEAL),
        (1344.0, "Orion Nebula", "14.0 yr", -8, -10, "end", BRASS),
        (26000.0, "Galactic Center", "19.8 yr", 8, 13, "start", BRASS),
        (2.537e6, "Andromeda (2.5 Mly)", "28.6 yr ship!", -10, -10, "end", P5_CARMINE),
    ]
    for dist, name, note, ox, oy, anch, col in milestones:
        tau = 2.0 * c_over_a * math.acosh(1.0 + dist / (2.0 * c_over_a))
        mx, my = dx(dist), dy(tau)
        lines.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4.2" fill="{PAPER}" stroke="{col}" stroke-width="2.1"/>')
        lines.append(f'<text x="{mx + ox:.1f}" y="{my + oy:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.3" font-weight="700" fill="{col}">{esc(name)}</text>')
        lines.append(f'<text x="{mx + ox:.1f}" y="{my + oy + 10.5:.1f}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="7.7" fill="{INK_SOFT}">{esc(note)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 7. Ch. 19 — Wormhole Specimen Callouts Overlay (900 x 620 on #0A0C0B)
# ---------------------------------------------------------------------------

def build_ch19_wormhole_callouts() -> str:
    """Dead-on gold leader-line callouts visually aligned to assets/plates/ch19_wormhole_throat.jpg."""
    callouts = [
        (
            392, 236, 265, 96, 224, "end",
            "UPPER MOUTH A",
            "Spherical portal smoothly glued",
            "to flat external spacetime (Region A)",
        ),
        (
            498, 190, 620, 86, 662, "start",
            "CURVED GEODESIC SHORTCUT",
            "Light & travelers cross the throat",
            "in moments vs. light-years outside",
        ),
        (
            472, 305, 634, 298, 666, "start",
            "EXOTIC-MATTER THROAT",
            "Negative energy density violates",
            "ANEC, defying gravitational collapse",
        ),
        (
            412, 368, 260, 512, 224, "end",
            "LOWER MOUTH B",
            "Second mouth opening onto distant",
            "space—or an earlier clock epoch",
        ),
        (
            618, 415, 658, 512, 682, "start",
            "EXTERNAL SPACETIME SHEET",
            "Ordinary long-way cosmos spanning",
            "light-years between mouths A and B",
        ),
    ]
    return build_dark_callout_overlay(
        900,
        620,
        "Annotated anatomy of a Morris-Thorne traversable wormhole showing upper mouth, curved geodesic, exotic-matter throat, lower mouth, and spacetime sheet",
        callouts,
    )


# ---------------------------------------------------------------------------
# 8. Ch. 19 — Turning a Wormhole Into a Time Machine (900 x 268)
# ---------------------------------------------------------------------------

def build_ch19_wormhole_desync() -> str:
    W, H = 900, 268
    lines = [svg_open(W, H, "Three-stage Morris-Thorne-Yurtsever mechanism converting a spatial wormhole into a time machine with causal floor t0")]
    figure_header(
        lines,
        W,
        "FIGURE 19.1  •  CONVERTING A SPATIAL WORMHOLE INTO A TIME MACHINE (MORRIS–THORNE–YURTSEVER, 1988)",
        "",
        accent=P6_VIOLET,
    )

    # Three stage panels: [0..280], [310..590], [620..900]
    stages = [
        (0, 280, "STAGE 1  •  SYNCHRONIZED", "t = 2050 (Spatial Shortcut Only)", P2_INDIGO),
        (310, 280, "STAGE 2  •  RELATIVISTIC TRIP", "Mouth B Ages Slower (Twin Paradox)", BRASS),
        (620, 280, "STAGE 3  •  TIME MACHINE", "8-Year Offset Locked Across Throat", P6_VIOLET),
    ]
    for sx, sw, kicker, sub_lbl, col in stages:
        lines.append(f'<line x1="{sx}" y1="40" x2="{sx + sw}" y2="40" stroke="{col}" stroke-width="2.0"/>')
        lines.append(f'<text x="{sx}" y="56" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="1.0" fill="{col}">{esc(kicker)}</text>')
        lines.append(f'<text x="{sx}" y="70" font-family="{FONT_DISPLAY}" font-size="12.6" font-style="italic" fill="{INK}">{esc(sub_lbl)}</text>')

    # Hairline dividers between stages
    lines.append(f'<line x1="295" y1="40" x2="295" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')
    lines.append(f'<line x1="605" y1="40" x2="605" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')

    # --- STAGE 1 DIAGRAM (x: 0..280, y: 84..216) ---
    # Two synchronized wormhole mouths A (left) and B (right) connected by short curved throat
    ax1, bx1, my1 = 68, 212, 146
    # Outer flat space line
    lines.append(f'<line x1="14" y1="{my1}" x2="266" y2="{my1}" stroke="{RULE}" stroke-width="1.2"/>')
    # Throat arch underneath
    lines.append(f'<path d="M {ax1},{my1 + 16} Q 140,{my1 + 56} {bx1},{my1 + 16}" fill="none" stroke="{P6_VIOLET}" stroke-width="4.5" opacity="0.28"/>')
    lines.append(f'<path d="M {ax1},{my1 + 16} Q 140,{my1 + 56} {bx1},{my1 + 16}" fill="none" stroke="{P6_VIOLET}" stroke-width="1.4" stroke-dasharray="4 2"/>')
    for mx, lbl, yr in [(ax1, "MOUTH A", "2050"), (bx1, "MOUTH B", "2050")]:
        lines.append(f'<circle cx="{mx}" cy="{my1}" r="16" fill="{LINEN}" stroke="{P2_INDIGO}" stroke-width="2"/>')
        lines.append(f'<text x="{mx}" y="{my1 + 3.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{INK}">{yr}</text>')
        lines.append(f'<text x="{mx}" y="{my1 - 24}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P2_INDIGO}">{lbl}</text>')
    lines.append(f'<text x="140" y="{my1 + 48}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P6_VIOLET}">Short throat (Δt = 0)</text>')
    lines.append(f'<text x="0" y="238" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">Clocks in both mouths tick in lockstep;</text>')
    lines.append(f'<text x="0" y="252" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">crossing links only two places in 2050.</text>')

    # --- STAGE 2 DIAGRAM (x: 310..590) ---
    # Vertical spacetime progression: Mouth A stays at x=356 (2050 -> 2060), Mouth B loops right at 0.98c (2050 -> 2052)
    ax2 = 362
    y_bot, y_top = 196, 94
    lines.append(f'<line x1="{ax2}" y1="{y_bot}" x2="{ax2}" y2="{y_top}" stroke="{P2_INDIGO}" stroke-width="2.4"/>')
    lines.append(f'<circle cx="{ax2}" cy="{y_bot}" r="4.2" fill="{PAPER}" stroke="{P2_INDIGO}" stroke-width="2"/>')
    lines.append(f'<circle cx="{ax2}" cy="{y_top}" r="4.2" fill="{PAPER}" stroke="{P2_INDIGO}" stroke-width="2"/>')
    lines.append(f'<text x="{ax2 - 10}" y="{y_bot + 3}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">2050</text>')
    lines.append(f'<text x="{ax2 - 10}" y="{y_top + 3}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{P2_INDIGO}">2060</text>')
    lines.append(f'<text x="{ax2 - 10}" y="{(y_bot + y_top) / 2 + 3:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P2_INDIGO}">+10 yr</text>')

    # Mouth B curved relativistic trip out & back
    bx2 = 432
    lines.append(
        f'<path d="M {bx2},{y_bot} Q 560,{(y_bot + y_top) / 2:.1f} {bx2},{y_top}" fill="none" stroke="{BRASS}" stroke-width="2.3"/>'
    )
    lines.append(f'<circle cx="{bx2}" cy="{y_bot}" r="4.2" fill="{PAPER}" stroke="{BRASS}" stroke-width="2"/>')
    lines.append(f'<circle cx="{bx2}" cy="{y_top}" r="4.2" fill="{PAPER}" stroke="{BRASS}" stroke-width="2"/>')
    # Throat connector at start & end
    lines.append(f'<line x1="{ax2 + 5}" y1="{y_bot}" x2="{bx2 - 5}" y2="{y_bot}" stroke="{P6_VIOLET}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    lines.append(f'<line x1="{ax2 + 5}" y1="{y_top}" x2="{bx2 - 5}" y2="{y_top}" stroke="{P6_VIOLET}" stroke-width="1.3" stroke-dasharray="3 2"/>')

    lines.append(f'<text x="{bx2 + 78}" y="138" font-family="{FONT_SANS}" font-size="8.3" font-weight="700" fill="{BRASS}">v ≈ 0.98c</text>')
    lines.append(f'<text x="{bx2 + 78}" y="151" font-family="{FONT_SANS}" font-size="8.0" fill="{INK_SOFT}">Mouth B ages</text>')
    lines.append(f'<text x="{bx2 + 78}" y="163" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{BRASS}">only +2 yr</text>')
    lines.append(f'<text x="{bx2}" y="{y_top - 9}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{BRASS}">2052</text>')
    lines.append(f'<text x="310" y="238" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">Accelerating Mouth B (or parking it by a</text>')
    lines.append(f'<text x="310" y="252" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">neutron star) desynchronizes the two mouths.</text>')

    # --- STAGE 3 DIAGRAM (x: 620..900) ---
    # Reunited mouths: Mouth A (2060) -> throat -> Mouth B (2052) -> Closed Timelike Curve!
    ax3, bx3 = 696, 824
    y_2060, y_2052, y_floor = 104, 154, 198

    # Causal Floor t >= t0 (2050) — Dinosaurs Safe!
    lines.append(f'<rect x="620" y="{y_floor}" width="280" height="22" fill="{LINEN}"/>')
    lines.append(f'<line x1="620" y1="{y_floor}" x2="900" y2="{y_floor}" stroke="{P5_CARMINE}" stroke-width="1.6"/>')
    lines.append(
        f'<text x="760" y="{y_floor + 14.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="0.8" fill="{P5_CARMINE}">'
        f'CAUSAL FLOOR t₀ = 2050  (NO ACCESS BEFORE CREATION)</text>'
    )

    # Vertical timeline pillars for A & B
    lines.append(f'<line x1="{ax3}" y1="{y_floor}" x2="{ax3}" y2="88" stroke="{RULE}" stroke-width="1.1"/>')
    lines.append(f'<line x1="{bx3}" y1="{y_floor}" x2="{bx3}" y2="88" stroke="{RULE}" stroke-width="1.1"/>')

    # Mouth A (2060) and Mouth B (2052)
    lines.append(f'<circle cx="{ax3}" cy="{y_2060}" r="14" fill="{LINEN}" stroke="{P6_VIOLET}" stroke-width="2"/>')
    lines.append(f'<text x="{ax3}" y="{y_2060 + 3.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{INK}">2060</text>')
    lines.append(f'<text x="{ax3 - 20}" y="{y_2060 + 3}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P6_VIOLET}">ENTER A</text>')

    lines.append(f'<circle cx="{bx3}" cy="{y_2052}" r="14" fill="{LINEN}" stroke="{P4_TEAL}" stroke-width="2"/>')
    lines.append(f'<text x="{bx3}" y="{y_2052 + 3.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{INK}">2052</text>')
    lines.append(f'<text x="{bx3 + 20}" y="{y_2052 + 3}" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P4_TEAL}">EXIT B</text>')

    # Diagonal throat arrow from A(2060) back down to B(2052)
    lines.append(f'<line x1="{ax3 + 14}" y1="{y_2060 + 6}" x2="{bx3 - 18}" y2="{y_2052 - 7}" stroke="{P6_VIOLET}" stroke-width="2.2"/>')
    lines.append(f'<polygon points="{bx3 - 13},{y_2052 - 5} {bx3 - 22},{y_2052 - 11.5} {bx3 - 20},{y_2052 - 2.5}" fill="{P6_VIOLET}"/>')
    lines.append(f'<text x="774" y="116" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.1" font-weight="700" fill="{P6_VIOLET}">−8 yr jump</text>')

    # Forward return arc in ordinary space from B(2052) back up to A(2060) forming CTC loop
    lines.append(
        f'<path d="M {bx3 - 8},{y_2052 + 12} Q 760,188 {ax3 + 4},{y_2060 + 18}" fill="none" stroke="{P4_TEAL}" stroke-width="1.4" stroke-dasharray="3 2"/>'
    )
    lines.append(f'<text x="760" y="185" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.7" font-weight="600" fill="{P4_TEAL}">Closed Timelike Curve (CTC)</text>')

    lines.append(f'<text x="620" y="238" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">Travelers can revisit 2052, yet never reach</text>')
    lines.append(f'<text x="620" y="252" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">earlier than t₀ (dinosaurs stay out of reach).</text>')

    lines.append("</svg>")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 9. Ch. 20 — Three Scientific Verdicts on Backward Time Travel (900 x 270)
# ---------------------------------------------------------------------------

def build_ch20_paradox_matrix() -> str:
    W, H = 900, 270
    lines = [svg_open(W, H, "Three scientific verdicts on backward time travel: Novikov Self-Consistency, Deutsch Quantum CTCs, and Hawking Chronology Protection")]
    figure_header(
        lines,
        W,
        "FIGURE 20.1  •  THREE SCIENTIFIC VERDICTS ON CLOSED TIMELIKE CURVES & CAUSAL PARADOXES",
        "",
        accent=P6_VIOLET,
    )

    cols = [
        (0, 282, "VERDICT I  •  1980s", "Novikov Self-Consistency", P4_TEAL),
        (309, 282, "VERDICT II  •  1991", "Deutsch Quantum CTCs", P6_VIOLET),
        (618, 282, "VERDICT III  •  1992", "Hawking Chronology Protection", P5_CARMINE),
    ]
    for cx, cw, kicker, title, col in cols:
        lines.append(f'<line x1="{cx}" y1="40" x2="{cx + cw}" y2="40" stroke="{col}" stroke-width="2.2"/>')
        lines.append(f'<text x="{cx}" y="56" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" letter-spacing="1.0" fill="{col}">{esc(kicker)}</text>')
        lines.append(f'<text x="{cx}" y="73" font-family="{FONT_DISPLAY}" font-size="15.0" fill="{INK}">{esc(title)}</text>')

    lines.append(f'<line x1="295.5" y1="40" x2="295.5" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')
    lines.append(f'<line x1="604.5" y1="40" x2="604.5" y2="{H - 8}" stroke="{RULE}" stroke-width="0.75"/>')

    # --- COL 1: Novikov Self-Hitting Billiard Ball (x: 0..282, y: 84..210) ---
    lines.append(f'<rect x="0" y="84" width="282" height="120" fill="{LINEN}" opacity="0.45"/>')
    # Two wormhole mouths A (right) and B (left-top)
    ma_x, ma_y = 228, 126
    mb_x, mb_y = 92, 108
    lines.append(f'<circle cx="{ma_x}" cy="{ma_y}" r="14" fill="{PAPER}" stroke="{P4_TEAL}" stroke-width="1.8"/>')
    lines.append(f'<text x="{ma_x}" y="{ma_y + 3}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{P4_TEAL}">A</text>')
    lines.append(f'<circle cx="{mb_x}" cy="{mb_y}" r="14" fill="{PAPER}" stroke="{P4_TEAL}" stroke-width="1.8"/>')
    lines.append(f'<text x="{mb_x}" y="{mb_y + 3}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="600" fill="{P4_TEAL}">B</text>')

    # Incoming young ball (bottom-left) -> collision point (140, 152) -> deflected INTO Mouth A!
    col_x, col_y = 140, 152
    lines.append(f'<line x1="24" y1="184" x2="{col_x}" y2="{col_y}" stroke="{INK}" stroke-width="1.8"/>')
    lines.append(f'<line x1="{col_x}" y1="{col_y}" x2="{ma_x - 16}" y2="{ma_y + 5}" stroke="{P4_TEAL}" stroke-width="2.0"/>')
    lines.append(f'<polygon points="{ma_x - 14},{ma_y + 4} {ma_x - 23},{ma_y + 3} {ma_x - 20},{ma_y + 10}" fill="{P4_TEAL}"/>')

    # Older ball exits Mouth B earlier -> glancing strike at (140, 152) -> rolls away bottom-right
    lines.append(f'<line x1="{mb_x + 12}" y1="{mb_y + 10}" x2="{col_x}" y2="{col_y}" stroke="{BRASS}" stroke-width="2.0" stroke-dasharray="4 2"/>')
    lines.append(f'<line x1="{col_x}" y1="{col_y}" x2="220" y2="188" stroke="{BRASS}" stroke-width="1.6" stroke-dasharray="4 2"/>')

    # Glancing strike marker
    lines.append(f'<circle cx="{col_x}" cy="{col_y}" r="5.5" fill="{PAPER}" stroke="{P4_TEAL}" stroke-width="2"/>')
    lines.append(f'<text x="24" y="197" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Younger ball</text>')
    lines.append(f'<text x="108" y="142" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P4_TEAL}">Glancing nudge</text>')
    lines.append(f'<text x="156" y="101" font-family="{FONT_SANS}" font-size="7.7" fill="{BRASS}">Older self exits B</text>')

    lines.append(f'<text x="0" y="224" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P4_TEAL}">Single self-consistent timeline:</text>')
    lines.append(f'<text x="0" y="238" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">Only non-contradictory loops have nonzero</text>')
    lines.append(f'<text x="0" y="252" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">probability; paradoxes cannot occur.</text>')

    # --- COL 2: Deutsch Quantum CTCs / Many-Worlds Branching (x: 309..591) ---
    lines.append(f'<rect x="309" y="84" width="282" height="120" fill="{LINEN}" opacity="0.45"/>')
    # Branch 1 (upper horizontal line): original past -> traveler leaves at x=520
    b1_y, b2_y = 114, 174
    lines.append(f'<line x1="326" y1="{b1_y}" x2="574" y2="{b1_y}" stroke="{P2_INDIGO}" stroke-width="2.0"/>')
    lines.append(f'<text x="328" y="{b1_y - 8}" font-family="{FONT_SANS}" font-size="8.1" font-weight="700" fill="{P2_INDIGO}">BRANCH 1 (Original History)</text>')
    # Branch 2 (lower horizontal line): parallel branch spawned at arrival x=392
    lines.append(f'<line x1="392" y1="{b2_y}" x2="574" y2="{b2_y}" stroke="{P6_VIOLET}" stroke-width="2.2"/>')
    lines.append(f'<path d="M 358,{b1_y} Q 375,{b2_y} 392,{b2_y}" fill="none" stroke="{P6_VIOLET}" stroke-width="1.6" stroke-dasharray="3 2"/>')
    lines.append(f'<text x="412" y="{b2_y + 16}" font-family="{FONT_SANS}" font-size="8.1" font-weight="700" fill="{P6_VIOLET}">BRANCH 2 (Altered Reality)</text>')

    # Backward CTC jump from Branch 1 (x=526) to Branch 2 (x=396)
    lines.append(
        f'<path d="M 526,{b1_y} C 526,154 426,136 398,{b2_y - 4}" fill="none" stroke="{BRASS}" stroke-width="2.0"/>'
    )
    lines.append(f'<polygon points="395,{b2_y - 1} 404,{b2_y - 3} 399,{b2_y - 10}" fill="{BRASS}"/>')
    lines.append(f'<circle cx="526" cy="{b1_y}" r="4.2" fill="{PAPER}" stroke="{P2_INDIGO}" stroke-width="2"/>')
    lines.append(f'<circle cx="394" cy="{b2_y}" r="4.2" fill="{PAPER}" stroke="{P6_VIOLET}" stroke-width="2"/>')
    lines.append(f'<text x="498" y="159" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.9" font-weight="700" fill="{BRASS}">CTC jump</text>')
    lines.append(f'<text x="534" y="{b1_y - 8}" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Departs</text>')

    lines.append(f'<text x="309" y="224" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P6_VIOLET}">Quantum multiverse resolution:</text>')
    lines.append(f'<text x="309" y="238" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">Exiting into an orthogonal quantum branch</text>')
    lines.append(f'<text x="309" y="252" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">preserves birth in Branch 1 without clash.</text>')

    # --- COL 3: Hawking Chronology Protection / Vacuum Feedback (x: 618..900) ---
    lines.append(f'<rect x="618" y="84" width="282" height="120" fill="{LINEN}" opacity="0.45"/>')
    # Cauchy horizon vertical crimson bar + exponential feedback spike
    hx = 788
    lines.append(f'<line x1="{hx}" y1="90" x2="{hx}" y2="196" stroke="{P5_CARMINE}" stroke-width="1.8" stroke-dasharray="4 2"/>')
    lines.append(f'<text x="{hx + 6}" y="102" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="{P5_CARMINE}">CAUCHY</text>')
    lines.append(f'<text x="{hx + 6}" y="113" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="{P5_CARMINE}">HORIZON</text>')

    # Circulating vacuum photon loops intensifying rightward into Cauchy horizon
    for k, (rx_c, rad_x, rad_y, op) in enumerate([(666, 22, 18, 0.45), (710, 26, 24, 0.72), (754, 24, 30, 1.0)]):
        lines.append(
            f'<ellipse cx="{rx_c}" cy="148" rx="{rad_x}" ry="{rad_y}" fill="none" stroke="{P5_CARMINE}" stroke-width="{1.1 + k * 0.55:.1f}" opacity="{op}"/>'
        )
    # Energy density explosion curve rising sharply toward hx
    spts = []
    for i in range(40):
        u = i / 39.0
        px = 634 + u * (hx - 638)
        amp = 86.0 * (u ** 4.2)
        py = 192 - amp
        spts.append(f"{px:.1f},{py:.1f}")
    lines.append(f'<polyline points="{" ".join(spts)}" fill="none" stroke="{P5_CARMINE}" stroke-width="2.4"/>')
    lines.append(f'<circle cx="{hx - 4}" cy="106" r="4.5" fill="{P5_CARMINE}"/>')

    lines.append(f'<text x="634" y="104" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P5_CARMINE}">Vacuum stress → ∞</text>')
    lines.append(f'<text x="634" y="116" font-family="{FONT_SANS}" font-size="7.7" fill="{INK_SOFT}">Virtual photons pile up</text>')
    lines.append(f'<text x="{hx + 6}" y="168" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{INK}">Throat</text>')
    lines.append(f'<text x="{hx + 6}" y="180" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{INK}">vaporized</text>')

    lines.append(f'<text x="618" y="224" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P5_CARMINE}">Quantum back-reaction veto:</text>')
    lines.append(f'<text x="618" y="238" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">Diverging vacuum fluctuations destroy any</text>')
    lines.append(f'<text x="618" y="252" font-family="{FONT_SANS}" font-size="8.3" fill="{INK_SOFT}">nascent CTC, keeping history safe.</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    generators = {
        "p5_ladder_locator.svg": build_p5_ladder_locator,
        "ch15_boltzmann_entropy.svg": build_ch15_boltzmann_entropy,
        "ch16_seven_arrows_atlas.svg": build_ch16_seven_arrows_atlas,
        "ch17_quantum_arrows_pw.svg": build_ch17_quantum_arrows_pw,
        "p6_ladder_locator.svg": build_p6_ladder_locator,
        "ch18_twin_paradox_1g.svg": build_ch18_twin_paradox_1g,
        "ch19_wormhole_callouts.svg": build_ch19_wormhole_callouts,
        "ch19_wormhole_desync.svg": build_ch19_wormhole_desync,
        "ch20_paradox_matrix.svg": build_ch20_paradox_matrix,
    }
    for fname, fn in generators.items():
        write_svg(fname, fn())


if __name__ == "__main__":
    main()
