"""Shared Horological Observatory Atlas typography, palette, and SVG helpers.

CRITICAL CHROMIUM/SKIA PDF RULE:
  - NEVER use paint-order="stroke" or stroke="..." on <text> elements (triggers /Type3 fallback!).
  - NEVER use glyphs missing from static EBGaramond12 / IBMPlexSans / IBMPlexMono (use <tspan dy="..."> for complex superscripts/subscripts).
  - Always use transparent backgrounds floating directly on cotton (#FBF9F4) or obsidian (#0A0C0B).
  - Zero rounded UI boxes (rx="0" or omit rx).
"""

from __future__ import annotations

from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "diagrams"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Gallery Palette
PAPER = "#FBF9F4"
LINEN = "#F2ECE0"
INK = "#141821"
INK_SOFT = "#3B404C"
MUTED = "#6E6A60"
RULE = "#CFC9BC"
RULE_FAINT = "#E4DEC9"

# Seven Part Accents
P1_BRASS = "#A16D1A"
P2_INDIGO = "#1E356B"
P2_DEEP = "#111E40"
P3_CORAL = "#B5472A"
P4_TEAL = "#15605E"
P5_CARMINE = "#8E242B"
P6_VIOLET = "#4C2A85"
P7_FOREST = "#2A5B47"

BRASS = "#9E6F21"
BRASS_LIGHT = "#D4AF6A"
SLATE_BLUE = "#3C6487"

FONT_DISPLAY = "'DisplaySerif', 'EB Garamond', Georgia, serif"
FONT_SANS = "'BookSans', 'IBM Plex Sans', sans-serif"
FONT_MONO = "'BookMono', 'IBM Plex Mono', monospace"


def esc(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def svg_open(w: int, h: int, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
    )


def figure_header(lines: list[str], w: int, kicker: str, subtitle: str = "", accent: str = BRASS) -> None:
    lines.append(f'<line x1="0" y1="0.8" x2="{w}" y2="0.8" stroke="{INK}" stroke-width="1.2"/>')
    lines.append(
        f'<text x="0" y="19" font-family="{FONT_SANS}" font-size="9.4" font-weight="700" '
        f'letter-spacing="1.5" fill="{accent}">{esc(kicker)}</text>'
    )
    if subtitle:
        lines.append(
            f'<text x="0" y="38" font-family="{FONT_DISPLAY}" font-size="14.5" font-style="italic" '
            f'fill="{INK}">{esc(subtitle)}</text>'
        )


def build_ladder_locator_svg(lo_exp: float, hi_exp: float, aria: str) -> str:
    """Reusable horizontal 152-order cosmic time locator bar for Part Opener pages."""
    W, H = 820, 68
    lines = [svg_open(W, H, aria)]
    bx, bw, by = 6, W - 12, 26
    lines.append(f'<line x1="{bx}" y1="{by}" x2="{bx + bw}" y2="{by}" stroke="{RULE}" stroke-width="1.4"/>')

    def sx(exp_sec: float) -> float:
        return bx + ((exp_sec - (-44.0)) / (108.0 - (-44.0))) * bw

    x_lo, x_hi = sx(lo_exp), sx(hi_exp)
    lines.append(f'<rect x="{x_lo:.1f}" y="{by - 4}" width="{max(14, x_hi - x_lo):.1f}" height="8" fill="{BRASS}"/>')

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


def build_dark_callout_overlay(w: int, h: int, aria: str, callouts: list[tuple]) -> str:
    """Reusable museum specimen gold-hairline leader callout overlay for matte #0A0C0B specimens.
    Each callout tuple: (tx, ty, ex, ey, lx, anch, title, d1, d2)
    """
    lines = [svg_open(w, h, aria)]
    for tx, ty, ex, ey, lx, anch, title, d1, d2 in callouts:
        lines.append(f'<circle cx="{tx}" cy="{ty}" r="7" fill="none" stroke="{BRASS_LIGHT}" stroke-width="1" opacity="0.72"/>')
        lines.append(f'<circle cx="{tx}" cy="{ty}" r="2.6" fill="#FBF9F4"/>')
        lines.append(f'<polyline points="{tx},{ty} {ex},{ey} {lx},{ey}" fill="none" stroke="{BRASS_LIGHT}" stroke-width="1.15"/>')
        tx_lbl = lx - 8 if anch == "end" else lx + 8
        lines.append(f'<text x="{tx_lbl}" y="{ey - 4}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="10.0" font-weight="700" letter-spacing="1.2" fill="{BRASS_LIGHT}">{esc(title)}</text>')
        lines.append(f'<text x="{tx_lbl}" y="{ey + 12}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.6" fill="#E8E4DA">{esc(d1)}</text>')
        lines.append(f'<text x="{tx_lbl}" y="{ey + 26}" text-anchor="{anch}" font-family="{FONT_SANS}" font-size="9.6" fill="#B7B4AC">{esc(d2)}</text>')
    lines.append("</svg>")
    return "\n".join(lines)


def write_svg(filename: str, content: str) -> Path:
    path = OUT_DIR / filename
    path.write_text(content, encoding="utf-8")
    print(f"Wrote {path} ({len(content):,} bytes)")
    return path
