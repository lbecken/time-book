#!/usr/bin/env python3
"""Generate museum-grade, borderless Tufte/DK vector SVG diagrams for Front Matter & Part I.

Outputs into assets/diagrams/:
  1. p0_five_faces.svg                (Prologue Visual Atlas: The Five Faces of Time)
  2. p1_ladder_locator.svg            (Part I Opener: 152-order Cosmic Ladder Locator)
  3. ch01_analemma_eot.svg            (Ch. 1: Solar Analemma & Equation of Time Decomposition)
  4. ch02_escapement_mechanics.svg    (Ch. 2: Verge-and-Foliot vs. Pendulum vs. Marine Balance)
  5. ch02_harrison_callouts.svg       (Ch. 2: Harrison H4 Specimen Gold Leader Callouts)
  6. ch03_optical_lattice_callouts.svg(Ch. 3: Strontium-87 Optical Lattice Gold Leader Callouts)
  7. ch03_precision_ladder.svg        (Ch. 3 Visual Atlas: 5,000-Year Horological Precision Ladder)

Strict Chromium/Skia PDF Publishing Rules:
  - ZERO paint-order or stroke on <text> elements (0 /Type3 fonts).
  - ZERO Unicode superscript plus/minus in IBMPlexMono/IBMPlexSans (use <tspan dy="...">).
  - Transparent backgrounds, sharp architectural rules (zero rounded UI boxes).
"""

from __future__ import annotations

import math
from pathlib import Path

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
    P1_BRASS,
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
    esc,
    figure_header,
    svg_open,
    write_svg,
)


def sup(text: str, size: float = 6.6, dy: float = -3.4) -> str:
    """Render an SVG superscript using <tspan> (never missing-glyph Unicode)."""
    return f'<tspan dy="{dy}" font-size="{size}">{esc(text)}</tspan><tspan dy="{-dy}">&#8203;</tspan>'


def sub(text: str, size: float = 6.6, dy: float = 2.6) -> str:
    """Render an SVG subscript using <tspan>."""
    return f'<tspan dy="{dy}" font-size="{size}">{esc(text)}</tspan><tspan dy="{-dy}">&#8203;</tspan>'


def pow10_tspan(exp: int, suffix: str = "", size: float = 6.4, dy: float = -3.3) -> str:
    """Render 10^exp cleanly in BookMono without Unicode superscript minus."""
    exp_str = f"−{abs(exp)}" if exp < 0 else str(exp)
    if suffix:
        return f'10<tspan dy="{dy}" font-size="{size}">{exp_str}</tspan><tspan dy="{-dy}"> {esc(suffix)}</tspan>'
    return f'10<tspan dy="{dy}" font-size="{size}">{exp_str}</tspan><tspan dy="{-dy}"></tspan>'


# =============================================================================
# 1. PROLOGUE ATLAS: THE FIVE FACES OF TIME (900 x 585)
# =============================================================================
def build_p0_five_faces_svg() -> str:
    W, H = 900, 585
    cx, cy = 450, 294
    lines = [
        svg_open(W, H, "Concept atlas mapping the Five Faces of Time: Clock Time, Deep Time, Felt Time, Spacetime, and the Arrow of Time"),
    ]

    # Subtle outer celestial meridian arcs behind the astrolabe centerpiece
    for r, dash, op in [(184, "2 5", 0.35), (126, "", 0.45), (96, "4 3", 0.45), (76, "", 0.85)]:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        lines.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RULE}" stroke-width="0.9"{da} opacity="{op}"/>'
        )

    # Diagonal meridian hairlines intersecting center
    for deg in [0, 36, 72, 108, 144]:
        rad = math.radians(deg)
        x1 = cx - 108 * math.cos(rad)
        y1 = cy - 108 * math.sin(rad)
        x2 = cx + 108 * math.cos(rad)
        y2 = cy + 108 * math.sin(rad)
        lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')

    # Fine engraved brass 60-tick dial ring around the central astrolabe medallion
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="76" fill="{PAPER}" stroke="{BRASS}" stroke-width="1.35"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="{BRASS}" stroke-width="0.6" opacity="0.65"/>')
    for i in range(60):
        ang = math.radians(i * 6 - 90)
        r_out = 75.5
        r_in = 68.5 if i % 5 == 0 else 71.5
        sw = 1.1 if i % 5 == 0 else 0.55
        x1, y1 = cx + r_in * math.cos(ang), cy + r_in * math.sin(ang)
        x2, y2 = cx + r_out * math.cos(ang), cy + r_out * math.sin(ang)
        lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BRASS}" stroke-width="{sw}"/>')

    # Delicate intersecting ecliptic ellipses inside the medallion
    lines.append(
        f'<ellipse cx="{cx}" cy="{cy}" rx="56" ry="20" fill="none" stroke="{BRASS}" stroke-width="0.65" opacity="0.5" transform="rotate(-24 {cx} {cy})"/>'
    )
    lines.append(
        f'<ellipse cx="{cx}" cy="{cy}" rx="56" ry="20" fill="none" stroke="{BRASS}" stroke-width="0.65" opacity="0.5" transform="rotate(24 {cx} {cy})"/>'
    )
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="42" fill="{PAPER}"/>')

    # Central title inside astrolabe
    lines.append(f'<text x="{cx}" y="{cy - 8}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="2.2" fill="{BRASS}">ONE MYSTERY</text>')
    lines.append(f'<text x="{cx}" y="{cy + 14}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="25" fill="{INK}">Time</text>')
    lines.append(f'<text x="{cx}" y="{cy + 29}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" font-weight="600" letter-spacing="1.4" fill="{MUTED}">FIVE FACES</text>')

    # Five Faces: positioned around the compass with crisp architectural top rules and radial connectors
    faces = [
        {
            "angle": -90,
            "color": P1_BRASS,
            "num": "FACE I  •  PART I",
            "title": "Clock Time",
            "sub": "Measured, divided & synchronized",
            "lines": [
                "From shadow gnomons and Huygens’ pendulum to",
                "429 THz strontium optical lattices and 2026",
                "thorium-229 nuclear clocks.",
            ],
            "sig_kind": "pow_clock",
            "bx": 310,
            "by": 10,
            "bw": 280,
            "align": "middle",
            "conn_end": (450, 146),
        },
        {
            "angle": -18,
            "color": P2_INDIGO,
            "num": "FACE II  •  PART II",
            "title": "Deep Time",
            "sub": "152 orders of cosmic scale",
            "lines": [
                "Climbing from the Planck tick and 247-zeptosecond",
                "light flashes to Hutton’s strata, the 13.8 Gyr",
                "Cosmic Calendar, and the Dark Era.",
            ],
            "sig_kind": "pow_deep",
            "bx": 626,
            "by": 144,
            "bw": 266,
            "align": "start",
            "conn_end": (614, 212),
        },
        {
            "angle": 54,
            "color": P5_CARMINE,
            "num": "FACE V  •  PARTS V & VII",
            "title": "The Arrow of Time",
            "sub": "Entropy, quantum records & becoming",
            "lines": [
                "Why time-symmetric laws yield irreversible",
                "memory, aging, and creation—from the low-entropy",
                "Big Bang to open-ended human growth.",
            ],
            "sig_kind": "arrow",
            "bx": 610,
            "by": 374,
            "bw": 282,
            "align": "start",
            "conn_end": (598, 434),
        },
        {
            "angle": 126,
            "color": P4_TEAL,
            "num": "FACE IV  •  PARTS IV & VI",
            "title": "Spacetime",
            "sub": "Elastic, curved & observer-dependent",
            "lines": [
                "Einstein fused space and time into a 4D fabric",
                "bent by velocity and gravity—forcing GPS",
                "corrections and dissolving any cosmic “Now.”",
            ],
            "sig_kind": "spacetime",
            "bx": 8,
            "by": 374,
            "bw": 282,
            "align": "start",
            "conn_end": (302, 434),
        },
        {
            "angle": 198,
            "color": P3_CORAL,
            "num": "FACE III  •  PART III",
            "title": "Felt Time",
            "sub": "Biological rhythms & the elastic mind",
            "lines": [
                "Midline brain and cellular circadian clocks,",
                "animal flicker-fusion worlds, the Holiday",
                "Paradox, and cultural metaphors of memory.",
            ],
            "sig_kind": "felt",
            "bx": 8,
            "by": 144,
            "bw": 266,
            "align": "start",
            "conn_end": (286, 212),
        },
    ]

    for f in faces:
        col = f["color"]
        rad = math.radians(f["angle"])
        # Node right on the 96px meridian ring
        nx = cx + 96 * math.cos(rad)
        ny = cy + 96 * math.sin(rad)
        ex, ey = f["conn_end"]

        # Radial spoke from inner ring (76) to outer node (96) and elbow to panel
        sx0 = cx + 76 * math.cos(rad)
        sy0 = cy + 76 * math.sin(rad)
        lines.append(f'<line x1="{sx0:.1f}" y1="{sy0:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{col}" stroke-width="1.4"/>')
        if f["angle"] == -90:
            lines.append(f'<line x1="{nx:.1f}" y1="{ny:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="1.2"/>')
        else:
            mx = (nx + ex) / 2.0
            lines.append(f'<polyline points="{nx:.1f},{ny:.1f} {mx:.1f},{ey:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="{col}" stroke-width="1.2"/>')

        # Diamond jewel marker on ring
        d = 4.6
        lines.append(
            f'<polygon points="{nx:.1f},{ny - d:.1f} {nx + d:.1f},{ny:.1f} {nx:.1f},{ny + d:.1f} {nx - d:.1f},{ny:.1f}" fill="{col}"/>'
        )
        lines.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="2.6" fill="{col}"/>')

        bx, by, bw = f["bx"], f["by"], f["bw"]
        # Crisp architectural top rule (zero box!)
        lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{col}" stroke-width="2.2"/>')
        tx = bx + bw / 2 if f["align"] == "middle" else bx
        anch = f["align"]

        lines.append(
            f'<text x="{tx:.1f}" y="{by + 16}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="1.4" fill="{col}">{esc(f["num"])}</text>'
        )
        lines.append(
            f'<text x="{tx:.1f}" y="{by + 38}" text-anchor="{anch}" font-family="{FONT_DISPLAY}" font-size="21.5" fill="{INK}">{esc(f["title"])}</text>'
        )
        lines.append(
            f'<text x="{tx:.1f}" y="{by + 54}" text-anchor="{anch}" font-family="{FONT_DISPLAY}" font-size="11.2" font-style="italic" fill="{MUTED}">{esc(f["sub"])}</text>'
        )

        ly = by + 72
        for line in f["lines"]:
            lines.append(
                f'<text x="{tx:.1f}" y="{ly}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.2" fill="{INK_SOFT}">{esc(line)}</text>'
            )
            ly += 13.5

        # Bottom quantitative signature hairline & text
        sig_y = ly + 6
        lines.append(f'<line x1="{bx}" y1="{sig_y - 10}" x2="{bx + bw}" y2="{sig_y - 10}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')
        sk = f["sig_kind"]
        if sk == "pow_clock":
            sig_xml = f'Precision: ±15 min/day → {pow10_tspan(-19, "s/s")}'
        elif sk == "pow_deep":
            sig_xml = f'Span: {pow10_tspan(-44, "s")} → {pow10_tspan(100, "yr")}'
        elif sk == "felt":
            sig_xml = 'Window: 80 ms binding • ~4,000 weeks'
        elif sk == "spacetime":
            sig_xml = f'Interval: ds{sup("2")} = −c{sup("2")}dt{sup("2")} + dx{sup("2")} • GPS +38.7 µs/d'
        else:
            sig_xml = f'Entropy: S = k{sub("B")} ln Ω • ΔS ≥ 0'

        sig_font = FONT_SANS if sk == "arrow" else FONT_MONO
        lines.append(
            f'<text x="{tx:.1f}" y="{sig_y + 2}" text-anchor="{anch}" font-family="{sig_font}" font-size="8.4" font-weight="600" fill="{col}">{sig_xml}</text>'
        )

    # Bottom synthesis ribbon connecting all five faces to Part VII (The Semi-Infinite Life)
    sy = 548
    lines.append(f'<rect x="8" y="{sy - 14}" width="{W - 16}" height="38" fill="{LINEN}"/>')
    lines.append(f'<line x1="8" y1="{sy - 14}" x2="8" y2="{sy + 24}" stroke="{P7_FOREST}" stroke-width="2.6"/>')
    lines.append(
        f'<text x="24" y="{sy + 1}" font-family="{FONT_SANS}" font-size="8.3" font-weight="700" letter-spacing="1.4" fill="{P7_FOREST}">SYNTHESIS  •  PART VII: THE SEMI-INFINITE LIFE [t{sub("0", 6.2, 2.0)}, ∞)</text>'
    )
    lines.append(
        f'<text x="24" y="{sy + 16}" font-family="{FONT_DISPLAY}" font-size="11.4" font-style="italic" fill="{INK_SOFT}">Every face of physics converges inside a single conscious witness—asking what happens when a mortal mind born at t{sub("0", 7.8, 2.2)} inherits unbounded time.</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


# =============================================================================
# 2. PART I OPENER: 152-ORDER COSMIC TIME LADDER LOCATOR (820 x 68)
# =============================================================================
def build_p1_ladder_locator_svg() -> str:
    W, H = 820, 68
    lines = [svg_open(W, H, "152-order cosmic time locator showing Part I horological range from solar days down to 10^-19 second stability")]
    bx, bw, by = 8, W - 16, 28
    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="1.4"/>')

    def sx(exp_sec: float) -> float:
        return bx + ((exp_sec - (-44.0)) / (108.0 - (-44.0))) * bw

    # Highlight Part I sweep: 10^-19 s (optical/nuclear precision) through 10^7.5 s (tropical year / calendars)
    x_lo, x_hi = sx(-19.0), sx(7.5)
    lines.append(f'<rect x="{x_lo:.1f}" y="{by - 4}" width="{x_hi - x_lo:.1f}" height="8" fill="{P1_BRASS}"/>')
    # Fine brass end caps
    lines.append(f'<line x1="{x_lo:.1f}" y1="{by - 8}" x2="{x_lo:.1f}" y2="{by + 8}" stroke="{P1_BRASS}" stroke-width="1.4"/>')
    lines.append(f'<line x1="{x_hi:.1f}" y1="{by - 8}" x2="{x_hi:.1f}" y2="{by + 8}" stroke="{P1_BRASS}" stroke-width="1.4"/>')

    ticks = [
        (-44, pow10_tspan(-44, "s"), "Planck time", "start", 0),
        (-19, pow10_tspan(-19, "s"), "Optical / Nuclear", "middle", 0),
        (0, "1 s", "Pendulum / SI", "middle", -10),
        (7.5, "1 yr", "Calendars", "middle", 6),
        (17.64, "13.8 Gyr", "Cosmic age", "start", 10),
        (107.5, pow10_tspan(100, "yr"), "Black Hole Era", "end", 0),
    ]
    for exp, top_xml, bot_lbl, anch, dx in ticks:
        tx = sx(exp)
        lines.append(f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INK}" stroke-width="1"/>')
        lines.append(f'<text x="{tx + dx:.1f}" y="{by - 12}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.4" fill="{INK}">{top_xml}</text>')
        lines.append(f'<text x="{tx + dx:.1f}" y="{by + 20}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">{esc(bot_lbl)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


# =============================================================================
# 3. CH. 1: SOLAR ANALEMMA & EQUATION OF TIME DECOMPOSITION (900 x 268)
# =============================================================================
def build_ch01_analemma_eot_svg() -> str:
    W, H = 900, 268
    lines = [
        svg_open(W, H, "The celestial solar analemma and Equation of Time decomposition into orbital eccentricity and axial obliquity"),
    ]
    figure_header(
        lines, W,
        "FIGURE 1.2  •  THE CELESTIAL ANALEMMA & EQUATION OF TIME (SUNDIAL − MEAN CLOCK)",
        accent=P1_BRASS,
    )

    # Exact astronomical approximations (Spencer / standard orbital mechanics)
    # Day d = 1..365 (Jan 1 = 1); perihelion ~ Jan 3 (d=3); vernal equinox ~ Mar 20 (d=79)
    def eot_components(d: float) -> tuple[float, float, float, float]:
        b = 2.0 * math.pi * (d - 81.0) / 365.2422
        # Obliquity (twice-yearly, 23.44 deg tilt) and Eccentricity (once-yearly, e=0.0167)
        # Standard precise two-harmonic representation:
        m = 2.0 * math.pi * (d - 3.0) / 365.2422  # mean anomaly from perihelion
        ecc = -7.659 * math.sin(m)
        obl = 9.863 * math.sin(2.0 * b + 0.03)
        eot = ecc + obl  # minutes (Apparent Solar - Mean Solar)
        # Solar declination in degrees
        decl = 23.44 * math.sin(2.0 * math.pi * (d - 80.0) / 365.2422)
        return eot, ecc, obl, decl

    # --- LEFT PANEL A: SOLAR ANALEMMA (x: 24..315, y: 44..248) ---
    lines.append(f'<text x="0" y="39" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">A. Noon Sun’s annual figure-eight (Analemma)</text>')
    ax_cx, ax_cy = 168.0, 148.0
    sx_min = 4.6   # pixels per minute (-20..+20 => 184px)
    sy_deg = 3.55  # pixels per degree (-25..+25 => 177.5px)

    # Subtle meridian & equator crosshairs (Tufte minimal axes)
    lines.append(f'<line x1="{ax_cx - 88:.1f}" y1="{ax_cy:.1f}" x2="{ax_cx + 96:.1f}" y2="{ax_cy:.1f}" stroke="{RULE}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{ax_cx:.1f}" y1="{ax_cy - 92:.1f}" x2="{ax_cx:.1f}" y2="{ax_cy + 92:.1f}" stroke="{RULE}" stroke-width="0.9"/>')
    # Solstice declination guide hairlines
    for deg_ref, lbl in [(23.44, "+23.4°"), (-23.44, "−23.4°")]:
        yy = ax_cy - deg_ref * sy_deg
        lines.append(f'<line x1="{ax_cx - 84:.1f}" y1="{yy:.1f}" x2="{ax_cx + 88:.1f}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7" stroke-dasharray="3 3"/>')
        lines.append(f'<text x="{ax_cx - 88:.1f}" y="{yy + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">{lbl}</text>')
    lines.append(f'<text x="{ax_cx - 88:.1f}" y="{ax_cy + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">0°</text>')

    # Analemma loop
    pts = []
    for i in range(366):
        eot, _, _, decl = eot_components(i + 1)
        px = ax_cx + eot * sx_min
        py = ax_cy - decl * sy_deg
        pts.append(f"{px:.1f},{py:.1f}")
    lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{P1_BRASS}" stroke-width="2.2"/>')

    # Key seasonal dots & labels on Analemma
    analemma_marks = [
        (172, "Jun 21", "Summer solstice", 20, -4, "start", P1_BRASS),
        (355, "Dec 21", "Winter solstice", 12, 6, "start", P2_INDIGO),
        (42, "Feb 11", "−14.2 min", -10, 4, "end", P5_CARMINE),
        (307, "Nov 3", "+16.4 min", 10, 4, "start", P4_TEAL),
    ]
    for d, l1, l2, dx, dy, anch, col in analemma_marks:
        eot, _, _, decl = eot_components(d)
        px = ax_cx + eot * sx_min
        py = ax_cy - decl * sy_deg
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="{PAPER}" stroke="{col}" stroke-width="1.8"/>')
        lines.append(f'<text x="{px + dx:.1f}" y="{py + dy:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{col}">{esc(l1)}</text>')
        lines.append(f'<text x="{px + dx:.1f}" y="{py + dy + 10.5:.1f}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="7.6" fill="{MUTED}">{esc(l2)}</text>')

    lines.append(f'<text x="{ax_cx - 72:.1f}" y="{H - 8}" text-anchor="start" font-family="{FONT_SANS}" font-size="8.0" fill="{MUTED}">← Sundial slow</text>')
    lines.append(f'<text x="{ax_cx + 82:.1f}" y="{H - 8}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" fill="{MUTED}">Sundial fast →</text>')

    # Subtle vertical hairline divider
    lines.append(f'<line x1="342" y1="34" x2="342" y2="{H - 10}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- RIGHT PANEL B: EQUATION OF TIME CURVES (x: 404..882, y: 58..224) ---
    lines.append(f'<text x="366" y="39" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">B. Two astronomical waves summing to the Equation of Time</text>')
    gx, gy, gw, gh = 408, 56, 474, 168
    gy0 = gy + gh * 0.5  # 0 min baseline

    # Minimal L-axis + zero baseline
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{gx}" y1="{gy0:.1f}" x2="{gx + gw}" y2="{gy0:.1f}" stroke="{INK}" stroke-width="0.9"/>')

    for val in [-15, -10, -5, 5, 10, 15]:
        yy = gy0 - (val / 18.0) * (gh / 2.0)
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')
        if val in (-15, 0, 15) or val in (-10, 10):
            s = f"+{val}m" if val > 0 else f"−{abs(val)}m"
            lines.append(f'<text x="{gx - 7}" y="{yy + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{s}</text>')
    lines.append(f'<text x="{gx - 7}" y="{gy0 + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{INK}">0m</text>')

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    month_starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335]
    for m_lbl, ds in zip(months, month_starts):
        xx = gx + ((ds - 1) / 365.0) * gw
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 4}" stroke="{MUTED}" stroke-width="0.8"/>')
        lines.append(f'<text x="{xx + (gw / 24.0):.1f}" y="{gy + gh + 16}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" fill="{MUTED}">{m_lbl}</text>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{RULE}" stroke-width="0.7"/>')

    pts_eot, pts_ecc, pts_obl = [], [], []
    for d in range(1, 366, 2):
        eot, ecc, obl, _ = eot_components(d)
        xx = gx + ((d - 1) / 364.0) * gw
        pts_eot.append(f"{xx:.1f},{gy0 - (eot / 18.0) * (gh / 2.0):.1f}")
        pts_ecc.append(f"{xx:.1f},{gy0 - (ecc / 18.0) * (gh / 2.0):.1f}")
        pts_obl.append(f"{xx:.1f},{gy0 - (obl / 18.0) * (gh / 2.0):.1f}")

    lines.append(f'<polyline points="{" ".join(pts_obl)}" fill="none" stroke="{SLATE_BLUE}" stroke-width="1.35" stroke-dasharray="2.5 2.5"/>')
    lines.append(f'<polyline points="{" ".join(pts_ecc)}" fill="none" stroke="{P4_TEAL}" stroke-width="1.45" stroke-dasharray="6 3"/>')
    lines.append(f'<polyline points="{" ".join(pts_eot)}" fill="none" stroke="{P1_BRASS}" stroke-width="2.4"/>')

    # Peak & trough callouts
    for d_pk, lbl, dy_off, col in [(42, "Feb 11: −14.2 min", 14, P5_CARMINE), (307, "Nov 3: +16.4 min", -10, P1_BRASS)]:
        eot, _, _, _ = eot_components(d_pk)
        xx = gx + ((d_pk - 1) / 364.0) * gw
        yy = gy0 - (eot / 18.0) * (gh / 2.0)
        lines.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="3.6" fill="{PAPER}" stroke="{col}" stroke-width="1.8"/>')
        anch = "start" if d_pk < 100 else "end"
        dx_off = 6 if d_pk < 100 else -7
        lines.append(f'<text x="{xx + dx_off:.1f}" y="{yy + dy_off:.1f}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{col}">{esc(lbl)}</text>')

    # Direct top-inline key (borderless, crisp horizontal lines, zero box!)
    ky = H - 8
    lines.append(f'<line x1="408" y1="{ky - 3}" x2="430" y2="{ky - 3}" stroke="{P1_BRASS}" stroke-width="2.4"/>')
    lines.append(f'<text x="435" y="{ky}" font-family="{FONT_SANS}" font-size="8.2" font-weight="600" fill="{P1_BRASS}">Total Equation of Time</text>')

    lines.append(f'<line x1="564" y1="{ky - 3}" x2="586" y2="{ky - 3}" stroke="{SLATE_BLUE}" stroke-width="1.5" stroke-dasharray="2.5 2.5"/>')
    lines.append(f'<text x="591" y="{ky}" font-family="{FONT_SANS}" font-size="8.2" fill="{SLATE_BLUE}">23.44° Axial tilt</text>')

    lines.append(f'<line x1="696" y1="{ky - 3}" x2="718" y2="{ky - 3}" stroke="{P4_TEAL}" stroke-width="1.5" stroke-dasharray="6 3"/>')
    lines.append(f'<text x="723" y="{ky}" font-family="{FONT_SANS}" font-size="8.2" fill="{P4_TEAL}">Elliptical orbit (e = 0.0167)</text>')

    lines.append("</svg>")
    return "\n".join(lines)


# =============================================================================
# 4. CH. 2: THREE GREAT ESCAPEMENTS & OSCILLATORS (900 x 264)
# =============================================================================
def build_ch02_escapement_mechanics_svg() -> str:
    W, H = 900, 264
    lines = [
        svg_open(W, H, "Engineering comparison of Verge-and-Foliot, Huygens Pendulum Escapement, and Harrison Marine Balance Wheel"),
    ]
    figure_header(
        lines, W,
        "FIGURE 2.1  •  THREE REVOLUTIONS IN MECHANICAL OSCILLATION (1300 – 1761)",
        accent=P1_BRASS,
    )

    # Vertical hairline dividers creating 3 museum columns (284px each, 24px gap)
    lines.append(f'<line x1="296" y1="30" x2="296" y2="{H - 8}" stroke="{RULE}" stroke-width="0.7"/>')
    lines.append(f'<line x1="604" y1="30" x2="604" y2="{H - 8}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- PANEL A: VERGE & FOLIOT (x: 0..286) ---
    lines.append(f'<text x="0" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">A. Verge &amp; Foliot (~1300 CE)</text>')
    lines.append(f'<text x="0" y="56" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">No natural frequency • ±15 min/day</text>')

    # Draw crisp technical elevation of Verge & Foliot centered around x=116, y=82
    vx, vy = 114, 82
    # Suspension thread + notched horizontal foliot bar + hanging weights
    lines.append(f'<line x1="{vx}" y1="66" x2="{vx}" y2="{vy}" stroke="{MUTED}" stroke-width="0.9" stroke-dasharray="2 2"/>')
    lines.append(f'<line x1="{vx - 62}" y1="{vy}" x2="{vx + 62}" y2="{vy}" stroke="{INK}" stroke-width="2.4"/>')
    for wx in [vx - 48, vx + 48]:
        lines.append(f'<line x1="{wx}" y1="{vy}" x2="{wx}" y2="{vy + 16}" stroke="{INK}" stroke-width="1.0"/>')
        lines.append(f'<rect x="{wx - 5.5}" y="{vy + 16}" width="11" height="12" fill="{P1_BRASS}" stroke="{INK}" stroke-width="0.9"/>')
    # Vertical verge spindle
    lines.append(f'<line x1="{vx}" y1="{vy}" x2="{vx}" y2="{vy + 114}" stroke="{INK}" stroke-width="2.0"/>')
    # Crown wheel cleanly positioned below the right foliot weight
    cwx, cwy = vx + 58, vy + 70
    lines.append(f'<ellipse cx="{cwx}" cy="{cwy}" rx="11" ry="30" fill="none" stroke="{P1_BRASS}" stroke-width="2.2"/>')
    lines.append(f'<line x1="{cwx + 11}" y1="{cwy}" x2="{cwx + 42}" y2="{cwy}" stroke="{INK}" stroke-width="1.6"/>')
    # Sawteeth facing left toward verge
    for ty in range(cwy - 24, cwy + 25, 12):
        lines.append(f'<polygon points="{cwx - 10},{ty} {cwx - 20},{ty - 3} {cwx - 10},{ty + 5}" fill="{P1_BRASS}"/>')
    # Two perpendicular pallets on verge engaging top & bottom of crown wheel
    lines.append(f'<polygon points="{vx},{cwy - 22} {vx + 36},{cwy - 26} {vx + 36},{cwy - 19}" fill="{SLATE_BLUE}"/>')
    lines.append(f'<polygon points="{vx},{cwy + 20} {vx + 36},{cwy + 17} {vx + 36},{cwy + 24}" fill="{SLATE_BLUE}"/>')
    # Curved oscillation arrow above foliot
    lines.append(f'<path d="M {vx - 26},{vy - 9} Q {vx},{vy - 17} {vx + 26},{vy - 9}" fill="none" stroke="{SLATE_BLUE}" stroke-width="1.0" stroke-dasharray="3 2"/>')

    # Clean technical callouts in Panel A
    lines.append(f'<text x="8" y="132" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P1_BRASS}">Foliot weights</text>')
    lines.append(f'<text x="8" y="143" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">slide to adjust rate</text>')
    lines.append(f'<text x="{cwx + 22}" y="{cwy - 12}" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P1_BRASS}">Crown</text>')
    lines.append(f'<text x="{cwx + 22}" y="{cwy - 2}" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P1_BRASS}">wheel</text>')
    lines.append(f'<text x="{vx + 8}" y="{vy + 112}" font-family="{FONT_SANS}" font-size="7.8" fill="{SLATE_BLUE}">Verge &amp; pallets</text>')

    lines.append(f'<text x="0" y="222" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">Driven by falling weight alone; lacks an</text>')
    lines.append(f'<text x="0" y="234" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">intrinsic restoring force, so friction &amp;</text>')
    lines.append(f'<text x="0" y="246" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">oil viscosity constantly alter the beat.</text>')

    # --- PANEL B: HUYGENS PENDULUM & ANCHOR ESCAPEMENT (x: 314..592) ---
    px0 = 314
    lines.append(f'<text x="{px0}" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">B. Pendulum &amp; Anchor (1656–1670)</text>')
    lines.append(f'<text x="{px0}" y="56" font-family="{FONT_MONO}" font-size="8.0" fill="{P1_BRASS}">Gravity-locked T = 2π √(L/g) • ~1 s/day</text>')

    pcx, pcy = 444, 128
    # Escape wheel (toothed circle)
    r_ew = 27
    lines.append(f'<circle cx="{pcx}" cy="{pcy}" r="{r_ew - 4}" fill="none" stroke="{P1_BRASS}" stroke-width="1.8"/>')
    lines.append(f'<circle cx="{pcx}" cy="{pcy}" r="5" fill="{P1_BRASS}"/>')
    for k in range(18):
        a = math.radians(k * 20)
        x1, y1 = pcx + (r_ew - 4) * math.cos(a), pcy + (r_ew - 4) * math.sin(a)
        x2, y2 = pcx + (r_ew + 4) * math.cos(a + 0.08), pcy + (r_ew + 4) * math.sin(a + 0.08)
        x3, y3 = pcx + (r_ew - 4) * math.cos(a + 0.16), pcy + (r_ew - 4) * math.sin(a + 0.16)
        lines.append(f'<polygon points="{x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f} {x3:.1f},{y3:.1f}" fill="{P1_BRASS}"/>')
    # 4 spokes
    for k in range(4):
        a = math.radians(k * 90 + 45)
        lines.append(f'<line x1="{pcx}" y1="{pcy}" x2="{pcx + (r_ew - 4) * math.cos(a):.1f}" y2="{pcy + (r_ew - 4) * math.sin(a):.1f}" stroke="{P1_BRASS}" stroke-width="1.2"/>')

    # Anchor pallet rocking above escape wheel
    piv_y = 82
    lines.append(f'<path d="M {pcx - 28},{pcy - 18} Q {pcx - 20},{piv_y + 4} {pcx},{piv_y} Q {pcx + 20},{piv_y + 4} {pcx + 28},{pcy - 18}" fill="none" stroke="{SLATE_BLUE}" stroke-width="3.2"/>')
    lines.append(f'<circle cx="{pcx}" cy="{piv_y}" r="3.4" fill="{INK}"/>')
    # Cycloidal cheeks at suspension pivot
    lines.append(f'<path d="M {pcx - 4},{piv_y - 10} Q {pcx - 10},{piv_y} {pcx - 14},{piv_y + 6}" fill="none" stroke="{P1_BRASS}" stroke-width="1.1"/>')
    lines.append(f'<path d="M {pcx + 4},{piv_y - 10} Q {pcx + 10},{piv_y} {pcx + 14},{piv_y + 6}" fill="none" stroke="{P1_BRASS}" stroke-width="1.1"/>')

    # Pendulum rod & brass bob swinging (ghosted left/right + solid center-right)
    bob_len = 104
    for deg, op, sw in [(-14, 0.35, 1.0), (14, 0.95, 1.8)]:
        rad = math.radians(deg)
        bx_p = pcx + bob_len * math.sin(rad)
        by_p = piv_y + bob_len * math.cos(rad)
        lines.append(f'<line x1="{pcx}" y1="{piv_y}" x2="{bx_p:.1f}" y2="{by_p:.1f}" stroke="{INK}" stroke-width="{sw}" opacity="{op}"/>')
        lines.append(f'<circle cx="{bx_p:.1f}" cy="{by_p:.1f}" r="10.5" fill="{P1_BRASS}" stroke="{INK}" stroke-width="0.9" opacity="{op}"/>')
    # Dashed swing arc
    lines.append(f'<path d="M {pcx - 32},{piv_y + 101} Q {pcx},{piv_y + 110} {pcx + 32},{piv_y + 101}" fill="none" stroke="{MUTED}" stroke-width="0.9" stroke-dasharray="3 2"/>')

    # Clean labels in Panel B
    lines.append(f'<text x="{pcx + 36}" y="86" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{SLATE_BLUE}">Anchor pallets</text>')
    lines.append(f'<text x="{pcx + 36}" y="97" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">small-arc impulse</text>')
    lines.append(f'<text x="{pcx + 38}" y="{pcy + 3}" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P1_BRASS}">Escape wheel</text>')
    lines.append(f'<text x="{pcx - 40}" y="176" text-anchor="end" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{INK}">Isochronous</text>')
    lines.append(f'<text x="{pcx - 40}" y="187" text-anchor="end" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">gravity swing</text>')

    lines.append(f'<text x="{px0}" y="222" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">Earth’s gravity sets a constant period T</text>')
    lines.append(f'<text x="{px0}" y="234" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">independent of bob mass—slashing daily</text>')
    lines.append(f'<text x="{px0}" y="246" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">error 60×, yet helpless on a rolling ship.</text>')

    # --- PANEL C: HARRISON H4 MARINE BALANCE (x: 622..900) ---
    qx0 = 622
    lines.append(f'<text x="{qx0}" y="42" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" fill="{INK}">C. Marine Balance &amp; Spring (1759)</text>')
    lines.append(f'<text x="{qx0}" y="56" font-family="{FONT_MONO}" font-size="8.0" fill="{P4_TEAL}">5 Hz spiral spring • ~0.2 s/day at sea</text>')

    bcx, bcy = 724, 134
    # Outer brass balance rim + 3 delicate spokes
    lines.append(f'<circle cx="{bcx}" cy="{bcy}" r="45" fill="none" stroke="{P1_BRASS}" stroke-width="3.6"/>')
    lines.append(f'<circle cx="{bcx}" cy="{bcy}" r="41" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    for k in range(3):
        a = math.radians(k * 120 - 30)
        lines.append(f'<line x1="{bcx}" y1="{bcy}" x2="{bcx + 41 * math.cos(a):.1f}" y2="{bcy + 41 * math.sin(a):.1f}" stroke="{P1_BRASS}" stroke-width="1.6"/>')
    # Spiral blued-steel hairspring (Archimedean spiral)
    sp_pts = []
    for step in range(180):
        t = step * 0.14
        r_s = 3.5 + 1.08 * t
        if r_s > 27:
            break
        sp_pts.append(f"{bcx + r_s * math.cos(t):.1f},{bcy + r_s * math.sin(t):.1f}")
    lines.append(f'<polyline points="{" ".join(sp_pts)}" fill="none" stroke="{SLATE_BLUE}" stroke-width="1.45"/>')
    # Ruby jewel center pivot
    lines.append(f'<circle cx="{bcx}" cy="{bcy}" r="4.2" fill="{P5_CARMINE}" stroke="{INK}" stroke-width="0.8"/>')

    # Bimetallic temperature-compensation curb touching outer turn of hairspring
    lines.append(f'<path d="M {bcx + 25},{bcy - 8} L {bcx + 62},{bcy - 22} L {bcx + 64},{bcy - 18} L {bcx + 27},{bcy - 4} Z" fill="{P1_BRASS}"/>')
    lines.append(f'<path d="M {bcx + 25},{bcy - 8} L {bcx + 62},{bcy - 22}" fill="none" stroke="{SLATE_BLUE}" stroke-width="1.8"/>')
    lines.append(f'<circle cx="{bcx + 63}" cy="{bcy - 20}" r="3.2" fill="{SLATE_BLUE}"/>')

    # Labels in Panel C
    lines.append(f'<text x="{bcx + 56}" y="{bcy - 34}" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P4_TEAL}">Bimetallic curb</text>')
    lines.append(f'<text x="{bcx + 56}" y="{bcy - 23}" font-family="{FONT_SANS}" font-size="7.5" fill="{MUTED}">brass + steel strip</text>')
    lines.append(f'<text x="{bcx + 56}" y="{bcy + 6}" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{SLATE_BLUE}">Spiral hairspring</text>')
    lines.append(f'<text x="{bcx + 56}" y="{bcy + 17}" font-family="{FONT_SANS}" font-size="7.5" fill="{MUTED}">immune to pitch/roll</text>')
    lines.append(f'<text x="{bcx + 56}" y="{bcy + 39}" font-family="{FONT_SANS}" font-size="8.0" font-weight="600" fill="{P5_CARMINE}">Diamond &amp; ruby</text>')
    lines.append(f'<text x="{bcx + 56}" y="{bcy + 50}" font-family="{FONT_SANS}" font-size="7.5" fill="{MUTED}">low-friction pivots</text>')

    lines.append(f'<text x="{qx0}" y="222" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">Elastic spring torque replaces gravity,</text>')
    lines.append(f'<text x="{qx0}" y="234" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">while a bimetallic strip cancels thermal</text>')
    lines.append(f'<text x="{qx0}" y="246" font-family="{FONT_SANS}" font-size="8.5" fill="{INK_SOFT}">expansion—conquering oceanic longitude.</text>')

    lines.append("</svg>")
    return "\n".join(lines)


# =============================================================================
# 5. CH. 2 SPECIMEN OVERLAY: JOHN HARRISON H4 MARINE CHRONOMETER (900 x 620)
# =============================================================================
def build_ch02_harrison_callouts_svg() -> str:
    # Verified directly against pixel coordinate grid of assets/plates/ch02_harrison_h4_specimen.jpg
    callouts = [
        (
            392, 240, 260, 140, 224, "end",
            "JEWELED BALANCE & COCK",
            "Diamond-pallet escapement & ruby",
            "endstones beating 5× every second",
        ),
        (
            386, 368, 260, 336, 224, "end",
            "STEEL-CHAIN FUSEE",
            "Conical pulley equalizes mainspring",
            "torque across a 30-hour sea wind",
        ),
        (
            442, 434, 282, 500, 224, "end",
            "BIMETALLIC CURB",
            "Riveted brass-and-steel strip trims",
            "spring length across heat & frost",
        ),
        (
            470, 214, 628, 140, 666, "start",
            "RUBY PIVOT BEARINGS",
            "Frictionless jewel holes eliminate",
            "thickening oils on ocean voyages",
        ),
        (
            528, 290, 636, 318, 666, "start",
            "REMONTOIRE GEAR TRAIN",
            "Constant-force rewind every 7.5 s",
            "shields balance from gear drag",
        ),
        (
            520, 396, 636, 492, 666, "start",
            "13 CM SEA-WATCH CASE",
            "Lost only 5.1 s over 81 days to",
            "Jamaica—1.25 nautical miles error",
        ),
    ]
    return build_dark_callout_overlay(
        900, 620,
        "Annotated anatomical callouts of John Harrison's H4 marine chronometer movement",
        callouts,
    )


# =============================================================================
# 6. CH. 3 SPECIMEN OVERLAY: STRONTIUM-87 OPTICAL LATTICE CLOCK (900 x 620)
# =============================================================================
def build_ch03_optical_lattice_callouts_svg() -> str:
    # Verified directly against pixel coordinate grid of assets/plates/ch03_optical_lattice_specimen.jpg
    callouts = [
        (
            450, 308, 268, 138, 232, "end",
            "STRONTIUM-87 CLOUD",
            "Thousands of neutral atoms laser-",
            "cooled to microkelvin stillness",
        ),
        (
            346, 362, 260, 320, 232, "end",
            "698 NM CLOCK LASER",
            "Ultra-pure red beam probes the",
            "429 THz optical tick transition",
        ),
        (
            372, 412, 274, 494, 232, "end",
            "ULTRA-HIGH-VACUUM CELL",
            "Octagonal fused-silica chamber",
            "blocks stray air & thermal noise",
        ),
        (
            476, 192, 624, 138, 664, "start",
            "MAGNETIC TRAP COILS",
            "Copper Helmholtz windings confine",
            "atoms during Doppler cooling",
        ),
        (
            500, 276, 630, 314, 664, "start",
            "813 NM MAGIC LATTICE",
            "Standing-wave optical egg carton",
            "traps atoms without shifting ticks",
        ),
        (
            578, 374, 634, 494, 664, "start",
            "PARALLEL READOUT",
            "Averaging thousands of atoms cuts",
            "drift below 1 s in 40 billion yr",
        ),
    ]
    return build_dark_callout_overlay(
        900, 620,
        "Annotated museum cutaway of a Strontium-87 magic-wavelength optical lattice atomic clock",
        callouts,
    )


# =============================================================================
# 7. CH. 3 VISUAL ATLAS: THE 5,000-YEAR PRECISION LADDER (900 x 585)
# =============================================================================
def build_ch03_precision_ladder_svg() -> str:
    W, H = 900, 585
    lines = [
        svg_open(W, H, "Logarithmic precision ladder spanning 5,000 years of horology from sundials to 2026 optical lattice and thorium nuclear clocks"),
    ]

    # Plot frame (clean borderless Tufte L-axes + dual right-hand cosmic-drift axis)
    gx, gy, gw, gh = 76, 36, 650, 472
    rx = gx + gw  # right-hand axis at x = 726 (leaving 174px for human-readable drift equivalents!)

    # Y-axis: log10(fractional instability) from -1 (top) down to -21 (bottom) => 20 orders of magnitude!
    def py(log_err: float) -> float:
        return gy + ((-1.0 - log_err) / 20.0) * gh

    # X-axis: Two clean calibrated time zones separated by a subtle double-hairline scale break
    # Zone 1 (0..42% width): Historical mechanical era mapped smoothly across 1500 BCE -> 1900 CE
    # Zone 2 (46..100% width): Modern quantum era mapped linearly across 1920 -> 2032 CE
    z1_x0, z1_x1 = gx + 12, gx + 278
    z2_x0, z2_x1 = gx + 312, gx + gw - 14

    def px(year: float) -> float:
        if year <= 1900:
            # Piecewise monotonic scale so 1500 BCE, 1088, 1386, 1656, 1761, 1884 spread cleanly!
            anchors = [
                (-1500, 0.00),
                (1088, 0.22),
                (1386, 0.40),
                (1656, 0.62),
                (1761, 0.80),
                (1900, 1.00),
            ]
            for (y0, f0), (y1, f1) in zip(anchors, anchors[1:]):
                if year <= y1:
                    t = (year - y0) / (y1 - y0)
                    return z1_x0 + (f0 + t * (f1 - f0)) * (z1_x1 - z1_x0)
            return z1_x1
        t = (year - 1920.0) / (2032.0 - 1920.0)
        return z2_x0 + t * (z2_x1 - z2_x0)

    # Subtle shaded Cosmological Precision Zone below 1 s / 13.8 Gyr (2.3e-18 => log10 = -17.64)
    y_cosmos = py(-17.64)
    lines.append(f'<rect x="{gx}" y="{y_cosmos:.1f}" width="{gw}" height="{gy + gh - y_cosmos:.1f}" fill="{LINEN}"/>')
    lines.append(f'<line x1="{gx}" y1="{y_cosmos:.1f}" x2="{rx}" y2="{y_cosmos:.1f}" stroke="{P1_BRASS}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    lines.append(
        f'<text x="{gx + 10}" y="{y_cosmos - 6:.1f}" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="0.9" fill="{P1_BRASS}">COSMOLOGICAL THRESHOLD — 1 S DRIFT / 13.787 GYR (AGE OF UNIVERSE)</text>'
    )

    # Horizontal gridlines every 2 orders of magnitude + Left & Right Axis Labels
    drift_equiv = {
        -2: "±15 min / day",
        -4: "±10 sec / day",
        -6: "±0.1 sec / day",
        -8: "1 sec / 3 years",
        -10: "1 sec / 300 years",
        -12: "1 sec / 30,000 yr",
        -14: "1 sec / 3 Myr",
        -16: "1 sec / 300 Myr",
        -18: "1 sec / 30 Gyr",
        -20: "1 sec / 3,000 Gyr",
    }
    for exp in range(-2, -21, -2):
        yy = py(exp)
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{rx}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.75"/>')
        lines.append(f'<line x1="{gx - 5}" y1="{yy:.1f}" x2="{gx}" y2="{yy:.1f}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{gx - 9}" y="{yy + 3.2:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" fill="{INK_SOFT}">{pow10_tspan(exp)}</text>')
        lines.append(f'<line x1="{rx}" y1="{yy:.1f}" x2="{rx + 5}" y2="{yy:.1f}" stroke="{RULE}" stroke-width="0.9"/>')
        col_r = P1_BRASS if exp <= -18 else MUTED
        fw_r = "600" if exp <= -18 else "400"
        lines.append(f'<text x="{rx + 10}" y="{yy + 3.2:.1f}" font-family="{FONT_SANS}" font-size="8.4" font-weight="{fw_r}" fill="{col_r}">{esc(drift_equiv[exp])}</text>')

    # Axis titles
    lines.append(f'<text x="{gx - 8}" y="{gy - 12}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.0" fill="{MUTED}">DRIFT (s/s)</text>')
    lines.append(f'<text x="{rx + 10}" y="{gy - 12}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.0" fill="{MUTED}">EQUIVALENT CLOCK ERROR</text>')

    # Zone headers at top of plot
    lines.append(f'<text x="{(z1_x0 + z1_x1)/2:.1f}" y="{gy - 12}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="1.2" fill="{P1_BRASS}">ASTRONOMICAL &amp; MECHANICAL ERA</text>')
    lines.append(f'<text x="{(z2_x0 + z2_x1)/2:.1f}" y="{gy - 12}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="1.2" fill="{P2_INDIGO}">QUANTUM, OPTICAL &amp; NUCLEAR ERA (1920 – 2030)</text>')

    # Main L-axes & double-hairline scale break
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{z1_x1 + 10:.1f}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(f'<line x1="{z2_x0 - 10:.1f}" y1="{gy + gh}" x2="{rx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')
    # Scale break diagonal slash pair
    bx_mid = (z1_x1 + z2_x0) / 2.0
    lines.append(f'<line x1="{bx_mid - 4:.1f}" y1="{gy}" x2="{bx_mid - 4:.1f}" y2="{gy + gh}" stroke="{RULE}" stroke-width="0.7" stroke-dasharray="3 3"/>')
    lines.append(f'<line x1="{bx_mid + 4:.1f}" y1="{gy}" x2="{bx_mid + 4:.1f}" y2="{gy + gh}" stroke="{RULE}" stroke-width="0.7" stroke-dasharray="3 3"/>')
    for dx_s in [-6, 4]:
        lines.append(f'<line x1="{bx_mid + dx_s - 4:.1f}" y1="{gy + gh + 6}" x2="{bx_mid + dx_s + 4:.1f}" y2="{gy + gh - 6}" stroke="{INK}" stroke-width="1.1"/>')

    # Bottom x-axis tick labels
    x_ticks = [
        (-1500, "1500 BCE"),
        (1088, "1088"),
        (1386, "1386"),
        (1656, "1656"),
        (1761, "1761"),
        (1927, "1927"),
        (1955, "1955"),
        (1980, "1980"),
        (2005, "2005"),
        (2026, "2026"),
    ]
    for yr, lbl in x_ticks:
        tx = px(yr)
        lines.append(f'<line x1="{tx:.1f}" y1="{gy + gh}" x2="{tx:.1f}" y2="{gy + gh + 5}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{tx:.1f}" y="{gy + gh + 18}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{lbl}</text>')

    # Verified horological milestones: (year, log_err, color, title, detail, dx, dy, anchor)
    milestones = [
        (-1500, -1.9, P1_BRASS, "Sundial & Clepsydra", "~15–30 min/day", 10, -12, "start"),
        (1088, -2.9, P1_BRASS, "Su Song Cosmic Engine", "Kaifeng • ~1–2 min/day", -46, 32, "start"),
        (1386, -2.0, MUTED, "Cathedral Turret Clocks", "Verge & foliot • equal hours", 10, -18, "start"),
        (1656, -3.8, P1_BRASS, "Huygens Pendulum", "60× leap • ~15 s → 1 s/day", 14, -10, "start"),
        (1761, -5.6, P1_BRASS, "Harrison H4 Chronometer", "5.1 s in 81 days at sea", -12, 16, "end"),
        (1927, -8.0, SLATE_BLUE, "Quartz Crystal", "Bell Labs • 32,768 Hz", 10, -10, "start"),
        (1955, -9.0, P2_INDIGO, "NPL Caesium-133", "Essen & Parry • 1 s / 300 yr", 12, -10, "start"),
        (1967, -11.5, P2_INDIGO, "SI Second Redefined", "9,192,631,770 Hz", 12, -8, "start"),
        (1999, -15.5, P4_TEAL, "Cs Atomic Fountains", "Laser-cooled • 1 s / 100 Myr", -14, 0, "end"),
        (2015, -17.7, P4_TEAL, "Sr-87 Optical Lattice (2015)", "Passes 13.8 Gyr cosmic age", -44, -22, "end"),
        (2025, -18.09, P5_CARMINE, "JILA / USTC Sr-87 (2024–26)", "8.1 × 10⁻¹⁹ • 1 s / 40 Gyr", -18, 12, "end"),
        (2026.8, -20.2, P6_VIOLET, "Th-229 Nuclear Clock (Oct 2026)", "TU Wien & JILA • target 10⁻²⁰–10⁻²¹", -18, -3, "end"),
    ]

    # Connect precision frontier trajectory (excluding Salisbury regression spike so frontier steps cleanly downward, connecting Salisbury with a subtle dotted spur)
    frontier_pts = []
    for yr, le, *_ in milestones:
        if yr == 1386:
            continue
        frontier_pts.append((px(yr), py(le), yr))

    # Draw solid curve in Zone 1, dashed bridge across scale break, solid curve in Zone 2, dotted projection to Th-229
    z1_pts = [f"{x:.1f},{y:.1f}" for x, y, yr in frontier_pts if yr <= 1900]
    z2_solid = [f"{x:.1f},{y:.1f}" for x, y, yr in frontier_pts if 1900 < yr <= 2025.5]
    lines.append(f'<polyline points="{" ".join(z1_pts)}" fill="none" stroke="{P1_BRASS}" stroke-width="2.0"/>')
    # Bridge across scale break
    p_h4 = [p for p in frontier_pts if p[2] == 1761][0]
    p_qz = [p for p in frontier_pts if p[2] == 1927][0]
    lines.append(f'<line x1="{p_h4[0]:.1f}" y1="{p_h4[1]:.1f}" x2="{p_qz[0]:.1f}" y2="{p_qz[1]:.1f}" stroke="{RULE}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    lines.append(f'<polyline points="{" ".join(z2_solid)}" fill="none" stroke="{P2_INDIGO}" stroke-width="2.2"/>')
    # Projected dashed leap from 2025 Sr-87 to Th-229 nuclear clock target
    p_sr = [p for p in frontier_pts if p[2] == 2025][0]
    p_th = [p for p in frontier_pts if p[2] > 2026][0]
    lines.append(f'<line x1="{p_sr[0]:.1f}" y1="{p_sr[1]:.1f}" x2="{p_th[0]:.1f}" y2="{p_th[1]:.1f}" stroke="{P6_VIOLET}" stroke-width="1.8" stroke-dasharray="4 3"/>')

    # Draw milestone nodes & clean non-overlapping labels
    for yr, le, col, title, detail, dx, dy, anch in milestones:
        mx, my = px(yr), py(le)
        if yr == 1386:
            lines.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="3.6" fill="{PAPER}" stroke="{MUTED}" stroke-width="1.5"/>')
        elif yr >= 2025:
            lines.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="6.8" fill="none" stroke="{col}" stroke-width="1.0" opacity="0.55"/>')
            lines.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4.2" fill="{col}"/>')
        else:
            lines.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4.0" fill="{PAPER}" stroke="{col}" stroke-width="2.0"/>')

        # Hairline tick from dot toward label if offset > 12px
        lx, ly = mx + dx, my + dy
        if math.hypot(dx, dy) > 13:
            ex = lx - (4 if anch == "start" else -4)
            lines.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{ex:.1f}" y2="{ly - 3:.1f}" stroke="{col}" stroke-width="0.7" opacity="0.65"/>')

        lines.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.9" font-weight="700" fill="{col}">{esc(title)}</text>')
        # Replace any superscript minus in detail cleanly with tspan
        if "10⁻¹⁹" in detail:
            det_xml = f'8.1 × {pow10_tspan(-19, "", 6.2, -3.0)} • 1 s / 40 Gyr'
        elif "10⁻²⁰–10⁻²¹" in detail:
            det_xml = f'TU Wien &amp; JILA • target {pow10_tspan(-20, "", 6.2, -3.0)}–{pow10_tspan(-21, "", 6.2, -3.0)}'
        else:
            det_xml = esc(detail)
        lines.append(f'<text x="{lx:.1f}" y="{ly + 11.2:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">{det_xml}</text>')

    # Bottom Oscillator Paradigm Ribbon (4 crisp hairline-topped eras)
    by = 548
    paradigms = [
        (gx, 148, P1_BRASS, "I. SKY & WATER", "Sun shadow & gravity flow"),
        (gx + 162, 162, P1_BRASS, "II. MECHANICAL", "Pendulum & spiral spring"),
        (gx + 338, 178, P2_INDIGO, "III. CRYSTAL & MICROWAVE", "Quartz 32 kHz → Cs 9.2 GHz"),
        (gx + 530, 196, P6_VIOLET, "IV. OPTICAL & NUCLEAR", "Sr-87 429 THz → Th-229 nucleus"),
    ]
    for x0, pw, col, ptitle, psub in paradigms:
        lines.append(f'<line x1="{x0}" y1="{by}" x2="{x0 + pw}" y2="{by}" stroke="{col}" stroke-width="2.0"/>')
        lines.append(f'<text x="{x0}" y="{by + 14}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.0" fill="{col}">{esc(ptitle)}</text>')
        lines.append(f'<text x="{x0}" y="{by + 26}" font-family="{FONT_SANS}" font-size="7.9" fill="{MUTED}">{esc(psub)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    svgs = {
        "p0_five_faces.svg": build_p0_five_faces_svg(),
        "p1_ladder_locator.svg": build_p1_ladder_locator_svg(),
        "ch01_analemma_eot.svg": build_ch01_analemma_eot_svg(),
        "ch02_escapement_mechanics.svg": build_ch02_escapement_mechanics_svg(),
        "ch02_harrison_callouts.svg": build_ch02_harrison_callouts_svg(),
        "ch03_optical_lattice_callouts.svg": build_ch03_optical_lattice_callouts_svg(),
        "ch03_precision_ladder.svg": build_ch03_precision_ladder_svg(),
    }
    for name, content in svgs.items():
        write_svg(name, content)


if __name__ == "__main__":
    main()
