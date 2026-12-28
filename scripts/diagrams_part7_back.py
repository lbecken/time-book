#!/usr/bin/env python3
"""Generate museum-grade, borderless Tufte/DK vector SVG diagrams for Part VII & Back Matter.

Outputs written to assets/diagrams/:
  1. p7_ladder_locator.svg        (820 x 70)   — Part VII Opener cosmic time locator [t0, inf)
  2. ch21_semi_infinite_ray.svg   (900 x 300)  — Five Geometries of Duration & Semi-Infinite Ray
  3. ch22_six_epochs_matrix.svg   (900 x 695)  — Six Epochs & Expanding Time-Units Visual Atlas
  4. bm_master_equations.svg      (900 x 695)  — Twelve Key Equations of Time (Back Matter Atlas)

CRITICAL CHROMIUM/SKIA PDF RULES ENFORCED:
  - ZERO stroke="..." or paint-order="stroke" on any <text> element (0 /Type3 fallback!).
  - ZERO glyphs missing from static EBGaramond12 / IBMPlexSans / IBMPlexMono TTFs.
  - Superscripts & subscripts rendered cleanly with <tspan dy="..."> (no missing Unicode superscript minus).
  - Sharp architectural geometry (rx="0" / omitted), transparent backgrounds on #FBF9F4 archival cotton.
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
    esc,
    figure_header,
    svg_open,
    write_svg,
)


def sup(text: str, dy: float = -3.8, size: float = 6.8) -> str:
    return f'<tspan dy="{dy}" font-size="{size}">{esc(text)}</tspan><tspan dy="{-dy}"></tspan>'


def sub(text: str, dy: float = 3.2, size: float = 6.8) -> str:
    return f'<tspan dy="{dy}" font-size="{size}">{esc(text)}</tspan><tspan dy="{-dy}"></tspan>'


def build_p7_ladder_locator_svg() -> str:
    """Part VII Opener Footer: 152-order cosmic time locator showing [t0, inf) ray."""
    W, H = 820, 70
    lines = [svg_open(W, H, "Part VII cosmic time locator from mortal birth t0 toward infinity")]
    bx, bw, by = 6, W - 26, 28

    # Base architectural axis
    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="1.4"/>')

    def sx(exp_sec: float) -> float:
        return bx + ((exp_sec - (-44.0)) / (108.0 - (-44.0))) * bw

    # Highlight semi-infinite ray from mortal birth t0 (~1 s / lifespan anchor) all the way past 10^100 yr -> infinity
    x_birth = sx(9.4)
    x_end = bx + bw + 12
    lines.append(f'<rect x="{x_birth:.1f}" y="{by - 3.5}" width="{x_end - x_birth - 6:.1f}" height="7" fill="{P7_FOREST}"/>')
    # Open brass arrowhead pointing toward infinity
    lines.append(
        f'<polygon points="{x_end - 8:.1f},{by - 7.5} {x_end + 4:.1f},{by} {x_end - 8:.1f},{by + 7.5}" fill="{BRASS}"/>'
    )
    # Mortal birth origin marker t0
    lines.append(f'<circle cx="{x_birth:.1f}" cy="{by}" r="5.0" fill="{PAPER}" stroke="{BRASS}" stroke-width="2.2"/>')
    lines.append(f'<circle cx="{x_birth:.1f}" cy="{by}" r="2.0" fill="{BRASS}"/>')

    ticks = [
        (-44, f"10{sup('−44')} s", "Planck time", "start", 0),
        (-18, f"10{sup('−18')} s", "Attosecond", "middle", 0),
        (0, "1 s", "Heartbeat", "end", -8),
        (9.4, f"t{sub('0')} · 80 yr", "Mortal origin", "middle", 2),
        (17.64, "13.8 Gyr", "Cosmic age", "start", 14),
        (107.5, f"10{sup('100')} yr → ∞", "Unbounded ray", "end", 10),
    ]
    for exp, top_markup, bot_lbl, anch, dx in ticks:
        tx = sx(exp)
        if abs(exp - 9.4) > 0.1:
            lines.append(f'<line x1="{tx:.1f}" y1="{by - 6}" x2="{tx:.1f}" y2="{by + 6}" stroke="{INK}" stroke-width="1"/>')
        top_col = P7_FOREST if exp >= 9.4 else INK
        lines.append(
            f'<text x="{tx + dx:.1f}" y="{by - 12}" text-anchor="{anch}" '
            f'font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{top_col}">{top_markup}</text>'
        )
        lines.append(
            f'<text x="{tx + dx:.1f}" y="{by + 21}" text-anchor="{anch}" '
            f'font-family="{FONT_SANS}" font-size="8.3" fill="{MUTED}">{esc(bot_lbl)}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch21_semi_infinite_ray_svg() -> str:
    """Ch. 21.1 Bottom Diagram: Five Geometries of Duration & the Semi-Infinite Ray [t0, +inf)."""
    W, H = 900, 300
    lines = [svg_open(W, H, "Comparison of five geometries of duration culminating in the semi-infinite ray from t0 to infinity")]

    figure_header(
        lines,
        W,
        "FIGURE 21.1  •  FIVE GEOMETRIES OF DURATION: TIMELESSNESS, ETERNITY, LOOPS & THE SEMI-INFINITE RAY",
        "Why a mind born at a definite hour t₀ that never dies differs radically from timelessness or repeating loops",
        accent=P7_FOREST,
    )

    # Column coordinates
    col_lbl = 0
    col_geo_x0 = 205
    col_geo_x1 = 565
    col_note = 590

    # Column headers
    y_hd = 58
    lines.append(f'<text x="{col_lbl}" y="{y_hd}" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" letter-spacing="1.2" fill="{MUTED}">MODEL &amp; NOTATION</text>')
    lines.append(f'<text x="{col_geo_x0}" y="{y_hd}" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" letter-spacing="1.2" fill="{MUTED}">TEMPORAL GEOMETRY</text>')
    lines.append(f'<text x="{col_note}" y="{y_hd}" font-family="{FONT_SANS}" font-size="8.2" font-weight="700" letter-spacing="1.2" fill="{MUTED}">EXPERIENTIAL &amp; PHILOSOPHICAL MEANING</text>')
    lines.append(f'<line x1="0" y1="{y_hd + 6}" x2="{W}" y2="{y_hd + 6}" stroke="{INK}" stroke-width="0.9"/>')

    # Five rows: y_top starting at 68, rows 1..4 height 40, row 5 highlighted height 62
    rows = [
        ("Timelessness", "Outside t", MUTED, 41, "No sequence, no before or after; Boethian simultaneity.", "outside"),
        ("Two-Way Eternity", "(−∞, +∞)", P2_INDIGO, 41, "Neither birth nor end; no childhood, parents, or native century.", "twoway"),
        ("Mortal Segment", f"[t{sub('0')}, t{sub('1')}]", BRASS, 41, "Definite birth & death (~80 yr / 4,000 wk); scarcity focuses care.", "segment"),
        ("Closed Time Loop", "t → t₀ (6:00 AM)", P5_CARMINE, 41, "Groundhog Day: world resets daily; only interior character grows.", "loop"),
        ("Semi-Infinite Ray", f"[t{sub('0')}, +∞)", P7_FOREST, 62, "Real mortal birth t₀ + unbounded future: linear survival or ascent.", "ray"),
    ]

    y_cur = 68
    for idx, (name, notation, col, rh, desc, kind) in enumerate(rows):
        yc = y_cur + rh / 2.0
        if kind == "ray":
            # Subtle linen highlight band for the Semi-Infinite Ray
            lines.append(f'<rect x="0" y="{y_cur + 2:.1f}" width="{W}" height="{rh - 2:.1f}" fill="{LINEN}"/>')
            lines.append(f'<rect x="0" y="{y_cur + 2:.1f}" width="3.5" height="{rh - 2:.1f}" fill="{P7_FOREST}"/>')
        else:
            lines.append(f'<line x1="0" y1="{y_cur + rh:.1f}" x2="{W}" y2="{y_cur + rh:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')

        tx_lbl = 10 if kind == "ray" else 0
        lines.append(f'<text x="{tx_lbl}" y="{yc - 3:.1f}" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" fill="{col}">{esc(name)}</text>')
        lines.append(f'<text x="{tx_lbl}" y="{yc + 11:.1f}" font-family="{FONT_MONO}" font-size="8.8" fill="{INK_SOFT}">{notation}</text>')

        # Draw temporal geometry cleanly
        gx0, gx1 = col_geo_x0 + 12, col_geo_x1 - 12
        gmid = (gx0 + gx1) / 2.0
        if kind == "outside":
            lines.append(f'<line x1="{gx0}" y1="{yc + 4:.1f}" x2="{gx1}" y2="{yc + 4:.1f}" stroke="{RULE}" stroke-width="1" stroke-dasharray="3 3"/>')
            lines.append(f'<polygon points="{gmid:.1f},{yc - 13:.1f} {gmid + 6:.1f},{yc - 7:.1f} {gmid:.1f},{yc - 1:.1f} {gmid - 6:.1f},{yc - 7:.1f}" fill="{MUTED}"/>')
            lines.append(f'<text x="{gmid + 12:.1f}" y="{yc - 4:.1f}" font-family="{FONT_SANS}" font-size="8.2" font-style="italic" fill="{MUTED}">Atemporal point</text>')
        elif kind == "twoway":
            lines.append(f'<line x1="{gx0 + 8}" y1="{yc:.1f}" x2="{gx1 - 8}" y2="{yc:.1f}" stroke="{col}" stroke-width="1.8"/>')
            lines.append(f'<polygon points="{gx0},{yc:.1f} {gx0 + 9},{yc - 4.5:.1f} {gx0 + 9},{yc + 4.5:.1f}" fill="{col}"/>')
            lines.append(f'<polygon points="{gx1},{yc:.1f} {gx1 - 9},{yc - 4.5:.1f} {gx1 - 9},{yc + 4.5:.1f}" fill="{col}"/>')
            lines.append(f'<text x="{gmid:.1f}" y="{yc - 8:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">no origin  •  no terminus</text>')
        elif kind == "segment":
            sx0, sx1 = gx0 + 70, gx1 - 95
            lines.append(f'<line x1="{gx0}" y1="{yc:.1f}" x2="{gx1}" y2="{yc:.1f}" stroke="{RULE_FAINT}" stroke-width="1"/>')
            lines.append(f'<line x1="{sx0}" y1="{yc:.1f}" x2="{sx1}" y2="{yc:.1f}" stroke="{col}" stroke-width="3.2"/>')
            lines.append(f'<circle cx="{sx0}" cy="{yc:.1f}" r="4.2" fill="{col}"/>')
            lines.append(f'<circle cx="{sx1}" cy="{yc:.1f}" r="4.2" fill="{col}"/>')
            lines.append(f'<text x="{sx0}" y="{yc - 9:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{INK}">t{sub("0")}</text>')
            lines.append(f'<text x="{sx1}" y="{yc - 9:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{INK}">t{sub("1")}</text>')
            lines.append(f'<text x="{(sx0 + sx1)/2:.1f}" y="{yc + 13:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.0" fill="{MUTED}">~4,000 weeks</text>')
        elif kind == "loop":
            lines.append(f'<line x1="{gx0}" y1="{yc + 6:.1f}" x2="{gx0 + 95}" y2="{yc + 6:.1f}" stroke="{RULE}" stroke-width="1.2"/>')
            cx, cy_l, rx, ry = gmid + 8, yc, 54, 13
            lines.append(f'<ellipse cx="{cx:.1f}" cy="{cy_l:.1f}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="1.9"/>')
            # Arrowhead on top of loop pointing right
            lines.append(f'<polygon points="{cx + 8:.1f},{cy_l - ry:.1f} {cx - 1:.1f},{cy_l - ry - 4:.1f} {cx - 1:.1f},{cy_l - ry + 4:.1f}" fill="{col}"/>')
            # Arrowhead on bottom pointing left
            lines.append(f'<polygon points="{cx - 8:.1f},{cy_l + ry:.1f} {cx + 1:.1f},{cy_l + ry - 4:.1f} {cx + 1:.1f},{cy_l + ry + 4:.1f}" fill="{col}"/>')
            lines.append(f'<circle cx="{cx - rx:.1f}" cy="{cy_l:.1f}" r="3.6" fill="{PAPER}" stroke="{col}" stroke-width="1.8"/>')
            lines.append(f'<text x="{cx + rx + 8:.1f}" y="{cy_l + 3:.1f}" font-family="{FONT_MONO}" font-size="8.0" fill="{col}">Feb 2 · 06:00</text>')
        elif kind == "ray":
            rx0 = gx0 + 36
            ry_main = yc + 2
            # Dotted pre-birth history
            lines.append(f'<line x1="{gx0}" y1="{ry_main:.1f}" x2="{rx0}" y2="{ry_main:.1f}" stroke="{RULE}" stroke-width="1.1" stroke-dasharray="2 3"/>')
            # Bold Forest semi-infinite ray
            lines.append(f'<line x1="{rx0}" y1="{ry_main:.1f}" x2="{gx1 - 8}" y2="{ry_main:.1f}" stroke="{P7_FOREST}" stroke-width="3.2"/>')
            lines.append(f'<polygon points="{gx1 + 2},{ry_main:.1f} {gx1 - 10},{ry_main - 5.5:.1f} {gx1 - 10},{ry_main + 5.5:.1f}" fill="{P7_FOREST}"/>')
            # Expanding "subtotal" horizon arcs above the ray (Urantia 118:0.12 + widening time-units)
            sub_xs = [rx0 + 42, rx0 + 102, rx0 + 178, rx0 + 266]
            sub_lbls = ["I–II", "S₁", "S₂", "S₃ → ∞"]
            prev_x = rx0
            for sx_node, slbl in zip(sub_xs, sub_lbls):
                mx_arc = (prev_x + sx_node) / 2.0
                arc_h = 8 + (sx_node - prev_x) * 0.14
                lines.append(
                    f'<path d="M {prev_x:.1f} {ry_main - 3:.1f} Q {mx_arc:.1f} {ry_main - arc_h - 6:.1f} {sx_node:.1f} {ry_main - 3:.1f}" '
                    f'fill="none" stroke="{BRASS}" stroke-width="1.1" opacity="0.85"/>'
                )
                lines.append(f'<circle cx="{sx_node:.1f}" cy="{ry_main:.1f}" r="3.4" fill="{LINEN}" stroke="{BRASS}" stroke-width="1.6"/>')
                lines.append(f'<text x="{sx_node:.1f}" y="{ry_main + 15:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" fill="{INK_SOFT}">{slbl}</text>')
                prev_x = sx_node
            # Prominent mortal origin anchor t0
            lines.append(f'<circle cx="{rx0:.1f}" cy="{ry_main:.1f}" r="5.5" fill="{LINEN}" stroke="{BRASS}" stroke-width="2.2"/>')
            lines.append(f'<circle cx="{rx0:.1f}" cy="{ry_main:.1f}" r="2.2" fill="{BRASS}"/>')
            lines.append(f'<text x="{rx0:.1f}" y="{ry_main - 11:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{BRASS}">t{sub("0")}</text>')
            lines.append(f'<text x="{rx0:.1f}" y="{ry_main + 16:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.6" font-weight="600" fill="{INK}">Birth</text>')

        # Right-hand philosophical description (clean 2-line wrap for readability)
        if kind == "ray":
            lines.append(f'<text x="{col_note}" y="{yc - 8:.1f}" font-family="{FONT_SANS}" font-size="9.4" font-weight="600" fill="{INK}">Real mortal origin t{sub("0")} + unbounded future.</text>')
            lines.append(f'<text x="{col_note}" y="{yc + 6:.1f}" font-family="{FONT_SANS}" font-size="8.9" fill="{INK_SOFT}">Branching into secular survival or progressive ascent</text>')
            lines.append(f'<text x="{col_note}" y="{yc + 18:.1f}" font-family="{FONT_SANS}" font-size="8.7" font-style="italic" fill="{P7_FOREST}">via meaningful “subtotals” (S₁, S₂, S₃…) &amp; widening time-units.</text>')
        else:
            # Wrap into at most 2 crisp lines around ~46 chars
            words = desc.split()
            l1, l2 = [], []
            for w in words:
                if len(" ".join(l1 + [w])) <= 46 and not l2:
                    l1.append(w)
                else:
                    l2.append(w)
            lines.append(f'<text x="{col_note}" y="{yc - 2:.1f}" font-family="{FONT_SANS}" font-size="9.0" fill="{INK_SOFT}">{esc(" ".join(l1))}</text>')
            if l2:
                lines.append(f'<text x="{col_note}" y="{yc + 10.5:.1f}" font-family="{FONT_SANS}" font-size="9.0" fill="{INK_SOFT}">{esc(" ".join(l2))}</text>')

        y_cur += rh

    lines.append("</svg>")
    return "\n".join(lines)


def build_ch22_six_epochs_matrix_svg() -> str:
    """Ch. 22 Visual Atlas (900 x 695): Trajectories of Meaning + Six Epochs Comparative Matrix."""
    W, H = 900, 695
    lines = [svg_open(W, H, "The Six Epochs of an Immortal Mind: meaning trajectories and comparative synthesis matrix")]

    # ================= PART A: TOP TRAJECTORY CHART (y = 0..226) =================
    lines.append(f'<text x="0" y="13" font-family="{FONT_SANS}" font-size="9.2" font-weight="700" letter-spacing="1.4" fill="{P7_FOREST}">A. TRAJECTORIES OF VITAL MEANING ACROSS UNBOUNDED TIME (LOGARITHMIC EPOCH AXIS)</text>')
    lines.append(f'<text x="{W}" y="13" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">Static tedium vs. repeatable joy &amp; progressive subtotals</text>')

    gx, gy, gw, gh = 52, 30, W - 64, 152

    # Subtle vertical epoch bands
    band_w = gw / 6.0
    epoch_short = [
        ("I", "30–120 yr", "Euphoria"),
        ("II", "120–300 yr", "Urgency Crisis"),
        ("III", "300–1,000 yr", "Mastery"),
        ("IV", "10³–10⁴ yr", "Mayfly Love"),
        ("V", "10⁴–10⁷ yr", "Memory Horizon"),
        ("VI", "Deep Time → ∞", "Cosmic Patience"),
    ]
    for i, (rom, span, nm) in enumerate(epoch_short):
        bx = gx + i * band_w
        if i % 2 == 1:
            lines.append(f'<rect x="{bx:.1f}" y="{gy}" width="{band_w:.1f}" height="{gh}" fill="{LINEN}" opacity="0.65"/>')
        lines.append(f'<line x1="{bx:.1f}" y1="{gy}" x2="{bx:.1f}" y2="{gy + gh}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')
        cx = bx + band_w / 2.0
        lines.append(f'<text x="{cx:.1f}" y="{gy + gh + 15}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{INK}">Epoch {rom} · {esc(nm)}</text>')
        lines.append(f'<text x="{cx:.1f}" y="{gy + gh + 27}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="{MUTED}">{span}</text>')

    # Horizontal faint reference lines
    for frac, ylbl in [(0.15, "Low"), (0.50, "Mid"), (0.88, "High")]:
        yy = gy + gh * (1.0 - frac)
        lines.append(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="{RULE_FAINT}" stroke-width="0.7"/>')
        lines.append(f'<text x="{gx - 8}" y="{yy + 3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.0" fill="{MUTED}">{ylbl}</text>')

    # L-axes
    lines.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{INK}" stroke-width="1.1"/>')
    lines.append(
        f'<text x="14" y="{gy + gh/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="600" '
        f'fill="{MUTED}" transform="rotate(-90 14 {gy + gh/2:.1f})">Vital Meaning &amp; Horizon</text>'
    )

    def px(u: float) -> float:
        """u in [0..6] across the 6 epochs."""
        return gx + (u / 6.0) * gw

    def py(v: float) -> float:
        """v in [0..1] vertical vitality."""
        return gy + gh * (1.0 - v)

    # 1. Williams' Makropulos Collapse (dashed carmine): high in I, collapses in II-III, flatlines low
    pts_w = []
    for k in range(61):
        u = 6.0 * k / 60.0
        if u < 0.7:
            v = 0.42 + 0.34 * math.sin((u / 0.7) * math.pi * 0.5)
        elif u < 2.2:
            v = 0.76 - 0.58 * ((u - 0.7) / 1.5) ** 1.3
        else:
            v = 0.18 - 0.06 * ((u - 2.2) / 3.8)
        pts_w.append(f"{px(u):.1f},{py(v):.1f}")
    lines.append(f'<polyline points="{" ".join(pts_w)}" fill="none" stroke="{P5_CARMINE}" stroke-width="2.0" stroke-dasharray="6 4"/>')

    # 2. Groundhog Day Loop Alchemy (dotted brass, spans Epochs I -> III.4): dip in II, sharp rise via craft/empathy, caps at loop boundary
    pts_g = []
    for k in range(36):
        u = 3.3 * k / 35.0
        if u < 0.7:
            v = 0.42 + 0.30 * (u / 0.7)
        elif u < 1.65:
            v = 0.72 - 0.44 * math.sin(((u - 0.7) / 0.95) * math.pi * 0.5)
        else:
            v = 0.28 + 0.46 * (1.0 - math.exp(-1.9 * (u - 1.65)))
        pts_g.append(f"{px(u):.1f},{py(v):.1f}")
    lines.append(f'<polyline points="{" ".join(pts_g)}" fill="none" stroke="{BRASS}" stroke-width="2.1" stroke-dasharray="2.5 3"/>')
    lines.append(f'<circle cx="{px(3.3):.1f}" cy="{py(0.72):.1f}" r="3.6" fill="{BRASS}"/>')

    # 3. Fischer Repeatable Joy & Urantia Book Progressive Subtotals (bold forest): dips in II, overcomes via III mastery & IV love, rises through rhythmic subtotals S1..S4
    pts_u = []
    for k in range(121):
        u = 6.0 * k / 120.0
        if u < 0.7:
            v = 0.42 + 0.34 * math.sin((u / 0.7) * math.pi * 0.5)
        elif u < 1.55:
            v = 0.76 - 0.32 * math.sin(((u - 0.7) / 0.85) * math.pi * 0.5)
        else:
            base = 0.44 + 0.48 * (1.0 - math.exp(-0.55 * (u - 1.55)))
            ripple = 0.032 * math.sin((u - 1.55) * math.pi * 2.0)
            v = min(0.95, base + ripple)
        pts_u.append(f"{px(u):.1f},{py(v):.1f}")
    lines.append(f'<polyline points="{" ".join(pts_u)}" fill="none" stroke="{P7_FOREST}" stroke-width="2.6"/>')

    # Mark meaningful "subtotals" S1..S4 along the ascending forest curve
    subtotal_pts = [(2.55, 0.67, "S₁"), (3.55, 0.78, "S₂"), (4.55, 0.85, "S₃"), (5.55, 0.90, "S₄ → ∞")]
    for su, sv, slbl in subtotal_pts:
        lines.append(f'<circle cx="{px(su):.1f}" cy="{py(sv):.1f}" r="4.3" fill="{PAPER}" stroke="{BRASS}" stroke-width="2.0"/>')
        lines.append(f'<text x="{px(su):.1f}" y="{py(sv) - 8:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{P7_FOREST}">{slbl}</text>')

    # Direct inline curve annotations (Tufte style, zero boxed legend!)
    lines.append(f'<text x="{px(5.92):.1f}" y="{py(0.66):.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.8" font-weight="700" fill="{P7_FOREST}">Fischer Repeatable Joy &amp; Urantia Progressive Subtotals</text>')
    lines.append(f'<text x="{px(2.85):.1f}" y="{py(0.46):.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.4" font-weight="600" fill="{BRASS}">Groundhog Day loop mastery</text>')
    lines.append(f'<text x="{px(5.92):.1f}" y="{py(0.14) - 8:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.6" font-weight="700" fill="{P5_CARMINE}">Williams’s Makropulos Collapse (fixed desires → tedium)</text>')

    # ================= PART B: SIX EPOCHS COMPARATIVE MATRIX (y = 228..692) =================
    y_m = 232
    lines.append(f'<line x1="0" y1="{y_m}" x2="{W}" y2="{y_m}" stroke="{INK}" stroke-width="1.2"/>')
    lines.append(f'<text x="0" y="{y_m + 17}" font-family="{FONT_SANS}" font-size="9.2" font-weight="700" letter-spacing="1.4" fill="{P7_FOREST}">B. THE SIX PSYCHOLOGICAL EPOCHS &amp; EXPANDING TIME-UNITS MATRIX</text>')

    # Column x-positions
    c_ep = 0       # width 128
    c_psy = 136    # width 176
    c_sec = 322    # width 206
    c_ura = 538    # width 232
    c_tu = 780     # width 120

    y_th = y_m + 34
    lines.append(f'<text x="{c_ep}" y="{y_th}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.1" fill="{MUTED}">EPOCH &amp; SPAN</text>')
    lines.append(f'<text x="{c_psy}" y="{y_th}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.1" fill="{MUTED}">INNER SHIFT</text>')
    lines.append(f'<text x="{c_sec}" y="{y_th}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.1" fill="{MUTED}">SECULAR PHILOSOPHY &amp; LITERATURE</text>')
    lines.append(f'<text x="{c_ura}" y="{y_th}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.1" fill="{MUTED}">URANTIA BOOK SYNTHESIS</text>')
    lines.append(f'<text x="{c_tu}" y="{y_th}" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" letter-spacing="1.1" fill="{MUTED}">TIME-UNIT SCALE</text>')
    lines.append(f'<line x1="0" y1="{y_th + 6}" x2="{W}" y2="{y_th + 6}" stroke="{INK}" stroke-width="0.9"/>')

    matrix_rows = [
        (
            "EPOCH I", "Years 30–120", P4_TEAL,
            ["Euphoria of Margin", "Death of hurry & FOMO;", "fearless career pivots."],
            ["Phil Connors’ early binge;", "freedom from biological", "deadlines & regret."],
            ["Mortal life as “vestibule”", "(112:0.1): initial arena for", "free-will moral choice."],
            "Days → Years", 0.18,
        ),
        (
            "EPOCH II", "Years 120–300", P5_CARMINE,
            ["Collapse of Urgency", "Decade-long delay;", "first sting of tedium."],
            ["Williams (1973) Makropulos", "dilemma; Hägglund (2019):", "scarcity fuels devotion."],
            ["Warning against stagnation:", "“All static, dead, concepts", "are potentially evil” (118)."],
            "Decades", 0.32,
        ),
        (
            "EPOCH III", "Years 300–1,000", BRASS,
            ["Crucible of Mastery", "Status fades; pure craft,", "music, science & poetry."],
            ["Groundhog Day turning point:", "piano, ice sculpture & service", "pursued for intrinsic beauty."],
            ["Infinite-series “subtotals”", "(118:0.12): full joy at each", "stage awakens next horizon."],
            "Centuries", 0.48,
        ),
        (
            "EPOCH IV", "10³–10⁴ Years", P3_CORAL,
            ["Mayfly Paradox", "Surviving loved ones;", "numbness → tender care."],
            ["Beauvoir (1946) Fosca’s grief;", "learning to cherish mortals", "precisely for their brevity."],
            ["Time as insulating medium", "(118:9.1) & widening circle", "of evolutionary fellowship."],
            "Civilizations", 0.65,
        ),
        (
            "EPOCH V", "10⁴–10⁷ Years", P2_INDIGO,
            ["Memory Horizon", "Finite cortical synapses;", "serial Ship of Theseus."],
            ["Borges (Funes, The Immortal);", "Janet (1877) log compression;", "curating external archives."],
            ["Enlarging perception (130:7):", "mind outgrows narrow sequence", "toward panoramic wholeness."],
            "Geological Eras", 0.82,
        ),
        (
            "EPOCH VI", "Deep Time → ∞", P7_FOREST,
            ["Cosmic Patience", "Attention, growth &", "service become infinite."],
            ["Fischer (1994, 2023): deep", "repeatable joys inside an", "open, ever-changing cosmos."],
            ["Time Unit of Maturity (118:1):", "live more intensely in Now", "while escaping its narrowness."],
            "Panoramic Now", 1.00,
        ),
    ]

    row_h = 68.5
    y_row = y_th + 10
    for idx, (ep, span, col, psy_lines, sec_lines, ura_lines, tu_lbl, tu_frac) in enumerate(matrix_rows):
        if idx == 5:
            lines.append(f'<rect x="0" y="{y_row:.1f}" width="{W}" height="{row_h:.1f}" fill="{LINEN}"/>')
        lines.append(f'<rect x="0" y="{y_row + 5:.1f}" width="3.2" height="{row_h - 10:.1f}" fill="{col}"/>')
        lines.append(f'<line x1="0" y1="{y_row + row_h:.1f}" x2="{W}" y2="{y_row + row_h:.1f}" stroke="{RULE_FAINT}" stroke-width="0.8"/>')

        # Col 1: Epoch & Span
        lines.append(f'<text x="11" y="{y_row + 22:.1f}" font-family="{FONT_SANS}" font-size="10.0" font-weight="700" letter-spacing="0.6" fill="{col}">{ep}</text>')
        lines.append(f'<text x="11" y="{y_row + 37:.1f}" font-family="{FONT_MONO}" font-size="8.6" fill="{INK_SOFT}">{esc(span)}</text>')

        # Col 2: Psychological shift
        lines.append(f'<text x="{c_psy}" y="{y_row + 20:.1f}" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" fill="{INK}">{esc(psy_lines[0])}</text>')
        lines.append(f'<text x="{c_psy}" y="{y_row + 34:.1f}" font-family="{FONT_SANS}" font-size="8.6" fill="{INK_SOFT}">{esc(psy_lines[1])}</text>')
        lines.append(f'<text x="{c_psy}" y="{y_row + 47:.1f}" font-family="{FONT_SANS}" font-size="8.6" fill="{INK_SOFT}">{esc(psy_lines[2])}</text>')

        # Col 3: Secular philosophy
        for li, txt in enumerate(sec_lines):
            fw = "600" if li == 0 else "400"
            fc = INK if li == 0 else INK_SOFT
            lines.append(f'<text x="{c_sec}" y="{y_row + 20 + li * 13.5:.1f}" font-family="{FONT_SANS}" font-size="8.6" font-weight="{fw}" fill="{fc}">{esc(txt)}</text>')

        # Col 4: Urantia synthesis
        for li, txt in enumerate(ura_lines):
            fw = "600" if li == 0 else "400"
            fc = P7_FOREST if (idx == 5 and li == 0) else (INK if li == 0 else INK_SOFT)
            lines.append(f'<text x="{c_ura}" y="{y_row + 20 + li * 13.5:.1f}" font-family="{FONT_SANS}" font-size="8.6" font-weight="{fw}" fill="{fc}">{esc(txt)}</text>')

        # Col 5: Expanding Time-Unit proportional bar
        bar_max = 116
        bw_val = bar_max * tu_frac
        lines.append(f'<text x="{c_tu}" y="{y_row + 21:.1f}" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{col}">{esc(tu_lbl)}</text>')
        lines.append(f'<rect x="{c_tu}" y="{y_row + 28:.1f}" width="{bar_max}" height="7" fill="{RULE_FAINT}"/>')
        lines.append(f'<rect x="{c_tu}" y="{y_row + 28:.1f}" width="{bw_val:.1f}" height="7" fill="{col}"/>')
        if idx == 5:
            lines.append(f'<text x="{c_tu}" y="{y_row + 49:.1f}" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{MUTED}">Past + Present + Future</text>')
        else:
            unit_notes = ["Immediate impulse", "Deferred urgency", "Craft horizon", "Multi-generational", "Archival memory"]
            lines.append(f'<text x="{c_tu}" y="{y_row + 49:.1f}" font-family="{FONT_SANS}" font-size="7.8" font-style="italic" fill="{MUTED}">{unit_notes[idx]}</text>')

        y_row += row_h

    lines.append("</svg>")
    return "\n".join(lines)


def build_bm_master_equations_svg() -> str:
    """Back Matter Visual Atlas (900 x 695): The Twelve Key Equations of Time (3 cols x 4 rows)."""
    W, H = 900, 695
    lines = [svg_open(W, H, "The Twelve Key Equations of Time spanning horology, deep time, mind, relativity, thermodynamics, and quantum gravity")]

    cols = 3
    col_gap, row_gap = 24, 18
    cw = (W - (cols - 1) * col_gap) / cols
    ch = 160

    def draw_radical(x: float, y_base: float, inner_w: float, height: float = 24, color: str = INK) -> None:
        """Crisp mathematical square-root vector polyline with top vinculum."""
        lines.append(
            f'<polyline points="{x:.1f},{y_base - 8:.1f} {x + 4:.1f},{y_base - 10:.1f} '
            f'{x + 8:.1f},{y_base + 1:.1f} {x + 14:.1f},{y_base - height:.1f} '
            f'{x + 14 + inner_w:.1f},{y_base - height:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="1.35" stroke-linejoin="miter"/>'
        )

    cards = [
        # Row 1: Horology & Deep Time
        ("01", "PART I • HOROLOGY", "Pendulum Isochronism", P1_BRASS, "pendulum",
         "Huygens (1656). Small-angle swing period depends only on length L and gravity g, cutting daily drift 60×."),
        ("02", "PART I • CALENDARS", "Gregorian Leap Rule", P1_BRASS, "gregorian",
         "Lilius & Gregory XIII (1582). Matches the 365.24219-day tropical year to 1 day in ~3,300 years."),
        ("03", "PART II • DEEP TIME", "Radiometric Decay Law", P2_INDIGO, "radiometric",
         "Rutherford & Patterson. ²³⁸U → ²⁰⁶Pb (t½ = 4.468 Gyr) locks Earth’s birth at 4.54 ± 0.05 Gyr."),
        # Row 2: Scale & Psychology
        ("04", "PART II • QUANTUM SCALE", "Planck Time", P2_INDIGO, "planck",
         "Scale where gravity and quantum mechanics merge; classical smooth spacetime dissolves below Planck time."),
        ("05", "PART II • DEEP FUTURE", "Cosmological Decade", P2_INDIGO, "decade",
         "Adams & Laughlin (1997). Compresses 150 orders of cosmic evolution: we live at η ≈ 10.14."),
        ("06", "PART III • FELT TIME", "Janet’s Proportionality", P3_CORAL, "janet",
         "Paul Janet (1877). Perceived duration of a year scales inversely with lived age A (plus novelty density)."),
        # Row 3: Relativity
        ("07", "PART IV • SPECIAL RELATIVITY", "Lorentz Time Dilation", P4_TEAL, "lorentz",
         "Einstein (1905). Moving clocks run slow by γ; confirmed by muons, jets, and GPS (−7.2 µs/day)."),
        ("08", "PART IV • 4D GEOMETRY", "Minkowski Interval", P4_TEAL, "minkowski",
         "Minkowski (1908). Invariant 4D separation uniting space & time; light cones obey ds² = 0."),
        ("09", "PART IV • GENERAL RELATIVITY", "Schwarzschild Redshift", P4_TEAL, "schwarzschild",
         "Einstein (1915). Deeper gravity slows proper time τ: GPS gains +45.9 µs/day; resolved at 1 mm."),
        # Row 4: Entropy & Quantum Gravity
        ("10", "PART V • THERMODYNAMICS", "Boltzmann Entropy", P5_CARMINE, "boltzmann",
         "Boltzmann (1877). Counts microstates Ω; macroscopic arrow flows from the Big Bang’s low-entropy start."),
        ("11", "PART V • QUANTUM TIME", "Energy–Time Uncertainty", P5_CARMINE, "uncertainty",
         "Mandelstam–Tamm (1945). Sets the quantum speed limit for a state to evolve to an orthogonal state."),
        ("12", "PART V–VI • QUANTUM GRAVITY", "Wheeler–DeWitt Equation", P6_VIOLET, "wdw",
         "DeWitt (1967). Time t vanishes from canonical quantum gravity, motivating Page–Wootters clocks."),
    ]

    for idx, (num, part_lbl, title, col, eq_key, note) in enumerate(cards):
        r, c = divmod(idx, cols)
        x = c * (cw + col_gap)
        y = r * (ch + row_gap)

        # Subtle linen formula stage strip + top architectural accent rule (zero rounded corners!)
        lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + cw:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2.4"/>')
        lines.append(f'<text x="{x:.1f}" y="{y + 15:.1f}" font-family="{FONT_MONO}" font-size="8.0" font-weight="600" fill="{col}">{num}</text>')
        lines.append(f'<text x="{x + 20:.1f}" y="{y + 15:.1f}" font-family="{FONT_SANS}" font-size="7.3" font-weight="700" letter-spacing="1.0" fill="{MUTED}">{esc(part_lbl)}</text>')
        lines.append(f'<text x="{x:.1f}" y="{y + 34:.1f}" font-family="{FONT_DISPLAY}" font-size="15.2" fill="{INK}">{esc(title)}</text>')

        # Equation stage band (linen tint, height 56px)
        ey = y + 43
        eh = 56
        lines.append(f'<rect x="{x:.1f}" y="{ey:.1f}" width="{cw:.1f}" height="{eh:.1f}" fill="{LINEN}"/>')
        lines.append(f'<line x1="{x:.1f}" y1="{ey:.1f}" x2="{x + cw:.1f}" y2="{ey:.1f}" stroke="{RULE}" stroke-width="0.6"/>')
        lines.append(f'<line x1="{x:.1f}" y1="{ey + eh:.1f}" x2="{x + cw:.1f}" y2="{ey + eh:.1f}" stroke="{RULE}" stroke-width="0.6"/>')

        emx = x + cw / 2.0
        emy = ey + 34

        # Render each equation with true mathematical fine-press layout (EB Garamond + vector bars/radicals!)
        if eq_key == "pendulum":
            lines.append(f'<text x="{emx - 42:.1f}" y="{emy:.1f}" font-family="{FONT_DISPLAY}" font-size="20" fill="{INK}"><tspan font-style="italic">T</tspan>  =  2π</text>')
            draw_radical(emx + 17, emy + 7, 30, 32, INK)
            lines.append(f'<text x="{emx + 46:.1f}" y="{emy - 9:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-style="italic" font-size="16" fill="{INK}">L</text>')
            lines.append(f'<line x1="{emx + 34:.1f}" y1="{emy - 4:.1f}" x2="{emx + 58:.1f}" y2="{emy - 4:.1f}" stroke="{INK}" stroke-width="1.1"/>')
            lines.append(f'<text x="{emx + 46:.1f}" y="{emy + 11:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-style="italic" font-size="16" fill="{INK}">g</text>')

        elif eq_key == "gregorian":
            lines.append(f'<text x="{emx:.1f}" y="{emy - 7:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="15.5" fill="{INK}"><tspan font-style="italic">Y</tspan> = 365 + ¼ − 1/100 + 1/400</text>')
            lines.append(f'<text x="{emx:.1f}" y="{emy + 13:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.0" font-weight="600" fill="{col}">= 365.2425 mean solar days</text>')

        elif eq_key == "radiometric":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy + 2:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="19.5" fill="{INK}">'
                f'<tspan font-style="italic">N</tspan>(<tspan font-style="italic">t</tspan>) = <tspan font-style="italic">N</tspan>'
                f'<tspan dy="4" font-size="11.5">0</tspan><tspan dy="-4"> · (½)</tspan>'
                f'<tspan dy="-9" font-size="11.5" font-style="italic">t / t½</tspan></text>'
            )

        elif eq_key == "planck":
            lines.append(f'<text x="{x + 14:.1f}" y="{emy:.1f}" font-family="{FONT_DISPLAY}" font-size="18.5" fill="{INK}"><tspan font-style="italic">t</tspan><tspan dy="4" font-size="11">P</tspan><tspan dy="-4"> =</tspan></text>')
            draw_radical(x + 52, emy + 7, 36, 32, INK)
            lines.append(f'<text x="{x + 84:.1f}" y="{emy - 9:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="15.5" fill="{INK}">ħ<tspan font-style="italic">G</tspan></text>')
            lines.append(f'<line x1="{x + 69:.1f}" y1="{emy - 4:.1f}" x2="{x + 99:.1f}" y2="{emy - 4:.1f}" stroke="{INK}" stroke-width="1.1"/>')
            lines.append(f'<text x="{x + 84:.1f}" y="{emy + 12:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="15.5" fill="{INK}"><tspan font-style="italic">c</tspan><tspan dy="-5" font-size="10">5</tspan></text>')
            lines.append(f'<text x="{x + 111:.1f}" y="{emy:.1f}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{col}">≈ 5.39×10<tspan dy="-4.5" font-size="8.5">−44</tspan><tspan dy="4.5"> s</tspan></text>')

        elif eq_key == "decade":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy - 2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="17.5" fill="{INK}">'
                f'η = log<tspan dy="4" font-size="10.5">10</tspan><tspan dy="-4">( </tspan><tspan font-family="{FONT_DISPLAY}" font-style="italic" font-size="19">t</tspan> / 1 yr )</text>'
            )
            lines.append(f'<text x="{emx:.1f}" y="{emy + 15:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.0" fill="{col}">Primordial (−50)  →  Dark Era (&gt;101)</text>')

        elif eq_key == "janet":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy - 4:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="19.5" fill="{INK}">'
                f'Δ<tspan font-style="italic">t</tspan><tspan dy="4" font-size="10.5">subj</tspan><tspan dy="-4">  ~  Δ</tspan><tspan font-style="italic">t</tspan> / <tspan font-style="italic">A</tspan></text>'
            )
            lines.append(f'<text x="{emx:.1f}" y="{emy + 15:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" fill="{col}">1 yr = 20% at age 5  •  2% at age 50</text>')

        elif eq_key == "lorentz":
            lines.append(f'<text x="{x + 14:.1f}" y="{emy:.1f}" font-family="{FONT_DISPLAY}" font-size="18.5" fill="{INK}">Δ<tspan font-style="italic">t</tspan> = γΔτ ,  γ =</text>')
            # Fraction 1 / sqrt(1 - v^2/c^2)
            fx = x + 196
            lines.append(f'<text x="{fx:.1f}" y="{emy - 11:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="15.5" fill="{INK}">1</text>')
            lines.append(f'<line x1="{fx - 52:.1f}" y1="{emy - 6:.1f}" x2="{fx + 52:.1f}" y2="{emy - 6:.1f}" stroke="{INK}" stroke-width="1.1"/>')
            draw_radical(fx - 50, emy + 15, 86, 17, INK)
            lines.append(f'<text x="{fx + 7:.1f}" y="{emy + 16:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="14.5" fill="{INK}">1 − <tspan font-style="italic">v</tspan><tspan dy="-4" font-size="9">2</tspan><tspan dy="4">/</tspan><tspan font-style="italic">c</tspan><tspan dy="-4" font-size="9">2</tspan></text>')

        elif eq_key == "minkowski":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy + 2:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="18.5" fill="{INK}">'
                f'<tspan font-style="italic">ds</tspan><tspan dy="-6" font-size="11">2</tspan><tspan dy="6"> = −</tspan>'
                f'<tspan font-style="italic">c</tspan><tspan dy="-6" font-size="11">2</tspan><tspan dy="6" font-style="italic">dt</tspan>'
                f'<tspan dy="-6" font-size="11">2</tspan><tspan dy="6"> + </tspan>'
                f'<tspan font-style="italic">dx</tspan><tspan dy="-6" font-size="11">2</tspan><tspan dy="6"> + </tspan>'
                f'<tspan font-style="italic">dy</tspan><tspan dy="-6" font-size="11">2</tspan><tspan dy="6"> + </tspan>'
                f'<tspan font-style="italic">dz</tspan><tspan dy="-6" font-size="11">2</tspan></text>'
            )

        elif eq_key == "schwarzschild":
            lines.append(f'<text x="{x + 30:.1f}" y="{emy + 1:.1f}" font-family="{FONT_DISPLAY}" font-size="18.5" fill="{INK}">Δτ = Δ<tspan font-style="italic">t</tspan></text>')
            draw_radical(x + 98, emy + 7, 126, 24, INK)
            lines.append(
                f'<text x="{x + 174:.1f}" y="{emy + 3:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="17.5" fill="{INK}">'
                f'1 − 2<tspan font-style="italic">GM</tspan> / <tspan font-style="italic">rc</tspan><tspan dy="-6" font-size="10.5">2</tspan></text>'
            )

        elif eq_key == "boltzmann":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy + 2:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="21" fill="{INK}">'
                f'<tspan font-style="italic">S</tspan> = <tspan font-style="italic">k</tspan><tspan dy="4" font-size="11.5">B</tspan>'
                f'<tspan dy="-4"> ln Ω  ,   Δ</tspan><tspan font-style="italic">S</tspan> ≥ 0</text>'
            )

        elif eq_key == "uncertainty":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy + 2:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="21" fill="{INK}">'
                f'Δ<tspan font-style="italic">E</tspan> · Δ<tspan font-style="italic">t</tspan>  ≥  ħ / 2</text>'
            )

        elif eq_key == "wdw":
            lines.append(
                f'<text x="{emx:.1f}" y="{emy + 3:.1f}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="23" fill="{INK}">'
                f'Ĥ |Ψ⟩  =  0</text>'
            )

        # Clean 3-line wrapped caption beneath formula strip
        words = note.split()
        cap_lines: list[str] = []
        cur: list[str] = []
        for w in words:
            if len(" ".join(cur + [w])) <= 46:
                cur.append(w)
            else:
                cap_lines.append(" ".join(cur))
                cur = [w]
        if cur:
            cap_lines.append(" ".join(cur))

        for ci, cl in enumerate(cap_lines[:3]):
            lines.append(f'<text x="{x:.1f}" y="{ey + eh + 16 + ci * 13.5:.1f}" font-family="{FONT_SANS}" font-size="8.7" fill="{INK_SOFT}">{esc(cl)}</text>')

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    write_svg("p7_ladder_locator.svg", build_p7_ladder_locator_svg())
    write_svg("ch21_semi_infinite_ray.svg", build_ch21_semi_infinite_ray_svg())
    write_svg("ch22_six_epochs_matrix.svg", build_ch22_six_epochs_matrix_svg())
    write_svg("bm_master_equations.svg", build_bm_master_equations_svg())


if __name__ == "__main__":
    main()
