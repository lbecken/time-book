#!/usr/bin/env python3
"""Generate museum-grade, borderless Tufte/DK vector SVG diagrams for Part IV
(The Fourth Dimension — Chapters 12, 13 & 14) of 'The Unstoppable River'.

Strict Chromium/Skia PDF Publishing Compliance:
  - ZERO stroke="..." or paint-order="stroke" on <text> elements (0 /Type3 fonts!).
  - 100% native glyph safety across static EBGaramond12 / IBMPlexSans / IBMPlexMono
    (use FONT_SANS for Greek/math symbols Δ, γ, τ, √, ≈; use <tspan dy="..."> for
    negative superscripts and alphabetic subscripts like r_s).
  - Transparent backgrounds floating cleanly on archival cotton (#FBF9F4).
  - Sharp architectural 0px corners (zero rounded cards, zero drop shadows).
"""

from __future__ import annotations

import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diagrams_lib import (  # noqa: E402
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
    P4_TEAL,
    P5_CARMINE,
    PAPER,
    RULE,
    RULE_FAINT,
    SLATE_BLUE,
    esc,
    figure_header,
    svg_open,
    write_svg,
)

TEAL_DEEP = "#0D3D3C"
TEAL_TINT = "#E6F0EF"
INDIGO_TINT = "#E9EEF7"
CARMINE_TINT = "#F6E8EA"
BRASS_TINT = "#F5EFE1"


def build_p4_ladder_locator_svg() -> str:
    """Part IV Opener footer: 152-order cosmic time locator bar with Relativistic Teal span."""
    W, H = 820, 68
    lines = [
        svg_open(
            W,
            H,
            "Part IV span across the 152-order cosmic ladder of time, from muon microseconds to galactic simultaneity",
        )
    ]
    bx, bw, by = 6, W - 12, 27
    lines.append(
        f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="1.4"/>'
    )

    def sx(exp_sec: float) -> float:
        return bx + ((exp_sec - (-44.0)) / (108.0 - (-44.0))) * bw

    # Part IV spans ~10^-6 s (muons / GPS µs) up to ~10^14 s (2.5 Mly Andromeda & solar core)
    x_lo, x_hi = sx(-6.0), sx(14.0)
    lines.append(
        f'<rect x="{x_lo:.1f}" y="{by - 4}" width="{x_hi - x_lo:.1f}" height="8" fill="{P4_TEAL}"/>'
    )
    # Subtle brass tick at 10^-6 s and 10^8 s (2.5 yr Earth core)
    lines.append(
        f'<rect x="{x_lo:.1f}" y="{by - 4}" width="3.5" height="8" fill="{BRASS}"/>'
    )
    lines.append(
        f'<rect x="{x_hi - 3.5:.1f}" y="{by - 4}" width="3.5" height="8" fill="{BRASS}"/>'
    )

    ticks = [
        (-44, '10<tspan dy="-3.2" font-size="6.4">−44</tspan><tspan dy="3.2"> s</tspan>', "Planck time", "start", 0),
        (-18, '10<tspan dy="-3.2" font-size="6.4">−18</tspan><tspan dy="3.2"> s</tspan>', "Attosecond", "middle", 0),
        (0, "1 s", "Heartbeat", "middle", -14),
        (9.4, "80 yr", "Human life", "end", -3),
        (17.64, "13.8 Gyr", "Age of universe", "start", 3),
        (107.5, '10<tspan dy="-3.2" font-size="6.4">100</tspan><tspan dy="3.2"> yr</tspan>', "Black Hole Era", "end", 0),
    ]
    for exp, top_svg, bot_lbl, anch, dx in ticks:
        tx = sx(exp)
        lines.append(
            f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INK}" stroke-width="1.0"/>'
        )
        lines.append(
            f'<text x="{tx + dx:.1f}" y="{by - 11}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.4" font-weight="500" fill="{INK}">{top_svg}</text>'
        )
        lines.append(
            f'<text x="{tx + dx:.1f}" y="{by + 20}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">{bot_lbl}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch12_lightclock_lorentz_svg() -> str:
    """Ch 12.1: Einstein's Stationary vs. Moving Light Clock (left) & Lorentz factor curve γ(v) (right)."""
    W, H = 900, 268
    lines = [
        svg_open(
            W,
            H,
            "Einstein's stationary versus moving light clock geometric proof of time dilation paired with the Lorentz factor curve",
        )
    ]
    figure_header(
        lines,
        W,
        "FIGURE 12.1  •  EINSTEIN’S LIGHT CLOCK GEOMETRY & THE LORENTZ FACTOR γ(v)",
        accent=P4_TEAL,
    )

    # ================= LEFT PANEL A: LIGHT CLOCK GEOMETRY (x: 0..448) =================
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'A. Why a moving photon clock must tick slower</text>'
    )

    my_top, my_bot = 82, 198  # mirror separation L = 116 px
    mw = 56

    # --- A1: Stationary Clock (x center = 56) ---
    sx0 = 56
    lines.append(
        f'<text x="{sx0}" y="62" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" letter-spacing="0.8" fill="{P4_TEAL}">REST FRAME (v = 0)</text>'
    )
    # Mirrors (crisp sharp bars)
    lines.append(f'<rect x="{sx0 - mw/2:.1f}" y="{my_top - 5}" width="{mw}" height="5" fill="{INK}"/>')
    lines.append(f'<rect x="{sx0 - mw/2:.1f}" y="{my_bot}" width="{mw}" height="5" fill="{INK}"/>')
    # Vertical photon beam up and down
    lines.append(
        f'<line x1="{sx0 - 5}" y1="{my_bot - 1}" x2="{sx0 - 5}" y2="{my_top + 4}" stroke="{BRASS}" stroke-width="2.1"/>'
    )
    lines.append(
        f'<polygon points="{sx0 - 5},{my_top + 1} {sx0 - 8.5},{my_top + 9} {sx0 - 1.5},{my_top + 9}" fill="{BRASS}"/>'
    )
    lines.append(
        f'<line x1="{sx0 + 5}" y1="{my_top + 1}" x2="{sx0 + 5}" y2="{my_bot - 4}" stroke="{BRASS}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    )
    lines.append(
        f'<polygon points="{sx0 + 5},{my_bot - 1} {sx0 + 1.5},{my_bot - 9} {sx0 + 8.5},{my_bot - 9}" fill="{BRASS}"/>'
    )
    # Photon dot
    lines.append(f'<circle cx="{sx0 - 5}" cy="{(my_top + my_bot)/2:.1f}" r="4.2" fill="{BRASS}" stroke="{PAPER}" stroke-width="1.5"/>')
    # Height dimension L
    lines.append(f'<line x1="{sx0 - 38}" y1="{my_top}" x2="{sx0 - 38}" y2="{my_bot}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{sx0 - 42}" y1="{my_top}" x2="{sx0 - 34}" y2="{my_top}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{sx0 - 42}" y1="{my_bot}" x2="{sx0 - 34}" y2="{my_bot}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(
        f'<text x="{sx0 - 44}" y="{(my_top + my_bot)/2 + 4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10" font-style="italic" font-weight="600" fill="{INK}">L</text>'
    )
    # Bottom formula
    lines.append(
        f'<text x="{sx0}" y="{my_bot + 23}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.2" font-weight="600" fill="{INK}">Proper tick Δτ = 2L / c</text>'
    )
    lines.append(
        f'<text x="{sx0}" y="{my_bot + 36}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">Shortest vertical path</text>'
    )

    # Thin internal separator
    lines.append(f'<line x1="126" y1="54" x2="126" y2="236" stroke="{RULE_FAINT}" stroke-width="0.9"/>')

    # --- A2: Moving Clock (3 instants: x = 180, 290, 400) ---
    mx1, mx2, mx3 = 180, 290, 400
    lines.append(
        f'<text x="{mx2}" y="62" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" letter-spacing="0.8" fill="{P5_CARMINE}">MOVING CLOCK (VELOCITY v →)</text>'
    )
    # Velocity arrow along top
    lines.append(f'<line x1="{mx1 - 12}" y1="71" x2="{mx3 + 12}" y2="71" stroke="{P5_CARMINE}" stroke-width="1.1"/>')
    lines.append(f'<polygon points="{mx3 + 16},71 {mx3 + 9},67.5 {mx3 + 9},74.5" fill="{P5_CARMINE}"/>')

    # Shaded Pythagorean right triangle (mx1, my_bot) -> (mx2, my_top) -> (mx2, my_bot)
    lines.append(
        f'<polygon points="{mx1},{my_bot} {mx2},{my_top} {mx2},{my_bot}" fill="{TEAL_TINT}" opacity="0.85"/>'
    )
    # Right-angle marker at (mx2, my_bot)
    lines.append(
        f'<polyline points="{mx2 - 10},{my_bot} {mx2 - 10},{my_bot - 10} {mx2},{my_bot - 10}" fill="none" stroke="{P4_TEAL}" stroke-width="1"/>'
    )

    # Mirror pairs at t=0, t=Δt/2, t=Δt
    for idx, (cx, op, lbl) in enumerate([(mx1, 0.45, "t = 0"), (mx2, 0.95, "t = Δt/2"), (mx3, 0.45, "t = Δt")]):
        mw_m = 46
        lines.append(f'<rect x="{cx - mw_m/2:.1f}" y="{my_top - 5}" width="{mw_m}" height="4.5" fill="{INK}" opacity="{op}"/>')
        lines.append(f'<rect x="{cx - mw_m/2:.1f}" y="{my_bot}" width="{mw_m}" height="4.5" fill="{INK}" opacity="{op}"/>')
        lines.append(
            f'<text x="{cx}" y="{my_bot + 17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">{lbl}</text>'
        )

    # Vertical dashed height L at mx2
    lines.append(
        f'<line x1="{mx2}" y1="{my_top}" x2="{mx2}" y2="{my_bot}" stroke="{P4_TEAL}" stroke-width="1.2" stroke-dasharray="3 2.5"/>'
    )
    lines.append(
        f'<text x="{mx2 + 6}" y="{(my_top + my_bot)/2 + 4:.1f}" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="{P4_TEAL}">L</text>'
    )

    # Horizontal base v·Δt/2 along bottom
    lines.append(f'<line x1="{mx1}" y1="{my_bot - 1}" x2="{mx2}" y2="{my_bot - 1}" stroke="{P5_CARMINE}" stroke-width="2.0"/>')
    lines.append(
        f'<text x="{(mx1 + mx2)/2:.1f}" y="{my_bot - 6}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{P5_CARMINE}">v·Δt / 2</text>'
    )

    # Diagonal sawtooth photon path (hypotenuse = c·Δt/2)
    lines.append(f'<line x1="{mx1}" y1="{my_bot}" x2="{mx2}" y2="{my_top}" stroke="{BRASS}" stroke-width="2.4"/>')
    lines.append(f'<line x1="{mx2}" y1="{my_top}" x2="{mx3}" y2="{my_bot}" stroke="{BRASS}" stroke-width="2.0" stroke-dasharray="5 3"/>')
    # Photon marker on rising diagonal
    px_m, py_m = (mx1 + mx2) / 2, (my_bot + my_top) / 2
    lines.append(f'<circle cx="{px_m:.1f}" cy="{py_m:.1f}" r="4.4" fill="{BRASS}" stroke="{PAPER}" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{mx2}" cy="{my_top}" r="3.4" fill="{P4_TEAL}"/>')

    # Hypotenuse label cleanly offset above-left of diagonal
    lines.append(
        f'<text x="{px_m - 12:.1f}" y="{py_m - 10:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.2" font-weight="700" fill="{BRASS}">c·Δt / 2</text>'
    )
    lines.append(
        f'<text x="{(mx2 + mx3)/2 + 10:.1f}" y="{py_m - 4:.1f}" text-anchor="start" font-family="{FONT_SANS}" font-size="8.3" fill="{MUTED}">Longer path</text>'
    )
    lines.append(
        f'<text x="{(mx2 + mx3)/2 + 10:.1f}" y="{py_m + 7:.1f}" text-anchor="start" font-family="{FONT_SANS}" font-size="8.3" fill="{MUTED}">at same speed c</text>'
    )

    # Bottom deduction summary
    lines.append(
        f'<text x="{mx2}" y="{my_bot + 36}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.0" font-weight="600" fill="{INK}">'
        f'Pythagoras → Δt = Δτ / √(1 − v²/c²) = γ·Δτ</text>'
    )

    # ================= VERTICAL DIVIDER =================
    lines.append(f'<line x1="454" y1="30" x2="454" y2="{H - 8}" stroke="{RULE}" stroke-width="0.8"/>')

    # ================= RIGHT PANEL B: LORENTZ FACTOR CURVE γ(v) (x: 478..900) =================
    rx = 478
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'B. How time dilation climbs steeply near the speed of light</text>'
    )

    gx, gy, gw, gh = 516, 62, 366, 152

    def vx(beta: float) -> float:
        return gx + beta * gw

    def gy_val(gamma: float) -> float:
        # y maps gamma in [1, 11.5]
        return gy + gh - ((gamma - 1.0) / 10.5) * gh

    # Subtle horizontal gridlines
    for g_tick in [1, 2, 4, 6, 8, 10]:
        yy = gy_val(float(g_tick))
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')
        lines.append(f'<text x="{gx - 8}" y="{yy + 3.2:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{g_tick}×</text>')

    # L-axes
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.05"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.05"/>')

    # Vertical ticks on x-axis
    for b_tick, lbl in [(0.0, "0"), (0.2, "0.2c"), (0.4, "0.4c"), (0.6, "0.6c"), (0.8, "0.8c"), (1.0, "1.0c")]:
        xx = vx(b_tick)
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 4.5}" stroke="{INK}" stroke-width="0.9"/>')
        col = P5_CARMINE if b_tick == 1.0 else MUTED
        lines.append(
            f'<text x="{xx:.1f}" y="{gy + gh + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="{600 if b_tick == 1.0 else 400}" fill="{col}">{lbl}</text>'
        )
    lines.append(
        f'<text x="{gx + gw/2:.1f}" y="{gy + gh + 32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{MUTED}">Relative velocity as fraction of light speed (v / c)</text>'
    )
    lines.append(
        f'<text x="{gx - 32}" y="{gy + gh/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{MUTED}" transform="rotate(-90 {gx - 32} {gy + gh/2:.1f})">Lorentz factor γ</text>'
    )

    # Vertical asymptote at v = c
    xc = vx(1.0)
    lines.append(f'<line x1="{xc:.1f}" y1="{gy}" x2="{xc:.1f}" y2="{gy + gh}" stroke="{P5_CARMINE}" stroke-width="1.1" stroke-dasharray="4 3"/>')
    lines.append(
        f'<text x="{xc - 8:.1f}" y="{gy + 7}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P5_CARMINE}">v → c (γ → ∞)</text>'
    )

    # Exact Lorentz curve γ(β) = 1 / sqrt(1 - β²) up to β = 0.996 (γ ≈ 11.2)
    pts = []
    betas = [i * 0.01 for i in range(0, 96)] + [0.96 + i * 0.002 for i in range(1, 19)]
    for b in betas:
        g = 1.0 / math.sqrt(1.0 - b * b)
        if g <= 11.5:
            pts.append(f"{vx(b):.1f},{gy_val(g):.1f}")
    lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{P4_TEAL}" stroke-width="2.4"/>')

    # Shaded area under curve subtly
    poly_pts = [f"{vx(0):.1f},{gy + gh:.1f}"] + pts + [f"{vx(0.996):.1f},{gy + gh:.1f}"]
    lines.append(f'<polygon points="{" ".join(poly_pts)}" fill="{P4_TEAL}" opacity="0.07"/>')

    # Highlighted benchmark points (zero overlap: leader terminates cleanly before text)
    benchmarks = [
        (0.05, 1.001, P2_INDIGO, "Everyday jets & rockets", "γ ≈ 1.000000000001", 16, -28, "start", 0),
        (0.50, 1.155, P4_TEAL, "0.50c → γ = 1.15×", "Modest 15% dilation", -8, -42, "middle", 14),
        (0.866, 2.000, BRASS, "0.866c → γ = 2.0×", "Clock ticks half speed", -24, -56, "end", 0),
        (0.995, 10.01, P5_CARMINE, "0.995c → γ = 10×", "Cosmic-ray muons reach sea level", -22, 16, "end", 0),
    ]
    for b, g, col, l1, l2, dx, dy, anch, stop_dy in benchmarks:
        px, py = vx(b), gy_val(g)
        lx, ly = px + dx, py + dy
        lines.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{lx:.1f}" y2="{ly + stop_dy:.1f}" stroke="{col}" stroke-width="0.9"/>')
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.0" fill="{PAPER}" stroke="{col}" stroke-width="2.1"/>')
        tx = lx + (4 if anch == "start" else (-4 if anch == "end" else 0))
        lines.append(f'<text x="{tx:.1f}" y="{ly - 2:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{col}">{esc(l1)}</text>')
        lines.append(f'<text x="{tx:.1f}" y="{ly + 9:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">{esc(l2)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch13_minkowski_andromeda_svg() -> str:
    """Ch 13.2: Minkowski Light Cone (left) & Roger Penrose's Andromeda Paradox (right)."""
    W, H = 900, 275
    lines = [
        svg_open(
            W,
            H,
            "Minkowski spacetime light cones showing causal past, causal future, and elsewhere alongside Roger Penrose's Andromeda Paradox",
        )
    ]
    figure_header(
        lines,
        W,
        "FIGURE 13.1  •  MINKOWSKI LIGHT CONES & ROGER PENROSE’S ANDROMEDA PARADOX",
        accent=P4_TEAL,
    )

    # ================= LEFT PANEL A: MINKOWSKI LIGHT CONES (x: 0..400) =================
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'A. Causal geometry of every spacetime event</text>'
    )

    ox, oy = 198, 152
    cone_h = 92  # 45° cones: width = cone_h on each side

    # Light-cone fills
    lines.append(
        f'<polygon points="{ox},{oy} {ox - cone_h},{oy - cone_h} {ox + cone_h},{oy - cone_h}" fill="{TEAL_TINT}" opacity="0.9"/>'
    )
    lines.append(
        f'<polygon points="{ox},{oy} {ox - cone_h},{oy + cone_h} {ox + cone_h},{oy + cone_h}" fill="{INDIGO_TINT}" opacity="0.9"/>'
    )

    # Axes: Space x and Time ct
    lines.append(f'<line x1="22" y1="{oy}" x2="374" y2="{oy}" stroke="{INK}" stroke-width="1.0"/>')
    lines.append(f'<polygon points="378,{oy} 371,{oy - 3.5} 371,{oy + 3.5}" fill="{INK}"/>')
    lines.append(f'<line x1="{ox}" y1="{oy + cone_h + 12}" x2="{ox}" y2="{oy - cone_h - 10}" stroke="{INK}" stroke-width="1.0"/>')
    lines.append(f'<polygon points="{ox},{oy - cone_h - 14} {ox - 3.5},{oy - cone_h - 7} {ox + 3.5},{oy - cone_h - 7}" fill="{INK}"/>')

    lines.append(f'<text x="{ox + 7}" y="{oy - cone_h - 4}" font-family="{FONT_SANS}" font-size="9.0" font-weight="700" fill="{INK}">Time (ct)</text>')
    lines.append(f'<text x="374" y="{oy - 7}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{INK}">Space (x)</text>')

    # 45° Null light rays (golden brass)
    lines.append(f'<line x1="{ox - cone_h}" y1="{oy + cone_h}" x2="{ox + cone_h}" y2="{oy - cone_h}" stroke="{BRASS}" stroke-width="2.0"/>')
    lines.append(f'<line x1="{ox - cone_h}" y1="{oy - cone_h}" x2="{ox + cone_h}" y2="{oy + cone_h}" stroke="{BRASS}" stroke-width="2.0"/>')

    # Curved timelike worldline strictly inside cones (v < c)
    lines.append(
        f'<path d="M {ox - 28},{oy + cone_h - 2} C {ox - 16},{oy + 46} {ox - 5},{oy + 18} {ox},{oy} '
        f'C {ox + 10},{oy - 28} {ox + 34},{oy - 58} {ox + 50},{oy - cone_h + 4}" '
        f'fill="none" stroke="{P5_CARMINE}" stroke-width="2.1"/>'
    )
    # Clean callout leader from upper worldline to right margin outside light cone
    lines.append(
        f'<polyline points="{ox + 44},{oy - 72} {ox + 96},{oy - 72}" fill="none" stroke="{P5_CARMINE}" stroke-width="0.9"/>'
    )
    lines.append(f'<circle cx="{ox + 44}" cy="{oy - 72}" r="2.8" fill="{P5_CARMINE}"/>')
    lines.append(
        f'<text x="{ox + 100}" y="{oy - 69}" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P5_CARMINE}">Worldline (v &lt; c)</text>'
    )

    # Region labels with clean cone-tinted backing strips so vertical axis / worldline never strike through letters
    lines.append(f'<rect x="{ox - 46}" y="{oy - 65}" width="92" height="27" fill="{TEAL_TINT}" opacity="0.92"/>')
    lines.append(
        f'<text x="{ox}" y="{oy - 54}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" letter-spacing="0.6" fill="{P4_TEAL}">CAUSAL FUTURE</text>'
    )
    lines.append(
        f'<text x="{ox}" y="{oy - 42}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.7" fill="{INK_SOFT}">Events you can reach</text>'
    )
    lines.append(f'<rect x="{ox - 48}" y="{oy + 45}" width="96" height="27" fill="{INDIGO_TINT}" opacity="0.92"/>')
    lines.append(
        f'<text x="{ox}" y="{oy + 56}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" letter-spacing="0.6" fill="{P2_INDIGO}">CAUSAL PAST</text>'
    )
    lines.append(
        f'<text x="{ox}" y="{oy + 68}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.7" fill="{INK_SOFT}">Signals able to reach you</text>'
    )

    # Elsewhere labels left & right
    lines.append(
        f'<text x="64" y="{oy - 14}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="0.8" fill="{MUTED}">ELSEWHERE</text>'
    )
    lines.append(
        f'<text x="64" y="{oy - 3}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Spacelike (ds² &gt; 0)</text>'
    )
    lines.append(
        f'<text x="334" y="{oy + 15}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="0.8" fill="{MUTED}">ELSEWHERE</text>'
    )
    lines.append(
        f'<text x="334" y="{oy + 26}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">No signal can link</text>'
    )

    # 45 deg light cone label
    lines.append(
        f'<text x="{ox - cone_h - 4}" y="{oy - cone_h + 12}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{BRASS}">Light ray</text>'
    )
    lines.append(
        f'<text x="{ox - cone_h - 4}" y="{oy - cone_h + 22}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{BRASS}">ds² = 0</text>'
    )

    # Origin vertex "HERE & NOW"
    lines.append(f'<circle cx="{ox}" cy="{oy}" r="5.0" fill="{BRASS}" stroke="{PAPER}" stroke-width="1.8"/>')
    lines.append(f'<rect x="{ox - 34}" y="{oy + 9}" width="68" height="13" fill="{PAPER}" opacity="0.92"/>')
    lines.append(
        f'<text x="{ox}" y="{oy + 19}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="0.6" fill="{INK}">HERE &amp; NOW</text>'
    )

    # ================= VERTICAL DIVIDER =================
    lines.append(f'<line x1="406" y1="30" x2="406" y2="{H - 8}" stroke="{RULE}" stroke-width="0.8"/>')

    # ================= RIGHT PANEL B: ANDROMEDA PARADOX (x: 428..900) =================
    rx = 428
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'B. Two passing walkers disagree by days across 2.5 million light-years</text>'
    )

    ex = 486   # Earth worldline x
    ax = 772   # Andromeda worldline x
    y_bot, y_top = 238, 66
    y_now = 188  # Crossing event on Earth
    y_and_a = 188  # Walker A (stationary/away) simultaneity at Andromeda
    y_and_b = 114  # Walker B (walking toward Andromeda) tilted simultaneity at Andromeda

    # Distance bridge bar at bottom
    lines.append(f'<line x1="{ex}" y1="{y_bot + 10}" x2="{ax}" y2="{y_bot + 10}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{ex}" y1="{y_bot + 6}" x2="{ex}" y2="{y_bot + 14}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{ax}" y1="{y_bot + 6}" x2="{ax}" y2="{y_bot + 14}" stroke="{MUTED}" stroke-width="0.9"/>')
    lines.append(f'<rect x="{(ex + ax)/2 - 78:.1f}" y="{y_bot + 3}" width="156" height="14" fill="{PAPER}"/>')
    lines.append(
        f'<text x="{(ex + ax)/2:.1f}" y="{y_bot + 13.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{INK}">d = 2.5 million light-years</text>'
    )

    # Earth vertical worldline & Andromeda vertical worldline
    lines.append(f'<line x1="{ex}" y1="{y_bot}" x2="{ex}" y2="{y_top}" stroke="{P4_TEAL}" stroke-width="2.0"/>')
    lines.append(f'<polygon points="{ex},{y_top - 4} {ex - 3.5},{y_top + 3} {ex + 3.5},{y_top + 3}" fill="{P4_TEAL}"/>')
    lines.append(f'<text x="{ex}" y="{y_top - 9}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{P4_TEAL}">EARTH</text>')

    lines.append(f'<line x1="{ax}" y1="{y_bot}" x2="{ax}" y2="{y_top}" stroke="{P2_INDIGO}" stroke-width="2.0"/>')
    lines.append(f'<polygon points="{ax},{y_top - 4} {ax - 3.5},{y_top + 3} {ax + 3.5},{y_top + 3}" fill="{P2_INDIGO}"/>')
    lines.append(f'<text x="{ax}" y="{y_top - 9}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{P2_INDIGO}">ANDROMEDA GALAXY</text>')

    # Slightly tilted worldline of Walker B near Earth
    lines.append(f'<line x1="{ex - 10}" y1="{y_now + 38}" x2="{ex + 18}" y2="{y_now - 68}" stroke="{P5_CARMINE}" stroke-width="1.6" stroke-dasharray="4 2.5"/>')

    # Shaded wedge between Walker A's "Now" and Walker B's tilted "Now"
    lines.append(f'<polygon points="{ex},{y_now} {ax},{y_and_a} {ax},{y_and_b}" fill="{CARMINE_TINT}" opacity="0.68"/>')

    # Walker A horizontal plane of simultaneity
    lines.append(f'<line x1="{ex}" y1="{y_now}" x2="{ax}" y2="{y_and_a}" stroke="{P4_TEAL}" stroke-width="2.0"/>')
    lines.append(
        f'<text x="{(ex + ax)/2 - 8:.1f}" y="{y_now + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P4_TEAL}">Walker A’s “Now” (standing still)</text>'
    )

    # Walker B tilted plane of simultaneity
    lines.append(f'<line x1="{ex}" y1="{y_now}" x2="{ax}" y2="{y_and_b}" stroke="{P5_CARMINE}" stroke-width="2.2"/>')
    # Rotated inline label along tilted slice
    ang = math.degrees(math.atan2(y_and_b - y_now, ax - ex))
    mx_b, my_b = (ex + ax) / 2 - 6, (y_now + y_and_b) / 2 - 7
    lines.append(
        f'<text x="{mx_b:.1f}" y="{my_b:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P5_CARMINE}" transform="rotate({ang:.1f} {mx_b:.1f} {my_b:.1f})">Walker B’s “Now” (5 km/h toward Andromeda)</text>'
    )

    # Dashed light signal from Andromeda arriving 2.5 Myr later (upward-left ray)
    lines.append(f'<line x1="{ax}" y1="{y_and_b}" x2="{ax - 135}" y2="{y_top + 4}" stroke="{BRASS}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    lines.append(
        f'<text x="{ax - 140}" y="{y_top + 11}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{BRASS}">Light arrives on Earth</text>'
    )
    lines.append(
        f'<text x="{ax - 140}" y="{y_top + 21}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{BRASS}">2.5 million years later</text>'
    )

    # Crossing event dot on Earth
    lines.append(f'<circle cx="{ex}" cy="{y_now}" r="4.8" fill="{BRASS}" stroke="{PAPER}" stroke-width="1.6"/>')
    lines.append(f'<text x="{ex - 9}" y="{y_now - 3}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" fill="{INK}">Sidewalk</text>')
    lines.append(f'<text x="{ex - 9}" y="{y_now + 8}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.9" fill="{MUTED}">crossing</text>')

    # Two events on Andromeda worldline + vertical gap bracket
    lines.append(f'<circle cx="{ax}" cy="{y_and_a}" r="4.4" fill="{P4_TEAL}" stroke="{PAPER}" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{ax}" cy="{y_and_b}" r="4.4" fill="{P5_CARMINE}" stroke="{PAPER}" stroke-width="1.5"/>')

    # Right-side annotations at Andromeda
    lines.append(f'<text x="{ax + 10}" y="{y_and_a - 2}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P4_TEAL}">Monday</text>')
    lines.append(f'<text x="{ax + 10}" y="{y_and_a + 9}" font-family="{FONT_SANS}" font-size="7.8" fill="{INK_SOFT}">Council still debating</text>')

    lines.append(f'<text x="{ax + 10}" y="{y_and_b - 2}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P5_CARMINE}">Thursday</text>')
    lines.append(f'<text x="{ax + 10}" y="{y_and_b + 9}" font-family="{FONT_SANS}" font-size="7.8" fill="{INK_SOFT}">Fleet already launched</text>')

    # Gap bracket right between y_and_b and y_and_a
    bx_gap = ax + 12
    lines.append(f'<line x1="{bx_gap}" y1="{y_and_b + 16}" x2="{bx_gap}" y2="{y_and_a - 14}" stroke="{BRASS}" stroke-width="1.3"/>')
    lines.append(f'<text x="{bx_gap + 7}" y="{(y_and_b + y_and_a)/2 + 1:.1f}" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{BRASS}">Δt ≈ 3–5 days</text>')
    lines.append(f'<text x="{bx_gap + 7}" y="{(y_and_b + y_and_a)/2 + 12:.1f}" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">(Δt = v·d / c²)</text>')

    # Footnote on exaggeration
    lines.append(
        f'<text x="{rx}" y="{y_bot + 30}" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{MUTED}">'
        f'Tilt angle v/c exaggerated for clarity; neither walker can observe or alter Andromeda’s choice until its light arrives 2.5 Myr later.</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


def _draw_iso_slab(
    lines: list[str],
    x: float,
    y: float,
    w: float,
    h: float,
    dx: float,
    dy: float,
    fill: str,
    stroke: str,
    stroke_w: float = 1.0,
    opacity: float = 0.85,
    dash: str = "",
) -> None:
    """Draw a clean isometric parallelogram slice representing one 3D spatial instant."""
    pts = f"{x:.1f},{y:.1f} {x + dx:.1f},{y - dy:.1f} {x + dx:.1f},{y - dy + h:.1f} {x:.1f},{y + h:.1f}"
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    lines.append(
        f'<polygon points="{pts}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{stroke_w}"{dash_attr}/>'
    )


def build_ch13_block_models_svg() -> str:
    """Ch 13.3: Visual comparison of Presentism, Growing Block Universe, and Eternalist Block Universe."""
    W, H = 900, 250
    lines = [
        svg_open(
            W,
            H,
            "Three philosophical and physical models of time: Presentism, the Growing Block Universe, and the Eternalist Block Universe",
        )
    ]
    figure_header(
        lines,
        W,
        "FIGURE 13.2  •  THREE RIVAL ARCHITECTURES OF TEMPORAL REALITY",
        accent=P4_TEAL,
    )

    col_w = 278
    gap = 33
    cols_x = [0, col_w + gap, 2 * (col_w + gap)]

    # Common isometric slice geometry
    sl_h = 68
    sl_dx = 34
    sl_dy = 22
    base_y = 104

    # ---------------- PANEL 1: PRESENTISM ----------------
    x0 = cols_x[0]
    lines.append(f'<text x="{x0}" y="44" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" letter-spacing="1.0" fill="{P2_INDIGO}">01 • PRESENTISM</text>')
    lines.append(f'<text x="{x0}" y="58" font-family="{FONT_DISPLAY}" font-size="13.2" font-style="italic" fill="{INK}">Only the razor-thin “Now” exists</text>')

    # Ghost past & ghost future slices
    for sx in [x0 + 22, x0 + 54, x0 + 150, x0 + 182]:
        _draw_iso_slab(lines, sx, base_y, 0, sl_h, sl_dx, sl_dy, PAPER, RULE, 0.9, 0.2, dash="3 2.5")
    # Single solid glowing NOW slice in middle
    now_x = x0 + 102
    _draw_iso_slab(lines, now_x, base_y, 0, sl_h, sl_dx, sl_dy, BRASS_TINT, BRASS, 2.2, 0.96)
    lines.append(f'<circle cx="{now_x + sl_dx/2:.1f}" cy="{base_y + sl_h/2 - sl_dy/2:.1f}" r="3.5" fill="{BRASS}"/>')
    # Time axis arrow underneath
    ax_y = base_y + sl_h + 18
    lines.append(f'<line x1="{x0 + 16}" y1="{ax_y}" x2="{x0 + 236}" y2="{ax_y}" stroke="{RULE}" stroke-width="1.1"/>')
    lines.append(f'<polygon points="{x0 + 240},{ax_y} {x0 + 233},{ax_y - 3} {x0 + 233},{ax_y + 3}" fill="{MUTED}"/>')
    lines.append(f'<text x="{x0 + 38}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Past (gone)</text>')
    lines.append(f'<text x="{now_x + 17}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" fill="{BRASS}">NOW (real)</text>')
    lines.append(f'<text x="{x0 + 200}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Future (unreal)</text>')

    lines.append(f'<text x="{x0}" y="222" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">Matches everyday intuition, yet clashes with</text>')
    lines.append(f'<text x="{x0}" y="235" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">Special Relativity’s lack of a universal “Now.”</text>')

    # Divider 1
    lines.append(f'<line x1="{cols_x[1] - gap/2:.1f}" y1="34" x2="{cols_x[1] - gap/2:.1f}" y2="{H - 10}" stroke="{RULE_FAINT}" stroke-width="0.9"/>')

    # ---------------- PANEL 2: GROWING BLOCK ----------------
    x1 = cols_x[1]
    lines.append(f'<text x="{x1}" y="44" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" letter-spacing="1.0" fill="{P4_TEAL}">02 • GROWING BLOCK</text>')
    lines.append(f'<text x="{x1}" y="58" font-family="{FONT_DISPLAY}" font-size="13.2" font-style="italic" fill="{INK}">Past &amp; present solid; future open</text>')

    # Solid accumulated past block from x1+20 to x1+132
    bx0, bx1 = x1 + 20, x1 + 132
    # Back top face
    lines.append(
        f'<polygon points="{bx0},{base_y} {bx0 + sl_dx},{base_y - sl_dy} {bx1 + sl_dx},{base_y - sl_dy} {bx1},{base_y}" '
        f'fill="{TEAL_TINT}" stroke="{P4_TEAL}" stroke-width="1.0"/>'
    )
    # Front face
    lines.append(
        f'<rect x="{bx0}" y="{base_y}" width="{bx1 - bx0}" height="{sl_h}" fill="{P4_TEAL}" fill-opacity="0.18" stroke="{P4_TEAL}" stroke-width="1.0"/>'
    )
    # Internal fossilized past slices
    for sx in [bx0 + 28, bx0 + 56, bx0 + 84]:
        lines.append(f'<line x1="{sx}" y1="{base_y}" x2="{sx}" y2="{base_y + sl_h}" stroke="{P4_TEAL}" stroke-width="0.7" opacity="0.5"/>')
        lines.append(f'<line x1="{sx}" y1="{base_y}" x2="{sx + sl_dx}" y2="{base_y - sl_dy}" stroke="{P4_TEAL}" stroke-width="0.7" opacity="0.5"/>')
    # Glowing leading-edge NOW face
    _draw_iso_slab(lines, bx1, base_y, 0, sl_h, sl_dx, sl_dy, BRASS_TINT, BRASS, 2.2, 0.96)
    # Growth arrows advancing right into open space
    for ay in [base_y + 18, base_y + 42]:
        lines.append(f'<line x1="{bx1 + sl_dx + 6}" y1="{ay - 8}" x2="{bx1 + sl_dx + 28}" y2="{ay - 8}" stroke="{BRASS}" stroke-width="1.3"/>')
        lines.append(f'<polygon points="{bx1 + sl_dx + 32},{ay - 8} {bx1 + sl_dx + 25},{ay - 11} {bx1 + sl_dx + 25},{ay - 5}" fill="{BRASS}"/>')
    # Ghost future slice
    _draw_iso_slab(lines, x1 + 196, base_y, 0, sl_h, sl_dx, sl_dy, PAPER, RULE, 0.9, 0.15, dash="3 2.5")

    lines.append(f'<line x1="{x1 + 16}" y1="{ax_y}" x2="{x1 + 236}" y2="{ax_y}" stroke="{RULE}" stroke-width="1.1"/>')
    lines.append(f'<polygon points="{x1 + 240},{ax_y} {x1 + 233},{ax_y - 3} {x1 + 233},{ax_y + 3}" fill="{MUTED}"/>')
    lines.append(f'<text x="{(bx0 + bx1)/2:.1f}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P4_TEAL}">Fixed Past</text>')
    lines.append(f'<text x="{bx1 + 18}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{BRASS}">Edge</text>')
    lines.append(f'<text x="{x1 + 210}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Open Future</text>')

    lines.append(f'<text x="{x1}" y="222" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">Defended by C. D. Broad &amp; George Ellis; preserves</text>')
    lines.append(f'<text x="{x1}" y="235" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">an open future, yet needs a cosmic growth edge.</text>')

    # Divider 2
    lines.append(f'<line x1="{cols_x[2] - gap/2:.1f}" y1="34" x2="{cols_x[2] - gap/2:.1f}" y2="{H - 10}" stroke="{RULE_FAINT}" stroke-width="0.9"/>')

    # ---------------- PANEL 3: ETERNALIST BLOCK UNIVERSE ----------------
    x2 = cols_x[2]
    lines.append(f'<text x="{x2}" y="44" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" letter-spacing="1.0" fill="{P5_CARMINE}">03 • ETERNALIST BLOCK</text>')
    lines.append(f'<text x="{x2}" y="58" font-family="{FONT_DISPLAY}" font-size="13.2" font-style="italic" fill="{INK}">Past, present &amp; future coexist</text>')

    ex0, ex1 = x2 + 18, x2 + 216
    # Full 4D crystal block (top face, front face, right end face)
    lines.append(
        f'<polygon points="{ex0},{base_y} {ex0 + sl_dx},{base_y - sl_dy} {ex1 + sl_dx},{base_y - sl_dy} {ex1},{base_y}" '
        f'fill="{INDIGO_TINT}" stroke="{P2_INDIGO}" stroke-width="1.05"/>'
    )
    lines.append(
        f'<rect x="{ex0}" y="{base_y}" width="{ex1 - ex0}" height="{sl_h}" fill="{P2_INDIGO}" fill-opacity="0.14" stroke="{P2_INDIGO}" stroke-width="1.05"/>'
    )
    _draw_iso_slab(lines, ex1, base_y, 0, sl_h, sl_dx, sl_dy, INDIGO_TINT, P2_INDIGO, 1.05, 0.55)

    # Observer A vertical slice (teal)
    sa_x = x2 + 114
    _draw_iso_slab(lines, sa_x, base_y, 0, sl_h, sl_dx, sl_dy, TEAL_TINT, P4_TEAL, 1.8, 0.72)

    # Observer B tilted slice cutting diagonally across the same block (carmine)
    tilt = 22
    pts_b = (
        f"{sa_x + tilt},{base_y} "
        f"{sa_x + tilt + sl_dx},{base_y - sl_dy} "
        f"{sa_x - tilt + sl_dx},{base_y - sl_dy + sl_h} "
        f"{sa_x - tilt},{base_y + sl_h}"
    )
    lines.append(
        f'<polygon points="{pts_b}" fill="{CARMINE_TINT}" fill-opacity="0.65" stroke="{P5_CARMINE}" stroke-width="1.9"/>'
    )

    # Clean slice tags above top edge
    lines.append(f'<text x="{sa_x + 12}" y="{base_y - sl_dy - 9}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P4_TEAL}">Now A</text>')
    lines.append(f'<text x="{sa_x + tilt + 34}" y="{base_y - sl_dy - 9}" text-anchor="start" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P5_CARMINE}">Now B (tilted)</text>')

    lines.append(f'<line x1="{x2 + 16}" y1="{ax_y}" x2="{x2 + 236}" y2="{ax_y}" stroke="{P2_INDIGO}" stroke-width="1.2"/>')
    lines.append(f'<text x="{x2 + 44}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.9" font-weight="600" fill="{P2_INDIGO}">Past (real)</text>')
    lines.append(f'<text x="{x2 + 124}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.9" font-weight="600" fill="{P2_INDIGO}">Present (real)</text>')
    lines.append(f'<text x="{x2 + 206}" y="{ax_y + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.9" font-weight="600" fill="{P2_INDIGO}">Future (real)</text>')

    lines.append(f'<text x="{x2}" y="222" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">Natural home of Minkowski’s 4D spacetime; treats</text>')
    lines.append(f'<text x="{x2}" y="235" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">“now” as a perspective, like “here” in space.</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch14_gps_earth_core_svg() -> str:
    """Ch 14.2: GPS Relativistic Time Budget (left) & Gravitational Age Gaps from Earth's Core to 1 mm (right)."""
    W, H = 900, 275
    lines = [
        svg_open(
            W,
            H,
            "GPS satellite daily relativistic clock budget showing General Relativity plus 45.9 microseconds and Special Relativity minus 7.2 microseconds, alongside Earth core age gap and millimeter redshift",
        )
    ]
    figure_header(
        lines,
        W,
        "FIGURE 14.1  •  THE GPS RELATIVISTIC CLOCK BUDGET & GRAVITATIONAL TIME DEPTHS",
        accent=P4_TEAL,
    )

    # ================= LEFT PANEL A: GPS RELATIVISTIC BUDGET (x: 0..456) =================
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'A. Daily clock offset relative to Earth’s surface (µs / day)</text>'
    )

    # Zero-centered horizontal bar axis: domain [-15, +62] µs/day
    bx0, bw = 138, 296
    min_v, max_v = -16.0, 62.0

    def gx_val(val: float) -> float:
        return bx0 + ((val - min_v) / (max_v - min_v)) * bw

    x_zero = gx_val(0.0)
    ay_top, ay_bot = 62, 224

    # Grid ticks
    for tick in [-10, 0, 20, 40, 60]:
        tx = gx_val(float(tick))
        is_z = tick == 0
        lines.append(
            f'<line x1="{tx:.1f}" y1="{ay_top}" x2="{tx:.1f}" y2="{ay_bot}" stroke="{INK if is_z else RULE_FAINT}" stroke-width="{1.2 if is_z else 0.8}"/>'
        )
        lbl = f"+{tick}" if tick > 0 else str(tick)
        lines.append(
            f'<text x="{tx:.1f}" y="{ay_bot + 14}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="{600 if is_z else 400}" fill="{INK if is_z else MUTED}">{lbl}</text>'
        )
    lines.append(
        f'<text x="{gx_val(24):.1f}" y="{ay_bot + 29}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">Microseconds gained (+) or lost (−) per Earth day</text>'
    )

    bars = [
        (78, "General Relativity", "20,200 km altitude", +45.9, P4_TEAL, "+45.9 µs/d"),
        (114, "Special Relativity", "3.87 km/s orbit", -7.2, P5_CARMINE, "−7.2 µs/d"),
        (158, "NET GPS OFFSET", "11.4 km/d drift if ignored", +38.7, BRASS, "+38.7 µs/d"),
        (202, "Lunar Surface", "Coordinated Lunar Time", +56.0, P2_INDIGO, "+56.0 µs/d"),
    ]

    # Subtle hairline separating components from net + Moon
    lines.append(f'<line x1="0" y1="138" x2="{bx0 + bw}" y2="138" stroke="{RULE}" stroke-width="0.7" stroke-dasharray="3 2.5"/>')
    lines.append(f'<line x1="0" y1="184" x2="{bx0 + bw}" y2="184" stroke="{RULE_FAINT}" stroke-width="0.7"/>')

    for cy, title, sub, val, col, v_lbl in bars:
        is_net = title.startswith("NET")
        lines.append(
            f'<text x="{bx0 - 10}" y="{cy - 1}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.0" font-weight="700" fill="{col if is_net else INK}">{esc(title)}</text>'
        )
        lines.append(
            f'<text x="{bx0 - 10}" y="{cy + 10.5}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.7" fill="{MUTED}">{esc(sub)}</text>'
        )
        x_end = gx_val(val)
        bar_h = 15 if is_net else 13
        if val >= 0:
            lines.append(f'<rect x="{x_zero:.1f}" y="{cy - bar_h/2:.1f}" width="{x_end - x_zero:.1f}" height="{bar_h}" fill="{col}"/>')
            # Place value cleanly right of bar, or inside if near right edge
            if val > 50:
                lines.append(
                    f'<text x="{x_end - 6:.1f}" y="{cy + 3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{PAPER}">{v_lbl}</text>'
                )
            else:
                lines.append(
                    f'<text x="{x_end + 6:.1f}" y="{cy + 3.5:.1f}" text-anchor="start" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{col}">{v_lbl}</text>'
                )
        else:
            lines.append(f'<rect x="{x_end:.1f}" y="{cy - bar_h/2:.1f}" width="{x_zero - x_end:.1f}" height="{bar_h}" fill="{col}"/>')
            lines.append(
                f'<text x="{x_zero + 6:.1f}" y="{cy + 3.5:.1f}" text-anchor="start" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{col}">{v_lbl} (slower)</text>'
            )

    # ================= VERTICAL DIVIDER =================
    lines.append(f'<line x1="464" y1="30" x2="464" y2="{H - 8}" stroke="{RULE}" stroke-width="0.8"/>')

    # ================= RIGHT PANEL B: EARTH CORE CUTAWAY & GRAVITATIONAL LADDER (x: 486..900) =================
    rx = 486
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">'
        f'B. Deeper gravity slows time: Earth’s core to 1 millimeter</text>'
    )

    # Concentric Earth cross-section on left of Panel B
    ecx, ecy = 576, 152
    radii = [
        (68, TEAL_TINT, P4_TEAL, 1.4),      # Crust / surface (6,371 km)
        (50, "#DCE8E7", P4_TEAL, 0.7),      # Mantle
        (29, "#F4E5C3", BRASS, 1.0),        # Outer core
        (14, P5_CARMINE, P5_CARMINE, 1.0),  # Inner core
    ]
    for r, fill, stroke, sw in radii:
        lines.append(f'<circle cx="{ecx}" cy="{ecy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    # Subtle radial crosshairs
    lines.append(f'<line x1="{ecx - 74}" y1="{ecy}" x2="{ecx + 74}" y2="{ecy}" stroke="{RULE}" stroke-width="0.6" stroke-dasharray="2 2"/>')
    lines.append(f'<line x1="{ecx}" y1="{ecy - 74}" x2="{ecx}" y2="{ecy + 74}" stroke="{RULE}" stroke-width="0.6" stroke-dasharray="2 2"/>')

    # Clean leader callouts on Earth cross-section
    # Surface (top-left)
    lines.append(f'<polyline points="{ecx - 45},{ecy - 51} {ecx - 62},{ecy - 73} {rx},{ecy - 73}" fill="none" stroke="{P4_TEAL}" stroke-width="1.0"/>')
    lines.append(f'<circle cx="{ecx - 45}" cy="{ecy - 51}" r="2.8" fill="{P4_TEAL}"/>')
    lines.append(f'<text x="{rx}" y="{ecy - 77}" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P4_TEAL}">CRUST (6,371 km)</text>')

    # Inner Core (bottom callout)
    lines.append(f'<polyline points="{ecx},{ecy + 9} {ecx},{ecy + 80} {ecx + 14},{ecy + 80}" fill="none" stroke="{P5_CARMINE}" stroke-width="1.1"/>')
    lines.append(f'<circle cx="{ecx}" cy="{ecy + 9}" r="2.6" fill="{PAPER}"/>')
    lines.append(
        f'<text x="{ecx + 18}" y="{ecy + 83}" font-family="{FONT_SANS}" font-size="8.5" font-weight="700" fill="{P5_CARMINE}">Earth’s core: 2.5 yr younger</text>'
    )
    lines.append(
        f'<text x="{ecx + 18}" y="{ecy + 94}" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Over 4.54 Gyr (Uggerhøj et al. 2016)</text>'
    )
    # Cleanly separated top-right note
    lines.append(f'<text x="{ecx + 72}" y="{ecy - 77}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.8" fill="{MUTED}">Faster clocks ↑</text>')

    # Right side of Panel B: Crisp Architectural Redshift Comparison Ladder (x: 680..900)
    lx = 682
    lines.append(f'<line x1="{lx}" y1="64" x2="{lx + 216}" y2="64" stroke="{INK}" stroke-width="1.0"/>')
    lines.append(f'<text x="{lx}" y="58" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.0" fill="{BRASS}">GRAVITATIONAL TIME GAP BENCHMARKS</text>')

    rows = [
        ("Sun’s Core vs. Surface", "40,000 yr younger", "Across 4.6 Gyr stellar age", P5_CARMINE),
        ("Earth’s Core vs. Crust", "2.5 yr younger", "Revising Feynman’s “day or two”", BRASS),
        ("Harvard Tower (22.5 m)", "Δf/f = 2.5 × 10<tspan dy='-3' font-size='6.2'>−15</tspan><tspan dy='3'></tspan>", "Pound–Rebka gamma-ray test", P2_INDIGO),
        ("Head vs. Feet (~1.8 m)", "~5 × 10<tspan dy='-3' font-size='6.2'>−7</tspan><tspan dy='3'> s / life</tspan>", "Your skull ages ahead of ankles", P4_TEAL),
        ("JILA Sr-87 Cloud (1 mm)", "Δf/f = 1.1 × 10<tspan dy='-3' font-size='6.2'>−19</tspan><tspan dy='3'></tspan>", "Directly imaged redshift (2022–25)", P4_TEAL),
    ]
    ry = 82
    for name, val_svg, desc, col in rows:
        lines.append(f'<rect x="{lx}" y="{ry - 7}" width="3.2" height="22" fill="{col}"/>')
        lines.append(f'<text x="{lx + 9}" y="{ry + 1}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{INK}">{esc(name)}</text>')
        lines.append(f'<text x="{lx + 216}" y="{ry + 1}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.3" font-weight="700" fill="{col}">{val_svg}</text>')
        lines.append(f'<text x="{lx + 9}" y="{ry + 12}" font-family="{FONT_SANS}" font-size="7.4" fill="{MUTED}">{esc(desc)}</text>')
        lines.append(f'<line x1="{lx}" y1="{ry + 18}" x2="{lx + 216}" y2="{ry + 18}" stroke="{RULE_FAINT}" stroke-width="0.6"/>')
        ry += 30

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    svgs = {
        "p4_ladder_locator.svg": build_p4_ladder_locator_svg(),
        "ch12_lightclock_lorentz.svg": build_ch12_lightclock_lorentz_svg(),
        "ch13_minkowski_andromeda.svg": build_ch13_minkowski_andromeda_svg(),
        "ch13_block_models.svg": build_ch13_block_models_svg(),
        "ch14_gps_earth_core.svg": build_ch14_gps_earth_core_svg(),
    }
    for name, content in svgs.items():
        write_svg(name, content)


if __name__ == "__main__":
    main()
