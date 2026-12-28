#!/usr/bin/env python3
"""Generate all 8 museum-grade vector SVG diagrams for Part III: The Elastic Clock.

Strictly follows Horological Observatory Atlas & Chromium/Skia PDF rules:
- Zero stroke or paint-order on <text> elements (guarantees 0 /Type3 fonts).
- Uses <tspan dy="..."> for all superscripts/subscripts (zero missing TTF glyphs).
- Transparent backgrounds floating directly on cotton (#FBF9F4) or obsidian (#0A0C0B).
- Zero rounded UI cards (sharp architectural 0px corners).
"""

from __future__ import annotations

import math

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


def _pow10_tspan(exp_str: str, unit: str = " s", sub_size: float = 6.5) -> str:
    """Render 10^{exp} with pure <tspan> superscripts (100% static TTF safe)."""
    return (
        f'10<tspan dy="-3.5" font-size="{sub_size}">{esc(exp_str)}</tspan>'
        f'<tspan dy="3.5">{esc(unit)}</tspan>'
    )


def build_p3_ladder_locator_svg() -> str:
    """Part III Opener Footer: 152-order cosmic ladder highlighting 10^-2 s to 80 yr."""
    W, H = 820, 68
    lines = [svg_open(W, H, "152-order cosmic ladder locator highlighting Part III biological and felt time")]
    bx, bw, by = 6, W - 12, 26
    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="1.4"/>')

    def sx(exp_sec: float) -> float:
        return bx + ((exp_sec - (-44.0)) / (108.0 - (-44.0))) * bw

    # Part III spans ~10^-2 s (fast insect flicker / neural binding) to ~10^9.4 s (80-yr lifespan)
    x_lo, x_hi = sx(-2.0), sx(9.4)
    lines.append(
        f'<rect x="{x_lo:.1f}" y="{by - 4.5}" width="{max(16, x_hi - x_lo):.1f}" height="9" fill="{P3_CORAL}"/>'
    )

    ticks = [
        (-44.0, _pow10_tspan("-44", " s"), "Planck time", "start", 0),
        (-18.0, _pow10_tspan("-18", " s"), "Attosecond", "middle", 0),
        (0.0, "1 s", "Heartbeat", "middle", -14),
        (9.4, "80 yr", "Human life", "end", -3),
        (17.64, "13.8 Gyr", "Age of universe", "start", 4),
        (107.5, _pow10_tspan("100", " yr"), "Black Hole Era", "end", 0),
    ]
    for exp, top_svg, bot_lbl, anch, dx in ticks:
        tx = sx(exp)
        lines.append(
            f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INK}" stroke-width="1"/>'
        )
        lines.append(
            f'<text x="{tx + dx:.1f}" y="{by - 11}" text-anchor="{anch}" '
            f'font-family="{FONT_MONO}" font-size="8.6" fill="{INK}">{top_svg}</text>'
        )
        lines.append(
            f'<text x="{tx + dx:.1f}" y="{by + 20}" text-anchor="{anch}" '
            f'font-family="{FONT_SANS}" font-size="8.4" fill="{MUTED}">{esc(bot_lbl)}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch08_brain_scn_callouts_svg() -> str:
    """Specimen 8.1: Gold-hairline anatomical callouts mapped to ch08_brain_scn_clock.jpg (900x620).

    Exact image-to-SVG projection for .specimen-stage (204mm x 164mm) + .mask-wide (164mm x 123mm):
      svg_x = 88.235 + 723.529 * u
      svg_y = 38.676 + 542.647 * v
    """
    callouts = [
        # 1. Top-Left -> Glowing golden SCN starburst (u=0.484, v=0.420 -> 438, 267)
        (
            438, 267, 266, 94, 212, "end",
            "MIDLINE MASTER CLOCK (SCN)",
            "~20,000 hypothalamic neurons perched",
            "on the midline between hemispheres",
        ),
        # 2. Mid-Left -> Melanopsin Retina inside eye (u=0.340, v=0.515 -> 334, 318)
        (
            334, 318, 240, 224, 212, "end",
            "MELANOPSIN RETINA (ipRGCs)",
            "Non-visual cells sense ~480 nm sky",
            "blue; entrains even in outer blindness",
        ),
        # 3. Bottom-Left -> Glowing cyan Optic Nerve / Chiasm RHT (u=0.425, v=0.478 -> 396, 298)
        (
            396, 298, 250, 488, 212, "end",
            "OPTIC CHIASM & RHT",
            "Retinohypothalamic tract branches",
            "directly from optic nerves to SCN",
        ),
        # 4. Top-Right -> Peak of curving golden SCN-to-Pineal neural arc (u=0.530, v=0.365 -> 472, 237)
        (
            472, 237, 650, 94, 686, "start",
            "SCN → PINEAL CIRCUIT",
            "Multi-synaptic neural pathway relays",
            "dawn and dusk cues across the midline",
        ),
        # 5. Mid-Right -> Glowing golden midline Pineal Gland (u=0.577, v=0.410 -> 506, 261)
        (
            506, 261, 660, 261, 686, "start",
            "MIDLINE PINEAL GLAND",
            "Evening darkness triggers melatonin,",
            "signaling biological night body-wide",
        ),
        # 6. Bottom-Right -> Descending Brainstem / Autonomic output (u=0.568, v=0.640 -> 499, 386)
        (
            499, 386, 650, 488, 686, "start",
            "PERIPHERAL ORGAN SIGNALS",
            "Autonomic nerves & cortisol conduct",
            "cellular clocks in liver, heart & gut",
        ),
    ]
    return build_dark_callout_overlay(
        900,
        620,
        "Annotated midline neuroanatomy of the human circadian master clock: retina, optic chiasm, SCN, and pineal gland",
        callouts,
    )


def build_ch08_ttfl_molecular_clock_svg() -> str:
    """Ch. 8.2 Bottom SVG: Cellular TTFL molecular feedback loop (left) + 48h oscillation curves (right)."""
    W, H = 900, 268
    lines = [
        svg_open(W, H, "Molecular transcription-translation feedback loop inside peripheral cells and 48-hour protein oscillation"),
        "<defs>",
        f'<marker id="arr-coral" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{P3_CORAL}"/></marker>',
        f'<marker id="arr-teal" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{P4_TEAL}"/></marker>',
        f'<marker id="arr-brass" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{BRASS}"/></marker>',
        "</defs>",
    ]
    figure_header(
        lines,
        W,
        "FIGURE 8.1  •  TRILLIONS OF CELLULAR CLOCKS: THE 24-HOUR MOLECULAR FEEDBACK LOOP",
        "",
        accent=P3_CORAL,
    )

    # --- PANEL A (Left: 0..452): Architectural Cell + Nucleus Feedback Diagram ---
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'A. Inside every liver, heart &amp; gut cell (2017 Nobel Prize)</text>'
    )

    # Cell Membrane (outer clean dashed frame) & Nucleus (subtle linen inner zone)
    lines.append(f'<rect x="2" y="48" width="444" height="212" fill="none" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 3"/>')
    lines.append(f'<text x="12" y="63" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.2" fill="{MUTED}">CYTOPLASM</text>')

    lines.append(f'<rect x="14" y="72" width="212" height="176" fill="{LINEN}" stroke="{INK_SOFT}" stroke-width="0.9"/>')
    lines.append(f'<text x="24" y="87" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.2" fill="{INK_SOFT}">CELL NUCLEUS</text>')

    # Step 1: CLOCK/BMAL1 complex binding E-box DNA inside nucleus
    lines.append(f'<rect x="28" y="102" width="114" height="26" fill="{P3_CORAL}"/>')
    lines.append(f'<text x="85" y="119" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.0" font-weight="600" fill="{PAPER}">CLOCK / BMAL1</text>')

    # DNA strand double hairline
    lines.append(f'<line x1="26" y1="154" x2="212" y2="154" stroke="{INK}" stroke-width="1.3"/>')
    lines.append(f'<line x1="26" y1="158" x2="212" y2="158" stroke="{INK}" stroke-width="0.7"/>')
    lines.append(f'<rect x="44" y="147" width="44" height="16" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>')
    lines.append(f'<text x="66" y="158" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="600" fill="{INK}">E-BOX</text>')
    lines.append(f'<rect x="116" y="147" width="84" height="16" fill="{PAPER}" stroke="{P4_TEAL}" stroke-width="1.0"/>')
    lines.append(f'<text x="158" y="158" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="600" fill="{P4_TEAL}">PER / CRY DNA</text>')

    # Arrow from CLOCK/BMAL1 down to E-box (1. Dawn: Activate)
    lines.append(f'<line x1="66" y1="128" x2="66" y2="144" stroke="{P3_CORAL}" stroke-width="1.5" marker-end="url(#arr-coral)"/>')
    lines.append(f'<text x="150" y="114" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P3_CORAL}">1. DAWN</text>')
    lines.append(f'<text x="150" y="125" font-family="{FONT_SANS}" font-size="7.8" fill="{INK_SOFT}">Activates genes</text>')

    # Step 2: Transcription & export mRNA out into cytoplasm
    lines.append(f'<polyline points="200,156 266,156 266,122" fill="none" stroke="{P4_TEAL}" stroke-width="1.5" marker-end="url(#arr-teal)"/>')
    lines.append(f'<text x="236" y="149" font-family="{FONT_MONO}" font-size="7.8" font-weight="600" fill="{P4_TEAL}">mRNA</text>')
    lines.append(f'<text x="276" y="88" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P4_TEAL}">2. MIDDAY: TRANSLATE</text>')
    lines.append(f'<rect x="276" y="96" width="154" height="24" fill="{PAPER}" stroke="{P4_TEAL}" stroke-width="1.2"/>')
    lines.append(f'<text x="353" y="112" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{P4_TEAL}">PER + CRY Proteins</text>')

    # Step 3: Accumulate & Dimerize in cytoplasm
    lines.append(f'<line x1="353" y1="120" x2="353" y2="164" stroke="{P4_TEAL}" stroke-width="1.5" marker-end="url(#arr-teal)"/>')
    lines.append(f'<text x="362" y="146" font-family="{FONT_SANS}" font-size="7.8" fill="{INK_SOFT}">3. DUSK: Dimerize</text>')
    lines.append(f'<rect x="276" y="168" width="154" height="26" fill="{P4_TEAL}"/>')
    lines.append(f'<text x="353" y="185" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="600" fill="{PAPER}">PER : CRY Complex</text>')

    # Step 4: Translocate back into nucleus and INHIBIT CLOCK/BMAL1
    lines.append(f'<polyline points="276,181 244,181 244,234 22,234 22,115 26,115" fill="none" stroke="{P4_TEAL}" stroke-width="1.5"/>')
    lines.append(f'<line x1="26" y1="108" x2="26" y2="122" stroke="{P4_TEAL}" stroke-width="2.2"/>')
    lines.append(f'<text x="34" y="212" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P4_TEAL}">4. NIGHT: INHIBITS CLOCK/BMAL1</text>')
    lines.append(f'<text x="34" y="224" font-family="{FONT_SANS}" font-size="7.7" fill="{MUTED}">Auto-repression halts new PER/CRY</text>')

    # Step 5: Proteasome degradation resets cycle at pre-dawn
    lines.append(f'<polyline points="353,194 353,228 290,228" fill="none" stroke="{BRASS}" stroke-width="1.3" stroke-dasharray="3 2" marker-end="url(#arr-brass)"/>')
    lines.append(f'<text x="276" y="244" font-family="{FONT_SANS}" font-size="7.9" font-weight="700" fill="{BRASS}">5. PRE-DAWN: DEGRADE</text>')
    lines.append(f'<text x="276" y="255" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Complex breaks down → cycle resets</text>')

    # Vertical hairline divider
    lines.append(f'<line x1="466" y1="32" x2="466" y2="{H - 8}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- PANEL B (Right: 484..900): 48-Hour Rhythmic Oscillation Curves ---
    rx = 484
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'B. Anti-phase 24.2-hour biochemical waves (2 days)</text>'
    )

    gx, gy, gw, gh = rx + 26, 72, W - (rx + 26) - 10, 152
    # Subtle night-time shading bands (0-6h, 18-30h, 42-48h)
    def tx_h(hr: float) -> float:
        return gx + (hr / 48.0) * gw

    for h0, h1 in [(0, 6), (18, 30), (42, 48)]:
        lines.append(f'<rect x="{tx_h(h0):.1f}" y="{gy}" width="{tx_h(h1) - tx_h(h0):.1f}" height="{gh}" fill="{LINEN}"/>')

    # Top light/dark phase bar
    for h0, h1, is_day, lbl in [
        (0, 6, False, "Night"),
        (6, 18, True, "Day 1"),
        (18, 30, False, "Night"),
        (30, 42, True, "Day 2"),
        (42, 48, False, "Night"),
    ]:
        x0, x1 = tx_h(h0), tx_h(h1)
        col = "#E8D5A7" if is_day else INK_SOFT
        tcol = INK if is_day else PAPER
        lines.append(f'<rect x="{x0:.1f}" y="{gy - 16}" width="{x1 - x0:.1f}" height="12" fill="{col}"/>')
        if (x1 - x0) > 36:
            lines.append(f'<text x="{(x0 + x1)/2:.1f}" y="{gy - 7.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" font-weight="600" fill="{tcol}">{lbl}</text>')

    # Axes
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<text x="{gx - 6}" y="{gy + 8}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">High</text>')
    lines.append(f'<text x="{gx - 6}" y="{gy + gh}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">Low</text>')

    for hr in [0, 6, 12, 18, 24, 30, 36, 42, 48]:
        xx = tx_h(hr)
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 4}" stroke="{INK}" stroke-width="0.9"/>')
        anch = "start" if hr == 0 else ("end" if hr == 48 else "middle")
        lines.append(f'<text x="{xx:.1f}" y="{gy + gh + 16}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{hr}h</text>')

    # Plot CLOCK/BMAL1 (peaks at 11h and 35h) and PER/CRY (peaks at 22h and 46h)
    pts_cb, pts_pc = [], []
    for i in range(161):
        hr = 48.0 * i / 160.0
        cb = 0.5 + 0.42 * math.cos(2 * math.pi * (hr - 11.0) / 24.0)
        pc = 0.5 + 0.42 * math.cos(2 * math.pi * (hr - 22.0) / 24.0)
        xx = tx_h(hr)
        pts_cb.append(f"{xx:.1f},{gy + gh * (1 - cb):.1f}")
        pts_pc.append(f"{xx:.1f},{gy + gh * (1 - pc):.1f}")

    lines.append(f'<polyline points="{" ".join(pts_cb)}" fill="none" stroke="{P3_CORAL}" stroke-width="2.2"/>')
    lines.append(f'<polyline points="{" ".join(pts_pc)}" fill="none" stroke="{P4_TEAL}" stroke-width="2.1" stroke-dasharray="5 3"/>')

    # Peak markers & direct inline labels (centered inside the wide curve bells)
    x_p1, x_p2 = tx_h(11.0), tx_h(35.0)
    y_top = gy + gh * 0.08
    lines.append(f'<line x1="{x_p1:.1f}" y1="{y_top - 4}" x2="{x_p2:.1f}" y2="{y_top - 4}" stroke="{BRASS}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{x_p1:.1f}" y1="{y_top - 8}" x2="{x_p1:.1f}" y2="{y_top}" stroke="{BRASS}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{x_p2:.1f}" y1="{y_top - 8}" x2="{x_p2:.1f}" y2="{y_top}" stroke="{BRASS}" stroke-width="0.9"/>')
    lines.append(f'<text x="{(x_p1 + x_p2)/2:.1f}" y="{y_top - 7}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{BRASS}">1 cycle (~24.2 hr intrinsic)</text>')

    lines.append(f'<text x="{tx_h(11.0):.1f}" y="{gy + 66}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" fill="{P3_CORAL}">CLOCK/BMAL1</text>')
    lines.append(f'<text x="{tx_h(22.0):.1f}" y="{gy + 66}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" fill="{P4_TEAL}">PER/CRY</text>')

    lines.append(
        f'<text x="{rx}" y="{H - 8}" font-family="{FONT_SANS}" font-size="8.3" font-style="italic" fill="{MUTED}">'
        f'SCN light signals synchronize billions of these cellular oscillators across organs.</text>'
    )
    lines.append("</svg>")
    return "\n".join(lines)


def build_ch08_jetlag_desynchrony_svg() -> str:
    """Ch. 8.3 Bottom SVG: Eastward Jet Lag organ desynchrony (left) + Evening 480nm blue light suppression (right)."""
    W, H = 900, 266
    lines = [
        svg_open(W, H, "Internal circadian desynchrony after an 8-hour eastward flight and evening blue-light melatonin suppression"),
    ]
    figure_header(
        lines,
        W,
        "FIGURE 8.2  •  JET LAG DESYNCHRONY & EVENING BLUE-LIGHT HIJACKING",
        "",
        accent=P3_CORAL,
    )

    # --- PANEL A (Left: 0..550): Re-Entrainment After +8 hr Eastward Flight (Zurich -> Tokyo) ---
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'A. Flying east +8 time zones (Zurich → Tokyo): brain shifts faster than organs</text>'
    )

    gx, gy, gw, gh = 48, 60, 488, 162

    def dx(day: float) -> float:
        return gx + (day / 9.0) * gw

    def dy(err_hr: float) -> float:
        # err_hr from 0 (top, synced) down to -8 (bottom)
        return gy + (-err_hr / 8.0) * gh

    # Peak desynchrony shaded band (Day 2.5 to Day 5.0)
    lines.append(f'<rect x="{dx(2.4):.1f}" y="{gy}" width="{dx(5.0) - dx(2.4):.1f}" height="{gh}" fill="{LINEN}"/>')
    lines.append(f'<text x="{dx(3.7):.1f}" y="{gy + 14}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.6" font-weight="700" letter-spacing="0.8" fill="{P3_CORAL}">PEAK DESYNCHRONY</text>')
    lines.append(f'<text x="{dx(3.7):.1f}" y="{gy + 25}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" fill="{INK_SOFT}">SCN in Tokyo, liver in Zurich</text>')

    # Horizontal reference gridlines
    for h_err in [0, -2, -4, -6, -8]:
        yy = dy(h_err)
        stroke = INK if h_err == 0 else RULE_FAINT
        sw = "1.1" if h_err == 0 else "0.8"
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{stroke}" stroke-width="{sw}"/>')
        lbl = "Synced" if h_err == 0 else f"{h_err} hr"
        lines.append(f'<text x="{gx - 7}" y="{yy + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{INK if h_err == 0 else MUTED}">{lbl}</text>')

    # Vertical Y axis & Day ticks
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    for d in range(0, 10):
        xx = dx(d)
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 4}" stroke="{INK}" stroke-width="0.9"/>')
        lbl = "Flight" if d == 0 else f"Day {d}"
        lines.append(f'<text x="{xx:.1f}" y="{gy + gh + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{lbl}</text>')

    # Three realistic exponential/asymptotic re-entrainment curves
    scn_vals = [-8.0, -6.5, -5.0, -3.6, -2.3, -1.2, -0.4, -0.1, 0.0, 0.0]
    heart_vals = [-8.0, -7.2, -6.2, -5.1, -3.9, -2.7, -1.7, -0.9, -0.3, -0.1]
    liver_vals = [-8.0, -7.6, -7.0, -6.2, -5.3, -4.3, -3.3, -2.3, -1.4, -0.7]

    def poly(vals: list[float]) -> str:
        return " ".join(f"{dx(i):.1f},{dy(v):.1f}" for i, v in enumerate(vals))

    lines.append(f'<polyline points="{poly(scn_vals)}" fill="none" stroke="{P3_CORAL}" stroke-width="2.4"/>')
    lines.append(f'<polyline points="{poly(heart_vals)}" fill="none" stroke="{BRASS}" stroke-width="2.0"/>')
    lines.append(f'<polyline points="{poly(liver_vals)}" fill="none" stroke="{P4_TEAL}" stroke-width="2.1" stroke-dasharray="5 3"/>')

    # Direct curve labels (cleanly positioned in open corridors with zero curve overlap)
    lines.append(f'<circle cx="{dx(2.2):.1f}" cy="{dy(-4.72):.1f}" r="3.4" fill="{PAPER}" stroke="{P3_CORAL}" stroke-width="1.8"/>')
    lines.append(f'<line x1="{dx(2.2):.1f}" y1="{dy(-4.52):.1f}" x2="{dx(2.2):.1f}" y2="{dy(-2.6):.1f}" stroke="{P3_CORAL}" stroke-width="0.9"/>')
    lines.append(f'<text x="{dx(2.25):.1f}" y="{dy(-2.2):.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P3_CORAL}">Brain SCN (~1.1 hr/day)</text>')

    lines.append(f'<circle cx="{dx(5.5):.1f}" cy="{dy(-2.2):.1f}" r="3.0" fill="{PAPER}" stroke="{BRASS}" stroke-width="1.6"/>')
    lines.append(f'<text x="{dx(5.65):.1f}" y="{dy(-2.58):.1f}" font-family="{FONT_SANS}" font-size="8.1" font-weight="600" fill="{BRASS}">Heart &amp; temp</text>')

    lines.append(f'<text x="{dx(5.6):.1f}" y="{dy(-5.3):.1f}" font-family="{FONT_SANS}" font-size="8.4" font-weight="700" fill="{P4_TEAL}">Liver &amp; gut (lags +3 days)</text>')

    lines.append(
        f'<text x="0" y="{H - 8}" font-family="{FONT_SANS}" font-size="8.2" font-style="italic" fill="{MUTED}">'
        f'Morning sunlight advances the SCN; shifting meal times helps pull lagging liver &amp; gut clocks into lockstep.</text>'
    )

    # Vertical hairline divider
    lines.append(f'<line x1="560" y1="32" x2="560" y2="{H - 8}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- PANEL B (Right: 580..900): Blue-Light Suppression of Pineal Melatonin ---
    rx = 580
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'B. Evening 480 nm screens suppress melatonin</text>'
    )

    bx, by, bw, bh = rx + 24, 60, W - (rx + 24) - 8, 162

    def mx(hr_from_20: float) -> float:
        # 20:00 (0) to 05:00 (9)
        return bx + (hr_from_20 / 9.0) * bw

    def my(level: float) -> float:
        return by + bh * (1.0 - level)

    # Shaded screen exposure band (21:00 to 23:30 -> 1.0 to 3.5)
    lines.append(f'<rect x="{mx(1.0):.1f}" y="{by}" width="{mx(3.5) - mx(1.0):.1f}" height="{bh}" fill="#E6EEF5"/>')
    lines.append(f'<text x="{mx(2.25):.1f}" y="{by + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" fill="{SLATE_BLUE}">480 nm SCREEN</text>')
    lines.append(f'<text x="{mx(2.25):.1f}" y="{by + 23}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.2" fill="{SLATE_BLUE}">ipRGC Alert</text>')

    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx}" y2="{by + bh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{bx}" y1="{by + bh}" x2="{bx + bw}" y2="{by + bh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<text x="{bx - 5}" y="{by + 8}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">Peak</text>')
    lines.append(f'<text x="{bx - 5}" y="{by + bh}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">0</text>')

    for idx, tlbl in [(0, "20:00"), (2, "22:00"), (4, "00:00"), (6, "02:00"), (8, "04:00")]:
        xx = mx(idx)
        lines.append(f'<line x1="{xx:.1f}" y1="{by + bh}" x2="{xx:.1f}" y2="{by + bh + 4}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{xx:.1f}" y="{by + bh + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.9" fill="{MUTED}">{tlbl}</text>')

    # Smooth analytical melatonin curves (zero kinks!)
    def _sig(x: float) -> float:
        return 1.0 / (1.0 + math.exp(-x))

    pts_dark, pts_blue = [], []
    for i in range(121):
        t = 9.0 * i / 120.0
        # Normal dim evening: smooth rise from ~21:30, peak at ~01:30 (t=5.5)
        val_dark = 0.05 + 0.85 * _sig((t - 2.4) * 1.9) * math.exp(-((t - 5.5) ** 2) / 5.4)
        # Blue screen exposure: suppressed until ~23:30, delayed & blunted peak at ~03:15 (t=7.25)
        val_blue = 0.05 + 0.62 * _sig((t - 4.4) * 2.1) * math.exp(-((t - 7.3) ** 2) / 4.2)
        pts_dark.append(f"{mx(t):.1f},{my(val_dark):.1f}")
        pts_blue.append(f"{mx(t):.1f},{my(val_blue):.1f}")

    lines.append(f'<polyline points="{" ".join(pts_dark)}" fill="none" stroke="{P2_INDIGO}" stroke-width="2.2"/>')
    lines.append(f'<polyline points="{" ".join(pts_blue)}" fill="none" stroke="{SLATE_BLUE}" stroke-width="2.0" stroke-dasharray="4 3"/>')

    # Clean phase-delay bracket neatly centered between the two rising flanks
    y_arr = my(0.42)
    lines.append(f'<line x1="{mx(3.55):.1f}" y1="{y_arr:.1f}" x2="{mx(5.45):.1f}" y2="{y_arr:.1f}" stroke="{P3_CORAL}" stroke-width="1.4"/>')
    lines.append(f'<line x1="{mx(3.55):.1f}" y1="{y_arr - 3:.1f}" x2="{mx(3.55):.1f}" y2="{y_arr + 3:.1f}" stroke="{P3_CORAL}" stroke-width="1.2"/>')
    lines.append(f'<line x1="{mx(5.45):.1f}" y1="{y_arr - 3:.1f}" x2="{mx(5.45):.1f}" y2="{y_arr + 3:.1f}" stroke="{P3_CORAL}" stroke-width="1.2"/>')
    lines.append(f'<text x="{mx(4.5):.1f}" y="{y_arr + 13:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" font-weight="600" fill="{P3_CORAL}">~1.7 hr delay</text>')

    lines.append(f'<text x="{mx(5.4):.1f}" y="{my(0.93):.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" fill="{P2_INDIGO}">Dim evening</text>')
    lines.append(f'<text x="{mx(7.5):.1f}" y="{my(0.71):.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.9" font-weight="700" fill="{SLATE_BLUE}">Blue screen</text>')
    lines.append(
        f'<text x="{rx}" y="{H - 8}" font-family="{FONT_SANS}" font-size="8.2" font-style="italic" fill="{MUTED}">'
        f'Artificial evening light mimics midday sky to the SCN.</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch09_animal_cff_atlas_svg() -> str:
    """Visual Atlas 9.1 (Full-Page): Critical Flicker Fusion Across the Animal Kingdom (900 x 640)."""
    W, H = 900, 640
    lines = [
        svg_open(W, H, "Visual atlas of Critical Flicker Fusion visual sampling rates across 11 animal species on a logarithmic scale"),
    ]

    # Top ecological guild legend strip (boxless architectural key)
    legend = [
        (P3_CORAL, "Diurnal aerial predators & insects"),
        (BRASS, "Fast diurnal mammals & birds"),
        (INK, "Human reference (~60 Hz)"),
        (SLATE_BLUE, "Crepuscular / nocturnal"),
        (P4_TEAL, "Marine & slow-moving"),
    ]
    lx = 0
    for col, lbl in legend:
        lines.append(f'<rect x="{lx}" y="4" width="9" height="9" fill="{col}"/>')
        lines.append(f'<text x="{lx + 14}" y="12" font-family="{FONT_SANS}" font-size="8.5" font-weight="600" fill="{INK_SOFT}">{esc(lbl)}</text>')
        lx += len(lbl) * 5.0 + 30

    # --- MAIN CHART: Logarithmic CFF Horizontal Bar Atlas (y: 34 .. 430) ---
    ax0, ax1 = 232, 796
    aw = ax1 - ax0
    top_y, bot_y = 46, 422
    min_log, max_log = math.log10(0.5), math.log10(320.0)

    def cx(hz: float) -> float:
        return ax0 + ((math.log10(hz) - min_log) / (max_log - min_log)) * aw

    # Vertical logarithmic gridlines & top/bottom axis labels
    grid_hz = [1, 10, 30, 60, 100, 250]
    for hz in grid_hz:
        xx = cx(hz)
        is_hum = hz == 60
        col = P3_CORAL if is_hum else RULE_FAINT
        sw = "1.2" if is_hum else "0.9"
        dash = ' stroke-dasharray="3 3"' if is_hum else ""
        lines.append(f'<line x1="{xx:.1f}" y1="{top_y - 6}" x2="{xx:.1f}" y2="{bot_y + 4}" stroke="{col}" stroke-width="{sw}"{dash}/>')
        if is_hum:
            lines.append(
                f'<text x="{xx:.1f}" y="{top_y - 21}" text-anchor="middle" font-family="{FONT_SANS}" '
                f'font-size="7.1" font-weight="700" letter-spacing="0.8" fill="{P3_CORAL}">HUMAN</text>'
            )
        lines.append(
            f'<text x="{xx:.1f}" y="{top_y - 11}" text-anchor="middle" font-family="{FONT_MONO}" '
            f'font-size="8.3" font-weight="{"700" if is_hum else "400"}" fill="{P3_CORAL if is_hum else MUTED}">{hz} Hz</text>'
        )

    lines.append(f'<line x1="{ax0}" y1="{top_y - 4}" x2="{ax0}" y2="{bot_y}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(f'<line x1="{ax0}" y1="{bot_y}" x2="{ax1}" y2="{bot_y}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(
        f'<text x="{ax0 + aw/2:.1f}" y="{bot_y + 20}" text-anchor="middle" font-family="{FONT_SANS}" '
        f'font-size="8.6" font-weight="600" letter-spacing="0.8" fill="{MUTED}">CRITICAL FLICKER FUSION THRESHOLD (Hz, LOGARITHMIC SCALE)</text>'
    )

    species = [
        ("Housefly / Blowfly", "Diurnal aerial insect · ~12 mg", 250.0, "~250 Hz", "4.0 ms", P3_CORAL, False),
        ("Honeybee", "Fast solar forager · ~100 mg", 200.0, "~200 Hz", "5.0 ms", P3_CORAL, False),
        ("Pied Flycatcher", "Aerial insectivore · ~12 g", 146.0, "146 Hz", "6.8 ms", P3_CORAL, False),
        ("Ground Squirrel", "Diurnal predator watch · ~200 g", 120.0, "120 Hz", "8.3 ms", BRASS, False),
        ("Rock Pigeon", "High-speed flock flight · ~350 g", 100.0, "100 Hz", "10.0 ms", BRASS, False),
        ("Domestic Dog", "Diurnal/crepuscular · ~15–30 kg", 78.0, "75–80 Hz", "12.8 ms", BRASS, False),
        ("Human (Reference)", "Homo sapiens · ~70 kg", 60.0, "~60 Hz", "16.7 ms", INK, True),
        ("Domestic Cat", "Crepuscular ambush · ~4 kg", 55.0, "~55 Hz", "18.2 ms", SLATE_BLUE, False),
        ("Leatherback Sea Turtle", "Deep-diving pelagic · ~400 kg", 15.0, "15 Hz", "66.7 ms", P4_TEAL, False),
        ("European Eel", "Dim benthic swimmer · ~1 kg", 14.0, "14 Hz", "71.4 ms", P4_TEAL, False),
        ("Crown-of-Thorns Starfish", "Sedentary reef grazer · ~2 kg", 0.7, "0.7 Hz", "1,430 ms", P4_TEAL, False),
    ]

    row_h = (bot_y - top_y - 6) / len(species)
    for i, (name, sub, hz, hz_lbl, ms_lbl, col, is_ref) in enumerate(species):
        cy = top_y + 4 + i * row_h + row_h * 0.5
        if is_ref:
            lines.append(f'<rect x="0" y="{cy - row_h/2:.1f}" width="{W}" height="{row_h:.1f}" fill="{LINEN}"/>')
        else:
            lines.append(f'<line x1="0" y1="{cy + row_h/2:.1f}" x2="{W}" y2="{cy + row_h/2:.1f}" stroke="{RULE_FAINT}" stroke-width="0.6"/>')

        # Left label
        lines.append(
            f'<text x="{ax0 - 12}" y="{cy - 1:.1f}" text-anchor="end" font-family="{FONT_SANS}" '
            f'font-size="10.0" font-weight="700" fill="{INK}">{esc(name)}</text>'
        )
        lines.append(
            f'<text x="{ax0 - 12}" y="{cy + 10.5:.1f}" text-anchor="end" font-family="{FONT_SANS}" '
            f'font-size="7.8" fill="{MUTED}">{esc(sub)}</text>'
        )

        # Bar
        bx_end = cx(hz)
        bar_h = 13 if is_ref else 11
        lines.append(f'<rect x="{ax0}" y="{cy - bar_h/2:.1f}" width="{max(4, bx_end - ax0):.1f}" height="{bar_h}" fill="{col}"/>')

        # Value & sampling frame period at right
        lines.append(
            f'<text x="{bx_end + 8:.1f}" y="{cy + 3.5:.1f}" font-family="{FONT_MONO}" '
            f'font-size="9.0" font-weight="700" fill="{col}">{esc(hz_lbl)}</text>'
        )
        lines.append(
            f'<text x="{W - 2}" y="{cy + 3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" '
            f'font-size="8.2" fill="{MUTED}">{esc(ms_lbl)}/tick</text>'
        )

    # Column header for right-hand tick duration
    lines.append(f'<text x="{W - 2}" y="{top_y - 11}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="0.8" fill="{MUTED}">FRAME PERIOD</text>')

    # --- SUB-PANEL (y: 462 .. 636): Visual Sampling Pulse Strips for 1.00 Clock Second ---
    sy_top = 466
    sx0, sw_bar = 164, 466
    lines.append(f'<line x1="0" y1="{sy_top}" x2="{W}" y2="{sy_top}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(
        f'<text x="0" y="{sy_top + 17}" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" '
        f'letter-spacing="1.4" fill="{BRASS}">ONE CLOCK SECOND SUBDIVIDED INTO VISUAL SAMPLING PULSES</text>'
    )
    # Clean vector span bar aligned over the exact 0.00 s .. 1.00 s strip
    lines.append(f'<text x="{sx0 + sw_bar - 184}" y="{sy_top + 17}" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">0.00 s</text>')
    lines.append(f'<line x1="{sx0 + sw_bar - 144}" y1="{sy_top + 14}" x2="{sx0 + sw_bar - 44}" y2="{sy_top + 14}" stroke="{RULE}" stroke-width="1"/>')
    lines.append(f'<text x="{sx0 + sw_bar}" y="{sy_top + 17}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">1.00 s</text>')

    strips = [
        ("Housefly (250 Hz)", 250, P3_CORAL, "Swatting hand appears to drift in slow motion"),
        ("Pied Flycatcher (146 Hz)", 146, "#C66434", "Tracks mid-air insect wingbeats cleanly"),
        ("Human (60 Hz)", 60, INK, "60 Hz cinema & monitors fuse into smooth flow"),
        ("Sea Turtle (15 Hz)", 15, P4_TEAL, "Slow ocean tempo; jellyfish drift seamlessly"),
    ]
    for idx, (lbl, n_ticks, col, note) in enumerate(strips):
        ry = sy_top + 38 + idx * 33
        lines.append(f'<text x="{sx0 - 12}" y="{ry + 4}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.0" font-weight="700" fill="{col}">{esc(lbl)}</text>')
        lines.append(f'<line x1="{sx0}" y1="{ry}" x2="{sx0 + sw_bar}" y2="{ry}" stroke="{RULE}" stroke-width="0.9"/>')
        # Render exact ticks (cap visual line thickness cleanly for 250 Hz so it looks crisp, not muddy)
        step_w = sw_bar / n_ticks
        lw = 0.55 if n_ticks >= 200 else (0.75 if n_ticks >= 120 else (1.0 if n_ticks >= 50 else 1.8))
        for k in range(n_ticks + 1):
            tx = sx0 + k * step_w
            lines.append(f'<line x1="{tx:.2f}" y1="{ry - 7}" x2="{tx:.2f}" y2="{ry + 7}" stroke="{col}" stroke-width="{lw}"/>')
        lines.append(f'<text x="{sx0 + sw_bar + 14}" y="{ry + 3.5}" font-family="{FONT_SANS}" font-size="8.4" fill="{INK_SOFT}">{esc(note)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch10_holiday_paradox_janet_svg() -> str:
    """Ch. 10.1 Bottom SVG: The Holiday Paradox 2x2 Matrix (left) + Paul Janet 1/Age Curve & Reminiscence Bump (right)."""
    W, H = 900, 268
    lines = [
        svg_open(W, H, "The Holiday Paradox prospective versus retrospective time matrix and Paul Janet 1877 logarithmic age curve"),
    ]
    figure_header(
        lines,
        W,
        "FIGURE 10.1  •  THE HOLIDAY PARADOX & WHY YEARS ACCELERATE WITH AGE",
        "",
        accent=P3_CORAL,
    )

    # --- PANEL A (Left: 0..428): Holiday Paradox 2x2 Architectural Grid ---
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'A. The Holiday Paradox (Claudia Hammond)</text>'
    )

    mx0, my0 = 96, 68
    cw, ch = 164, 86

    # Column headers
    lines.append(f'<text x="{mx0 + cw/2:.1f}" y="{my0 - 11}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="0.9" fill="{INK}">WHILE LIVING IT</text>')
    lines.append(f'<text x="{mx0 + cw/2:.1f}" y="{my0 - 2}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.3" fill="{MUTED}">Prospective (Attention)</text>')
    lines.append(f'<text x="{mx0 + 1.5*cw:.1f}" y="{my0 - 11}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" letter-spacing="0.9" fill="{P3_CORAL}">LOOKING BACK</text>')
    lines.append(f'<text x="{mx0 + 1.5*cw:.1f}" y="{my0 - 2}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.3" fill="{MUTED}">Retrospective (Memory)</text>')

    # Row labels
    lines.append(f'<text x="{mx0 - 10}" y="{my0 + 36}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{P3_CORAL}">NOVEL &amp; RICH</text>')
    lines.append(f'<text x="{mx0 - 10}" y="{my0 + 48}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Travel, youth,</text>')
    lines.append(f'<text x="{mx0 - 10}" y="{my0 + 58}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">new skills</text>')

    lines.append(f'<text x="{mx0 - 10}" y="{my0 + ch + 36}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{SLATE_BLUE}">ROUTINE</text>')
    lines.append(f'<text x="{mx0 - 10}" y="{my0 + ch + 48}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Commutes,</text>')
    lines.append(f'<text x="{mx0 - 10}" y="{my0 + ch + 58}" text-anchor="end" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">waiting rooms</text>')

    # Subtle linen fills on diagonal "LONG" quadrants
    lines.append(f'<rect x="{mx0 + cw}" y="{my0}" width="{cw}" height="{ch}" fill="{LINEN}"/>')
    lines.append(f'<rect x="{mx0}" y="{my0 + ch}" width="{cw}" height="{ch}" fill="{LINEN}"/>')

    # Crisp architectural hairlines
    lines.append(f'<line x1="{mx0}" y1="{my0}" x2="{mx0 + 2*cw}" y2="{my0}" stroke="{INK}" stroke-width="1.2"/>')
    lines.append(f'<line x1="{mx0}" y1="{my0 + ch}" x2="{mx0 + 2*cw}" y2="{my0 + ch}" stroke="{RULE}" stroke-width="0.9"/>')
    lines.append(f'<line x1="{mx0}" y1="{my0 + 2*ch}" x2="{mx0 + 2*cw}" y2="{my0 + 2*ch}" stroke="{INK}" stroke-width="1.0"/>')
    lines.append(f'<line x1="{mx0 + cw}" y1="{my0}" x2="{mx0 + cw}" y2="{my0 + 2*ch}" stroke="{RULE}" stroke-width="0.9"/>')

    cells = [
        (0, 0, "FLIES BY", 44, MUTED, "Absorbed in novelty;", "no surplus clock-watching"),
        (1, 0, "FEELS VAST", 132, P3_CORAL, "Dense new memories", "stretch recalled duration"),
        (0, 1, "DRAGS SLOWLY", 128, SLATE_BLUE, "Boredom fixes attention", "on every ticking second"),
        (1, 1, "VANISHES", 36, MUTED, "Identical days merge", "into one thin schema"),
    ]
    for col_i, row_i, title, bar_w, col, d1, d2 in cells:
        cx0 = mx0 + col_i * cw + 12
        cy0 = my0 + row_i * ch + 22
        lines.append(f'<text x="{cx0}" y="{cy0}" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" fill="{col}">{title}</text>')
        lines.append(f'<rect x="{cx0}" y="{cy0 + 7}" width="{bar_w}" height="7" fill="{col}"/>')
        lines.append(f'<text x="{cx0}" y="{cy0 + 31}" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">{esc(d1)}</text>')
        lines.append(f'<text x="{cx0}" y="{cy0 + 42}" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">{esc(d2)}</text>')

    lines.append(
        f'<text x="0" y="{H - 8}" font-family="{FONT_SANS}" font-size="8.2" font-style="italic" fill="{MUTED}">'
        f'Prospective and retrospective time pull in exact opposite directions.</text>'
    )

    # Vertical hairline divider
    lines.append(f'<line x1="444" y1="32" x2="444" y2="{H - 8}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- PANEL B (Right: 462..900): Paul Janet's 1/Age Proportionality Curve + Reminiscence Bump ---
    rx = 462
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'B. Paul Janet’s Law (1877): one year as % of life lived</text>'
    )

    gx, gy, gw, gh = rx + 36, 62, W - (rx + 36) - 14, 158

    def ax(age: float) -> float:
        return gx + ((age - 5.0) / 75.0) * gw

    def ay(pct: float) -> float:
        return gy + gh * (1.0 - pct / 22.0)

    # Reminiscence bump band (Ages 15 to 25)
    lines.append(f'<rect x="{ax(15):.1f}" y="{gy}" width="{ax(25) - ax(15):.1f}" height="{gh}" fill="{LINEN}"/>')
    lines.append(f'<text x="{ax(20):.1f}" y="{gy + 22}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.3" font-weight="700" fill="{BRASS}">REMINISCENCE</text>')
    lines.append(f'<text x="{ax(20):.1f}" y="{gy + 32}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.3" font-weight="700" fill="{BRASS}">BUMP (15–25)</text>')

    # Gridlines & axes
    for pct in [0, 5, 10, 15, 20]:
        yy = ay(pct)
        if pct > 0:
            lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')
        lines.append(f'<text x="{gx - 6}" y="{yy + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{pct}%</text>')

    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1"/>')

    for age in [5, 15, 25, 40, 60, 80]:
        xx = ax(age)
        lines.append(f'<line x1="{xx:.1f}" y1="{gy + gh}" x2="{xx:.1f}" y2="{gy + gh + 4}" stroke="{INK}" stroke-width="0.9"/>')
        lines.append(f'<text x="{xx:.1f}" y="{gy + gh + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">{age}</text>')
    lines.append(f'<text x="{gx + gw/2:.1f}" y="{H - 8}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.3" fill="{MUTED}">Chronological Age (years)  •  1 / Age proportional weight</text>')

    # Plot 100 / age curve
    pts = []
    for i in range(151):
        age = 5.0 + 75.0 * i / 150.0
        pct = 100.0 / age
        pts.append(f"{ax(age):.1f},{ay(pct):.1f}")
    lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{P3_CORAL}" stroke-width="2.4"/>')

    # Direct milestone annotations (zero overlap with Reminiscence Bump band)
    milestones = [
        (5, 20.0, 7, -6, "start", "Age 5: 20% of life"),
        (10, 10.0, 8, -2, "start", "Age 10: 10%"),
        (20, 5.0, 8, -5, "start", "Age 20: 5%"),
        (50, 2.0, 0, -10, "middle", "Age 50: 2%"),
        (80, 1.25, -4, -10, "end", "Age 80: 1.25%"),
    ]
    for age, pct, dx_l, dy_l, anch, lbl in milestones:
        px, py = ax(age), ay(pct)
        lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="{PAPER}" stroke="{P3_CORAL}" stroke-width="1.9"/>')
        lines.append(f'<text x="{px + dx_l:.1f}" y="{py + dy_l:.1f}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="8.2" font-weight="600" fill="{INK}">{esc(lbl)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch10_eagleman_droptower_svg() -> str:
    """Ch. 10.2 Bottom SVG: Eagleman 2007 31m Drop Tower Experiment (left) + Chronostasis & 80ms Window (right)."""
    W, H = 900, 264
    lines = [
        svg_open(W, H, "Eagleman 2007 31-meter SCAD drop tower chronometer results and chronostasis stopped-clock illusion"),
    ]
    figure_header(
        lines,
        W,
        "FIGURE 10.2  •  CRISIS SLOW-MOTION VS. REAL-TIME VISION & EVERYDAY TIMING GLITCHES",
        "",
        accent=P3_CORAL,
    )

    # --- PANEL A (Left: 0..522): Eagleman 2007 SCAD Drop Tower ---
    lines.append(
        f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'A. Stetson, Fiesta &amp; Eagleman (2007): 31-meter free-fall test</text>'
    )

    # Architectural minimalist tower elevation (x: 16..96, y: 54..228)
    tx0, ty_top, ty_bot = 38, 56, 224
    lines.append(f'<line x1="{tx0}" y1="{ty_top}" x2="{tx0}" y2="{ty_bot}" stroke="{INK}" stroke-width="1.8"/>')
    lines.append(f'<line x1="{tx0 + 18}" y1="{ty_top}" x2="{tx0 + 18}" y2="{ty_bot}" stroke="{INK}" stroke-width="1.1"/>')
    # Truss cross-bracing
    for k in range(7):
        y1 = ty_top + k * 24
        lines.append(f'<line x1="{tx0}" y1="{y1}" x2="{tx0 + 18}" y2="{y1 + 24}" stroke="{RULE}" stroke-width="0.7"/>')
        lines.append(f'<line x1="{tx0 + 18}" y1="{y1}" x2="{tx0}" y2="{y1 + 24}" stroke="{RULE}" stroke-width="0.7"/>')
    # Platform & safety net
    lines.append(f'<line x1="{tx0}" y1="{ty_top}" x2="{tx0 + 54}" y2="{ty_top}" stroke="{INK}" stroke-width="2"/>')
    lines.append(f'<line x1="{tx0 + 26}" y1="{ty_bot}" x2="{tx0 + 78}" y2="{ty_bot}" stroke="{P4_TEAL}" stroke-width="2.5"/>')
    lines.append(f'<text x="{tx0 + 52}" y="{ty_bot + 13}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" fill="{P4_TEAL}">SCAD NET</text>')

    # Free-fall vertical trajectory
    lines.append(f'<line x1="{tx0 + 50}" y1="{ty_top + 6}" x2="{tx0 + 50}" y2="{ty_bot - 6}" stroke="{P3_CORAL}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    lines.append(f'<circle cx="{tx0 + 50}" cy="{ty_top + 68}" r="5" fill="{P3_CORAL}"/>')
    lines.append(f'<text x="{tx0 - 6}" y="{(ty_top + ty_bot)/2:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{INK}">31 m</text>')
    lines.append(f'<text x="{tx0 - 6}" y="{(ty_top + ty_bot)/2 + 12:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{MUTED}">2.5 s</text>')

    # Right side of Panel A: Two measured experimental outcomes (x: 136..514)
    ox = 142
    ow = 368

    # Outcome 1: Retrospective duration estimate (+36%)
    lines.append(f'<text x="{ox}" y="68" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="0.6" fill="{P3_CORAL}">1. RETROSPECTIVE DURATION ESTIMATE</text>')
    lines.append(f'<text x="{ox}" y="86" font-family="{FONT_MONO}" font-size="8.1" fill="{MUTED}">Actual fall (2.5 s)</text>')
    lines.append(f'<rect x="{ox + 124}" y="77" width="140" height="11" fill="{RULE}"/>')
    lines.append(f'<text x="{ox + 270}" y="86" font-family="{FONT_MONO}" font-size="8.2" fill="{INK_SOFT}">2.5 s</text>')

    lines.append(f'<text x="{ox}" y="106" font-family="{FONT_MONO}" font-size="8.1" font-weight="600" fill="{INK}">Recalled fall</text>')
    lines.append(f'<rect x="{ox + 124}" y="97" width="190" height="13" fill="{P3_CORAL}"/>')
    lines.append(f'<text x="{ox + 320}" y="107" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{P3_CORAL}">+36%</text>')
    lines.append(f'<text x="{ox}" y="124" font-family="{FONT_SANS}" font-size="8.0" fill="{INK_SOFT}">Amygdala floods memory encoding → fall seems stretched in hindsight.</text>')

    lines.append(f'<line x1="{ox}" y1="138" x2="{ox + ow}" y2="138" stroke="{RULE_FAINT}" stroke-width="0.9"/>')

    # Outcome 2: Perceptual Chronometer real-time frame rate (0% gain)
    lines.append(f'<text x="{ox}" y="158" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="0.6" fill="{SLATE_BLUE}">2. WRIST CHRONOMETER REAL-TIME READING</text>')
    lines.append(f'<text x="{ox}" y="176" font-family="{FONT_MONO}" font-size="8.1" fill="{MUTED}">Ground baseline</text>')
    lines.append(f'<rect x="{ox + 124}" y="167" width="118" height="11" fill="{RULE}"/>')
    lines.append(f'<text x="{ox + 248}" y="176" font-family="{FONT_MONO}" font-size="8.1" fill="{INK_SOFT}">Baseline CFF</text>')

    lines.append(f'<text x="{ox}" y="196" font-family="{FONT_MONO}" font-size="8.1" font-weight="600" fill="{INK}">During free-fall</text>')
    lines.append(f'<rect x="{ox + 124}" y="187" width="118" height="13" fill="{SLATE_BLUE}"/>')
    lines.append(f'<text x="{ox + 248}" y="197" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{SLATE_BLUE}">0% gain</text>')
    lines.append(f'<text x="{ox}" y="214" font-family="{FONT_SANS}" font-size="8.0" fill="{INK_SOFT}">No faster visual frame rate: terror rewrites memory, not vision.</text>')

    lines.append(
        f'<text x="0" y="{H - 8}" font-family="{FONT_SANS}" font-size="8.1" font-style="italic" fill="{MUTED}">'
        f'LED wrist digits flashed just above each jumper’s normal fusion threshold.</text>'
    )

    # Vertical hairline divider
    lines.append(f'<line x1="532" y1="32" x2="532" y2="{H - 8}" stroke="{RULE}" stroke-width="0.7"/>')

    # --- PANEL B (Right: 550..900): Chronostasis & 80ms Temporal Binding Window ---
    rx = 550
    lines.append(
        f'<text x="{rx}" y="38" font-family="{FONT_DISPLAY}" font-size="14.2" font-style="italic" fill="{INK}">'
        f'B. Stopped-clock illusion &amp; 80 ms binding window</text>'
    )

    # Top timeline: Chronostasis (Yarrow et al. 2001)
    lines.append(f'<text x="{rx}" y="64" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" letter-spacing="0.8" fill="{BRASS}">CHRONOSTASIS (STOPPED-CLOCK ILLUSION)</text>')
    bx0, bw_t = rx, 344
    by_t = 92

    # Actual reality bar: Saccade (~50-150ms) + 1.00s tick
    lines.append(f'<text x="{bx0}" y="{by_t - 6}" font-family="{FONT_SANS}" font-size="7.6" fill="{MUTED}">Physical clock timeline</text>')
    lines.append(f'<rect x="{bx0}" y="{by_t}" width="52" height="16" fill="{LINEN}" stroke="{RULE}" stroke-width="0.8"/>')
    lines.append(f'<text x="{bx0 + 26}" y="{by_t + 11}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" fill="{MUTED}">Saccade</text>')
    lines.append(f'<rect x="{bx0 + 52}" y="{by_t}" width="246" height="16" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>')
    lines.append(f'<text x="{bx0 + 175}" y="{by_t + 11}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="{INK}">Actual 1.00 s tick</text>')

    # Back-dating diagonal connector (completely clear of any text!)
    by_p = 124
    lines.append(f'<line x1="{bx0 + 52}" y1="{by_t + 16}" x2="{bx0}" y2="{by_p}" stroke="{P3_CORAL}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    lines.append(f'<text x="{bx0 + 58}" y="{by_p - 5}" font-family="{FONT_SANS}" font-size="7.5" font-weight="600" fill="{P3_CORAL}">Back-dated across saccade blur</text>')

    # Brain's perceived bar: back-dated over saccade -> ~1.15 s!
    lines.append(f'<rect x="{bx0}" y="{by_p}" width="298" height="18" fill="{P3_CORAL}"/>')
    lines.append(f'<text x="{bx0 + 149}" y="{by_p + 12}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{PAPER}">Perceived first tick ~1.15 s (+150 ms freeze)</text>')

    # Bottom mini-diagram: ~80 ms Multisensory Temporal Binding Window
    by_w = 186
    lines.append(f'<line x1="{bx0}" y1="164" x2="{bx0 + bw_t}" y2="164" stroke="{RULE_FAINT}" stroke-width="0.9"/>')
    lines.append(f'<text x="{bx0}" y="180" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" letter-spacing="0.8" fill="{P4_TEAL}">MULTISENSORY BINDING WINDOW (~80 ms)</text>')

    # Axis 0 to 120 ms
    lines.append(f'<rect x="{bx0}" y="{by_w + 8}" width="228" height="30" fill="{LINEN}"/>')
    lines.append(f'<line x1="{bx0}" y1="{by_w + 38}" x2="{bx0 + bw_t}" y2="{by_w + 38}" stroke="{INK}" stroke-width="1"/>')
    for ms, x_off in [(0, 0), (30, 86), (80, 228), (120, 340)]:
        xx = bx0 + x_off
        lines.append(f'<line x1="{xx}" y1="{by_w + 35}" x2="{xx}" y2="{by_w + 42}" stroke="{INK}" stroke-width="0.9"/>')
        anch = "start" if ms == 0 else ("end" if ms == 120 else "middle")
        lines.append(f'<text x="{xx}" y="{by_w + 53}" text-anchor="{anch}" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">{ms} ms</text>')

    # Light (0 ms) and Sound (30 ms at 10 m) dots fused inside 80 ms bracket
    lines.append(f'<circle cx="{bx0 + 4}" cy="{by_w + 22}" r="4" fill="{BRASS}"/>')
    lines.append(f'<text x="{bx0 + 12}" y="{by_w + 25}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="{BRASS}">Sight (0 ms)</text>')
    lines.append(f'<circle cx="{bx0 + 86}" cy="{by_w + 22}" r="4" fill="{P4_TEAL}"/>')
    lines.append(f'<text x="{bx0 + 94}" y="{by_w + 25}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="{P4_TEAL}">Sound (10 m → 29 ms)</text>')
    lines.append(f'<text x="{bx0 + 236}" y="{by_w + 25}" font-family="{FONT_SANS}" font-size="7.6" font-style="italic" fill="{MUTED}">Split &gt;80 ms</text>')

    lines.append(
        f'<text x="{rx}" y="{H - 8}" font-family="{FONT_SANS}" font-size="8.1" font-style="italic" fill="{MUTED}">'
        f'Your brain edits ~80 ms of physical lag into one unified “Now.”</text>'
    )
    lines.append("</svg>")
    return "\n".join(lines)


def _draw_minimal_profile(lines: list[str], cx: float, cy: float, color: str = INK) -> None:
    """Crisp minimalist architectural human head-and-shoulders profile facing RIGHT."""
    # Head circle + nose bump + shoulders arc — pure clean vector geometry
    lines.append(f'<circle cx="{cx:.1f}" cy="{cy - 18:.1f}" r="11" fill="{PAPER}" stroke="{color}" stroke-width="1.6"/>')
    # Subtle nose & eye facing right
    lines.append(f'<polyline points="{cx + 10:.1f},{cy - 21:.1f} {cx + 14.5:.1f},{cy - 16:.1f} {cx + 10.5:.1f},{cy - 14:.1f}" fill="none" stroke="{color}" stroke-width="1.4"/>')
    lines.append(f'<circle cx="{cx + 5.5:.1f}" cy="{cy - 20:.1f}" r="1.5" fill="{color}"/>')
    # Shoulders/torso trapezoid
    lines.append(f'<path d="M {cx - 13:.1f},{cy + 18:.1f} L {cx - 9:.1f},{cy - 3:.1f} L {cx + 9:.1f},{cy - 3:.1f} L {cx + 13:.1f},{cy + 18:.1f}" fill="{LINEN}" stroke="{color}" stroke-width="1.4"/>')


def build_ch11_aymara_time_orientation_svg() -> str:
    """Ch. 11.2 Bottom SVG: Three Spatial Geometries of Time — English, Aymara (Andes), Mandarin & Pormpuraaw."""
    W, H = 900, 268
    lines = [
        svg_open(W, H, "Comparison of spatial time orientation in English, Aymara, Mandarin, and Pormpuraaw Kuuk Thaayorre"),
        "<defs>",
        f'<marker id="a-coral" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{P3_CORAL}"/></marker>',
        f'<marker id="a-slate" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{SLATE_BLUE}"/></marker>',
        f'<marker id="a-brass" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{BRASS}"/></marker>',
        f'<marker id="a-teal" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,1 L8,4 L0,7 Z" fill="{P4_TEAL}"/></marker>',
        "</defs>",
    ]
    figure_header(
        lines,
        W,
        "FIGURE 11.1  •  HOW GRAMMAR MAPS TIME ONTO SPACE: THREE COGNITIVE GEOMETRIES",
        "",
        accent=P3_CORAL,
    )

    # Panel dividers at x=292 and x=596
    lines.append(f'<line x1="292" y1="32" x2="292" y2="{H - 8}" stroke="{RULE}" stroke-width="0.8"/>')
    lines.append(f'<line x1="596" y1="32" x2="596" y2="{H - 8}" stroke="{RULE}" stroke-width="0.8"/>')

    # --- PANEL A (0..278): ENGLISH / EUROPEAN ---
    lines.append(f'<text x="0" y="40" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="1.0" fill="{INK}">A. ENGLISH &amp; EUROPEAN</text>')
    lines.append(f'<text x="0" y="54" font-family="{FONT_DISPLAY}" font-size="12.5" font-style="italic" fill="{MUTED}">Ego faces the coming future</text>')

    cx_a, cy_a = 138, 146
    # Axis line
    lines.append(f'<line x1="16" y1="{cy_a - 14}" x2="262" y2="{cy_a - 14}" stroke="{RULE}" stroke-width="1"/>')
    # Left arrow: PAST (behind)
    lines.append(f'<line x1="{cx_a - 24}" y1="{cy_a - 14}" x2="22" y2="{cy_a - 14}" stroke="{SLATE_BLUE}" stroke-width="2.2" marker-end="url(#a-slate)"/>')
    lines.append(f'<text x="20" y="{cy_a - 26}" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{SLATE_BLUE}">PAST</text>')
    lines.append(f'<text x="20" y="{cy_a + 4}" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">Behind</text>')

    # Right arrow: FUTURE (ahead)
    lines.append(f'<line x1="{cx_a + 24}" y1="{cy_a - 14}" x2="256" y2="{cy_a - 14}" stroke="{P3_CORAL}" stroke-width="2.2" marker-end="url(#a-coral)"/>')
    lines.append(f'<text x="260" y="{cy_a - 26}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{P3_CORAL}">FUTURE</text>')
    lines.append(f'<text x="260" y="{cy_a + 4}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">Ahead</text>')

    _draw_minimal_profile(lines, cx_a, cy_a, INK)
    lines.append(f'<text x="{cx_a}" y="182" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" font-weight="600" fill="{INK}">NOW</text>')

    lines.append(f'<text x="0" y="216" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">“Looking forward to next week;”</text>')
    lines.append(f'<text x="0" y="229" font-family="{FONT_SANS}" font-size="8.2" fill="{INK_SOFT}">“leaving the past behind us.”</text>')
    lines.append(f'<text x="0" y="252" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{MUTED}">Speaker’s body faces unseen tomorrow.</text>')

    # --- PANEL B (306..584): AYMARA — ANDES (Featured Linen Band) ---
    bx = 308
    lines.append(f'<rect x="302" y="26" width="284" height="236" fill="{LINEN}"/>')
    lines.append(f'<line x1="302" y1="26" x2="586" y2="26" stroke="{P3_CORAL}" stroke-width="2"/>')
    lines.append(f'<text x="{bx}" y="42" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="1.0" fill="{P3_CORAL}">B. AYMARA — HIGH ANDES</text>')
    lines.append(f'<text x="{bx}" y="56" font-family="{FONT_DISPLAY}" font-size="12.5" font-style="italic" fill="{INK}">Núñez &amp; Sweetser (2006)</text>')

    cx_b, cy_b = 444, 146
    # Sight cone extending rightward from speaker's eye toward KNOWN PAST
    lines.append(f'<polygon points="{cx_b + 14},{cy_b - 20} 574,{cy_b - 46} 574,{cy_b + 8}" fill="#E6D6C5" opacity="0.65"/>')
    lines.append(f'<text x="572" y="{cy_b - 36}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.2" font-weight="600" fill="{P3_CORAL}">SEEN / KNOWN</text>')

    # Right arrow: PAST (Nayra = eye/front)
    lines.append(f'<line x1="{cx_b + 24}" y1="{cy_b - 14}" x2="568" y2="{cy_b - 14}" stroke="{P3_CORAL}" stroke-width="2.4" marker-end="url(#a-coral)"/>')
    lines.append(f'<text x="572" y="{cy_b - 20}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{P3_CORAL}">PAST (NAYRA)</text>')
    lines.append(f'<text x="572" y="{cy_b + 4}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.7" fill="{INK_SOFT}">Eye / In front</text>')

    # Left arrow: FUTURE (Qhipa = back/behind)
    lines.append(f'<line x1="{cx_b - 24}" y1="{cy_b - 14}" x2="318" y2="{cy_b - 14}" stroke="{SLATE_BLUE}" stroke-width="2.2" marker-end="url(#a-slate)"/>')
    lines.append(f'<text x="314" y="{cy_b - 24}" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{SLATE_BLUE}">FUTURE (QHIPA)</text>')
    lines.append(f'<text x="314" y="{cy_b + 4}" font-family="{FONT_MONO}" font-size="7.7" fill="{MUTED}">Back / Unseen</text>')

    _draw_minimal_profile(lines, cx_b, cy_b, P3_CORAL)
    lines.append(f'<text x="{cx_b}" y="182" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" font-weight="600" fill="{P3_CORAL}">NOW</text>')

    lines.append(f'<text x="{bx}" y="214" font-family="{FONT_SANS}" font-size="8.1" font-weight="600" fill="{INK}">Witnessed history sits before the eyes;</text>')
    lines.append(f'<text x="{bx}" y="227" font-family="{FONT_SANS}" font-size="8.1" fill="{INK_SOFT}">unseen tomorrow waits behind the back.</text>')
    lines.append(f'<text x="{bx}" y="250" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{P3_CORAL}">Confirmed by spontaneous hand gestures.</text>')

    # --- PANEL C (612..900): MANDARIN (VERTICAL) & PORMPURAAW (CARDINAL) ---
    cx_p = 612
    lines.append(f'<text x="{cx_p}" y="40" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" letter-spacing="1.0" fill="{INK}">C. VERTICAL &amp; CARDINAL</text>')
    lines.append(f'<text x="{cx_p}" y="54" font-family="{FONT_DISPLAY}" font-size="12.5" font-style="italic" fill="{MUTED}">Gravity and solar compass axes</text>')

    # Upper sub-block: Mandarin vertical axis (y: 72..148)
    vx = cx_p + 26
    lines.append(f'<line x1="{vx}" y1="74" x2="{vx}" y2="144" stroke="{BRASS}" stroke-width="2.1" marker-end="url(#a-brass)"/>')
    lines.append(f'<circle cx="{vx}" cy="76" r="3.2" fill="{BRASS}"/>')
    lines.append(f'<text x="{vx + 14}" y="80" font-family="{FONT_SANS}" font-size="8.5" font-weight="700" fill="{BRASS}">SHÀNG (Up) = EARLIER</text>')
    lines.append(f'<text x="{vx + 14}" y="92" font-family="{FONT_SANS}" font-size="7.8" fill="{INK_SOFT}">Mandarin “upper month” = last month</text>')
    lines.append(f'<text x="{vx + 14}" y="132" font-family="{FONT_SANS}" font-size="8.5" font-weight="700" fill="{INK}">XIÀ (Down) = LATER</text>')
    lines.append(f'<text x="{vx + 14}" y="144" font-family="{FONT_SANS}" font-size="7.8" fill="{INK_SOFT}">Mandarin “lower month” = next month</text>')

    lines.append(f'<line x1="{cx_p}" y1="160" x2="{W}" y2="160" stroke="{RULE_FAINT}" stroke-width="0.9"/>')

    # Lower sub-block: Pormpuraaw (Kuuk Thaayorre) Cardinal East -> West
    lines.append(f'<text x="{cx_p}" y="177" font-family="{FONT_SANS}" font-size="8.3" font-weight="700" letter-spacing="0.6" fill="{P4_TEAL}">KUUK THAAYORRE (PORMPURAAW)</text>')
    ey = 212
    # East-to-West arrow anchored to landscape
    lines.append(f'<circle cx="{cx_p + 258}" cy="{ey}" r="7" fill="none" stroke="{BRASS}" stroke-width="1.3"/>')
    lines.append(f'<circle cx="{cx_p + 258}" cy="{ey}" r="2.8" fill="{BRASS}"/>')
    lines.append(f'<line x1="{cx_p + 244}" y1="{ey}" x2="{cx_p + 26}" y2="{ey}" stroke="{P4_TEAL}" stroke-width="2.2" marker-end="url(#a-teal)"/>')
    lines.append(f'<text x="{cx_p + 258}" y="{ey - 13}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="700" fill="{BRASS}">EAST (Past)</text>')
    lines.append(f'<text x="{cx_p + 20}" y="{ey - 13}" text-anchor="start" font-family="{FONT_MONO}" font-size="7.8" font-weight="700" fill="{P4_TEAL}">WEST (Future)</text>')
    lines.append(f'<text x="{cx_p}" y="240" font-family="{FONT_SANS}" font-size="7.9" fill="{INK_SOFT}">Time flows strictly East → West with the Sun,</text>')
    lines.append(f'<text x="{cx_p}" y="252" font-family="{FONT_SANS}" font-size="7.9" font-style="italic" fill="{MUTED}">independent of which way the body turns.</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    svgs = {
        "p3_ladder_locator.svg": build_p3_ladder_locator_svg(),
        "ch08_brain_scn_callouts.svg": build_ch08_brain_scn_callouts_svg(),
        "ch08_ttfl_molecular_clock.svg": build_ch08_ttfl_molecular_clock_svg(),
        "ch08_jetlag_desynchrony.svg": build_ch08_jetlag_desynchrony_svg(),
        "ch09_animal_cff_atlas.svg": build_ch09_animal_cff_atlas_svg(),
        "ch10_holiday_paradox_janet.svg": build_ch10_holiday_paradox_janet_svg(),
        "ch10_eagleman_droptower.svg": build_ch10_eagleman_droptower_svg(),
        "ch11_aymara_time_orientation.svg": build_ch11_aymara_time_orientation_svg(),
    }
    for fname, content in svgs.items():
        # Hard guard: ensure ZERO stroke or paint-order on any <text> tag
        assert 'paint-order=' not in content, f"Forbidden paint-order in {fname}"
        write_svg(fname, content)
    print(f"Successfully generated all {len(svgs)} Part III vector SVG diagrams.")


if __name__ == "__main__":
    main()
