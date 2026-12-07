#!/usr/bin/env python3
"""
Generate all 10 custom vector SVG figures for:
  The "Pro Enough" Guide to Organic Chemistry

Run with:
  MPLCONFIGDIR=/tmp/mpl /Users/sam/.local/bin/uv run --offline --no-project \
    --with matplotlib --with numpy --with scipy python figures/make_figures.py
"""

from __future__ import annotations

import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent

# Shared Pro Enough palette
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
BORDER = "#cbd5e1"
CARD = "#f8fafc"
BLUE = "#2563eb"
BLUE_LT = "#eff6ff"
RED = "#dc2626"
RED_LT = "#fef2f2"
GREEN = "#16a34a"
GREEN_LT = "#f0fdf4"
AMBER = "#d97706"
AMBER_LT = "#fffbeb"
PURPLE = "#7c3aed"
PURPLE_LT = "#f5f3ff"

FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" style="background:#ffffff;font-family:{FONT};">\n'
        f"<defs>\n{defs}\n</defs>\n"
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def arrow_defs() -> str:
    colors = {
        "ink": INK,
        "blue": BLUE,
        "red": RED,
        "green": GREEN,
        "amber": AMBER,
        "slate": SLATE,
        "purple": PURPLE,
    }
    out = []
    for name, col in colors.items():
        out.append(
            f'<marker id="arr-{name}" viewBox="0 0 10 10" refX="8.5" refY="5" '
            f'markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
            f'<path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{col}"/></marker>'
        )
    return "\n".join(out)


def write_svg(name: str, content: str) -> None:
    path = OUT / name
    path.write_text(content, encoding="utf-8")
    print(f"Wrote {path.name} ({len(content):,} bytes)")


# ---------------------------------------------------------------------------
# Figure 1: Skeletal Structure Translation (Lewis -> Condensed -> Line-Angle)
# ---------------------------------------------------------------------------
def make_fig01() -> None:
    w, h = 760, 390
    parts = []

    # Column headers
    cols = [(20, 255, "1. Full Lewis Structure"), (290, 195, "2. Condensed Formula"), (500, 240, "3. Line-Angle (Skeletal)")]
    for x, cw, title in cols:
        parts.append(f'<rect x="{x}" y="12" width="{cw}" height="32" rx="6" fill="#0f172a"/>')
        parts.append(
            f'<text x="{x + cw/2}" y="33" text-anchor="middle" fill="#ffffff" '
            f'font-size="13" font-weight="700">{title}</text>'
        )

    # Row dividers
    row_ys = [54, 166, 278]
    row_h = 102
    for ry in row_ys:
        parts.append(f'<rect x="20" y="{ry}" width="720" height="{row_h}" rx="8" fill="{CARD}" stroke="{BORDER}" stroke-width="1"/>')
        # Arrows between columns
        parts.append(f'<line x1="276" y1="{ry+51}" x2="288" y2="{ry+51}" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#arr-slate)"/>')
        parts.append(f'<line x1="486" y1="{ry+51}" x2="498" y2="{ry+51}" stroke="{SLATE}" stroke-width="1.8" marker-end="url(#arr-slate)"/>')

    # --- ROW 1: Isobutanol ---
    ry = row_ys[0]
    parts.append(f'<text x="32" y="{ry+18}" font-size="11.5" font-weight="700" fill="{BLUE}">Isobutanol (alcohol)</text>')
    # Lewis structure of (CH3)2CH-CH2-OH simplified cleanly
    # C1(92, ry+64) -- C2(138, ry+64) -- C3(184, ry+64) -- O(224, ry+64) -- H(252, ry+64)
    # and methyl branch down from C2? Put C-branch up/down cleanly:
    # Let's place C1(72, ry+62), C2(120, ry+62), C3(168, ry+62), O(212, ry+62), H(242, ry+62)
    # Wait: isobutanol has 4 carbons: CH3-CH(CH3)-CH2-OH. Let's draw ethanol/isopropanol or isobutanol clearly without crowding!
    # Actually Isopropanol (CH3-CH(OH)-CH3) is MUCH cleaner in a 102px Lewis row and crystal clear!
    # Wait: let's draw 1-Propanol (CH3-CH2-CH2-OH) — 3 carbons + OH fits Lewis beautifully with every single H drawn!
    parts[-1] = f'<text x="32" y="{ry+18}" font-size="11.5" font-weight="700" fill="{BLUE}">1-Propanol (alcohol)</text>'
    cy = ry + 60
    xs = [70, 118, 166]
    # C-C-C-O-H bonds
    parts.append(f'<line x1="80" y1="{cy}" x2="108" y2="{cy}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'<line x1="128" y1="{cy}" x2="156" y2="{cy}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'<line x1="176" y1="{cy}" x2="204" y2="{cy}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'<line x1="224" y1="{cy}" x2="244" y2="{cy}" stroke="{RED}" stroke-width="1.8"/>')
    # H bonds around C1, C2, C3
    parts.append(f'<line x1="45" y1="{cy}" x2="60" y2="{cy}" stroke="{SLATE}" stroke-width="1.4"/>')
    parts.append(f'<text x="37" y="{cy+4}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
    for cx in xs:
        parts.append(f'<line x1="{cx}" y1="{cy-11}" x2="{cx}" y2="{cy-24}" stroke="{SLATE}" stroke-width="1.4"/>')
        parts.append(f'<line x1="{cx}" y1="{cy+11}" x2="{cx}" y2="{cy+24}" stroke="{SLATE}" stroke-width="1.4"/>')
        parts.append(f'<text x="{cx}" y="{cy-27}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
        parts.append(f'<text x="{cx}" y="{cy+35}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
        parts.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<text x="214" y="{cy+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<text x="252" y="{cy+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">H</text>')
    # Lone pairs on O
    for dx in (-3, 3):
        parts.append(f'<circle cx="{214+dx}" cy="{cy-11}" r="1.5" fill="{RED}"/>')
        parts.append(f'<circle cx="{214+dx}" cy="{cy+11}" r="1.5" fill="{RED}"/>')

    # Condensed col
    parts.append(f'<text x="387" y="{ry+54}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{INK}">CH₃CH₂CH₂<tspan fill="{RED}">OH</tspan></text>')
    parts.append(f'<text x="387" y="{ry+76}" text-anchor="middle" font-size="11" fill="{MUTED}">C₃H₈O (8 hydrogens)</text>')

    # Skeletal col
    sx, sy = 545, ry + 64
    parts.append(f'<polyline points="{sx},{sy} {sx+42},{sy-24} {sx+84},{sy} {sx+120},{sy-20}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')
    parts.append(f'<text x="{sx+125}" y="{sy-16}" font-size="14" font-weight="700" fill="{RED}">OH</text>')
    # Highlight implied H annotations
    for px, py, lbl, dy in [(sx, sy, "CH₃", 16), (sx+42, sy-24, "CH₂", -9), (sx+84, sy, "CH₂", 16)]:
        parts.append(f'<circle cx="{px}" cy="{py}" r="3" fill="{BLUE}"/>')
        parts.append(f'<text x="{px}" y="{py+dy}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{BLUE}">{lbl}</text>')
    parts.append(f'<text x="692" y="{ry+90}" text-anchor="middle" font-size="10" fill="{MUTED}">H on O stays drawn</text>')

    # --- ROW 2: Acetone ---
    ry = row_ys[1]
    parts.append(f'<text x="32" y="{ry+18}" font-size="11.5" font-weight="700" fill="{BLUE}">Acetone (ketone)</text>')
    cy = ry + 62
    xs2 = [86, 144, 202]
    parts.append(f'<line x1="96" y1="{cy}" x2="134" y2="{cy}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'<line x1="154" y1="{cy}" x2="192" y2="{cy}" stroke="{INK}" stroke-width="1.8"/>')
    # Double bond C=O
    parts.append(f'<line x1="141" y1="{cy-11}" x2="141" y2="{cy-30}" stroke="{RED}" stroke-width="1.8"/>')
    parts.append(f'<line x1="147" y1="{cy-11}" x2="147" y2="{cy-30}" stroke="{RED}" stroke-width="1.8"/>')
    parts.append(f'<text x="144" y="{cy-34}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">O</text>')
    # Lone pairs on O
    for dy in (-3, 3):
        parts.append(f'<circle cx="131" cy="{cy-38+dy}" r="1.5" fill="{RED}"/>')
        parts.append(f'<circle cx="157" cy="{cy-38+dy}" r="1.5" fill="{RED}"/>')
    # H's on terminal carbons
    for idx, cx in enumerate([86, 202]):
        parts.append(f'<line x1="{cx}" y1="{cy-11}" x2="{cx}" y2="{cy-24}" stroke="{SLATE}" stroke-width="1.4"/>')
        parts.append(f'<line x1="{cx}" y1="{cy+11}" x2="{cx}" y2="{cy+24}" stroke="{SLATE}" stroke-width="1.4"/>')
        parts.append(f'<text x="{cx}" y="{cy-27}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
        parts.append(f'<text x="{cx}" y="{cy+35}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
        if idx == 0:
            parts.append(f'<line x1="{cx-10}" y1="{cy}" x2="{cx-24}" y2="{cy}" stroke="{SLATE}" stroke-width="1.4"/>')
            parts.append(f'<text x="{cx-32}" y="{cy+4}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
        else:
            parts.append(f'<line x1="{cx+10}" y1="{cy}" x2="{cx+24}" y2="{cy}" stroke="{SLATE}" stroke-width="1.4"/>')
            parts.append(f'<text x="{cx+32}" y="{cy+4}" text-anchor="middle" font-size="11.5" fill="{SLATE}">H</text>')
    for cx in xs2:
        parts.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')

    # Condensed col
    parts.append(f'<text x="387" y="{ry+54}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{INK}">CH₃<tspan fill="{RED}">C(=O)</tspan>CH₃</text>')
    parts.append(f'<text x="387" y="{ry+76}" text-anchor="middle" font-size="11" fill="{MUTED}">C₃H₆O (middle C has 0 H)</text>')

    # Skeletal col
    cx_s, cy_s = 618, ry + 56
    parts.append(f'<polyline points="{cx_s-42},{cy_s+24} {cx_s},{cy_s} {cx_s+42},{cy_s+24}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')
    parts.append(f'<line x1="{cx_s-3}" y1="{cy_s-1}" x2="{cx_s-3}" y2="{cy_s-29}" stroke="{RED}" stroke-width="2.2"/>')
    parts.append(f'<line x1="{cx_s+3}" y1="{cy_s-1}" x2="{cx_s+3}" y2="{cy_s-29}" stroke="{RED}" stroke-width="2.2"/>')
    parts.append(f'<text x="{cx_s}" y="{cy_s-33}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<circle cx="{cx_s-42}" cy="{cy_s+24}" r="3" fill="{BLUE}"/>')
    parts.append(f'<circle cx="{cx_s}" cy="{cy_s}" r="3" fill="{BLUE}"/>')
    parts.append(f'<circle cx="{cx_s+42}" cy="{cy_s+24}" r="3" fill="{BLUE}"/>')
    parts.append(f'<text x="{cx_s-42}" y="{cy_s+39}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{BLUE}">CH₃</text>')
    parts.append(f'<text x="{cx_s+42}" y="{cy_s+39}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{BLUE}">CH₃</text>')
    parts.append(f'<text x="{cx_s}" y="{cy_s+32}" text-anchor="middle" font-size="10" font-weight="600" fill="{BLUE}">0 H (4 bonds)</text>')

    # --- ROW 3: Cyclohexene ---
    ry = row_ys[2]
    parts.append(f'<text x="32" y="{ry+18}" font-size="11.5" font-weight="700" fill="{BLUE}">Cyclohexene (ring + alkene)</text>')
    # Draw hexagon with explicit C and H labels around it
    cx_l, cy_l, R = 148, ry + 57, 27
    pts = []
    for k in range(6):
        ang = math.radians(-90 + k * 60)
        pts.append((cx_l + R * math.cos(ang), cy_l + R * math.sin(ang)))
    for k in range(6):
        x1, y1 = pts[k]
        x2, y2 = pts[(k + 1) % 6]
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1.6"/>')
    # Double bond on right side (pts[1] to pts[2])
    parts.append(f'<line x1="{pts[1][0]-4.5:.1f}" y1="{pts[1][1]+3:.1f}" x2="{pts[2][0]-4.5:.1f}" y2="{pts[2][1]-3:.1f}" stroke="{GREEN}" stroke-width="1.8"/>')
    # White badges with CH or CH2 at each vertex
    labels_hex = ["CH₂", "CH", "CH", "CH₂", "CH₂", "CH₂"]
    offsets = [(0, -4), (10, -2), (10, 4), (0, 6), (-12, 4), (-12, -2)]
    for (px, py), lbl, (ox, oy) in zip(pts, labels_hex, offsets):
        col = GREEN if lbl == "CH" else INK
        parts.append(f'<rect x="{px+ox-13:.1f}" y="{py+oy-7:.1f}" width="26" height="14" rx="3" fill="{CARD}"/>')
        parts.append(f'<text x="{px+ox:.1f}" y="{py+oy+3.5:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{col}">{lbl}</text>')

    # Condensed col
    parts.append(f'<text x="387" y="{ry+51}" text-anchor="middle" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{INK}">C₆H₁₀</text>')
    parts.append(f'<text x="387" y="{ry+72}" text-anchor="middle" font-size="11" fill="{MUTED}">Rings don\'t write nicely</text>')
    parts.append(f'<text x="387" y="{ry+86}" text-anchor="middle" font-size="11" fill="{MUTED}">as flat text — skeletal wins!</text>')

    # Skeletal col
    cx_r, cy_r, R2 = 618, ry + 54, 28
    pts2 = []
    for k in range(6):
        ang = math.radians(-90 + k * 60)
        pts2.append((cx_r + R2 * math.cos(ang), cy_r + R2 * math.sin(ang)))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts2)
    parts.append(f'<polygon points="{poly}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    parts.append(f'<line x1="{pts2[1][0]-5:.1f}" y1="{pts2[1][1]+3.5:.1f}" x2="{pts2[2][0]-5:.1f}" y2="{pts2[2][1]-3.5:.1f}" stroke="{GREEN}" stroke-width="2.4"/>')
    parts.append(f'<circle cx="{pts2[1][0]:.1f}" cy="{pts2[1][1]:.1f}" r="3" fill="{GREEN}"/>')
    parts.append(f'<circle cx="{pts2[2][0]:.1f}" cy="{pts2[2][1]:.1f}" r="3" fill="{GREEN}"/>')
    parts.append(f'<text x="{pts2[1][0]+26:.1f}" y="{pts2[1][1]+3:.1f}" font-size="10.5" font-weight="600" fill="{GREEN}">1 H each</text>')
    parts.append(f'<text x="{pts2[4][0]-58:.1f}" y="{pts2[4][1]+3:.1f}" font-size="10.5" font-weight="600" fill="{BLUE}">2 H each</text>')

    write_svg("fig01_skeletal_translation.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 2: 12 Core Functional Groups Visual Gallery
# ---------------------------------------------------------------------------
def make_fig02() -> None:
    w, h = 780, 500
    parts = []
    cw, ch = 178, 148
    gap_x, gap_y = 14, 14
    x0, y0 = 14, 14

    def card(col: int, row: int, name: str, sub: str, ex: str, draw_fn):
        x = x0 + col * (cw + gap_x)
        y = y0 + row * (ch + gap_y)
        parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="9" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x+12}" y="{y+22}" font-size="13" font-weight="700" fill="{INK}">{name}</text>')
        parts.append(f'<text x="{x+12}" y="{y+37}" font-size="10.5" font-weight="600" fill="{MUTED}">{sub}</text>')
        draw_fn(x + cw / 2, y + 84)
        parts.append(f'<text x="{x+cw/2}" y="{y+ch-12}" text-anchor="middle" font-size="10.5" fill="{SLATE}">{ex}</text>')

    # 1. Alkene
    def d_alkene(cx, cy):
        parts.append(f'<line x1="{cx-48}" y1="{cy+14}" x2="{cx-22}" y2="{cy}" stroke="{INK}" stroke-width="2.2"/>')
        parts.append(f'<line x1="{cx-22}" y1="{cy-3}" x2="{cx+22}" y2="{cy-3}" stroke="{BLUE}" stroke-width="2.4"/>')
        parts.append(f'<line x1="{cx-22}" y1="{cy+3}" x2="{cx+22}" y2="{cy+3}" stroke="{BLUE}" stroke-width="2.4"/>')
        parts.append(f'<line x1="{cx+22}" y1="{cy}" x2="{cx+48}" y2="{cy-14}" stroke="{INK}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">C=C π bond</text>')

    # 2. Alkyne
    def d_alkyne(cx, cy):
        parts.append(f'<line x1="{cx-52}" y1="{cy}" x2="{cx-22}" y2="{cy}" stroke="{INK}" stroke-width="2.2"/>')
        for dy in (-4.5, 0, 4.5):
            parts.append(f'<line x1="{cx-22}" y1="{cy+dy}" x2="{cx+22}" y2="{cy+dy}" stroke="{BLUE}" stroke-width="2.1"/>')
        parts.append(f'<line x1="{cx+22}" y1="{cy}" x2="{cx+52}" y2="{cy}" stroke="{INK}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">C≡C linear (180°)</text>')

    # 3. Aromatic (Benzene)
    def d_arom(cx, cy):
        r = 25
        pts = [(cx + r * math.cos(math.radians(-90 + 60 * i)), cy + r * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
        poly = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        parts.append(f'<polygon points="{poly}" fill="none" stroke="{PURPLE}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="{PURPLE}" stroke-width="1.8" stroke-dasharray="3,2.5"/>')

    # 4. Alkyl Halide
    def d_halide(cx, cy):
        parts.append(f'<polyline points="{cx-44},{cy+12} {cx-14},{cy-8} {cx+16},{cy+10}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx+16}" y1="{cy+10}" x2="{cx+38}" y2="{cy-4}" stroke="{GREEN}" stroke-width="2.4"/>')
        parts.append(f'<text x="{cx+46}" y="{cy-2}" font-size="14" font-weight="700" fill="{GREEN}">X</text>')
        parts.append(f'<text x="{cx}" y="{cy+27}" text-anchor="middle" font-size="9.5" fill="{GREEN}">X = F, Cl, Br, I</text>')

    # 5. Alcohol
    def d_alcohol(cx, cy):
        parts.append(f'<polyline points="{cx-44},{cy+12} {cx-14},{cy-8} {cx+14},{cy+10}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx+14}" y1="{cy+10}" x2="{cx+34}" y2="{cy-4}" stroke="{RED}" stroke-width="2.4"/>')
        parts.append(f'<text x="{cx+38}" y="{cy-2}" font-size="14" font-weight="700" fill="{RED}">OH</text>')

    # 6. Ether
    def d_ether(cx, cy):
        parts.append(f'<polyline points="{cx-50},{cy-8} {cx-24},{cy+10} {cx-8},{cy-2}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
        parts.append(f'<polyline points="{cx+8},{cy-2} {cx+24},{cy+10} {cx+50},{cy-8}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')

    # 7. Amine
    def d_amine(cx, cy):
        parts.append(f'<polyline points="{cx-46},{cy+12} {cx-16},{cy-8} {cx+12},{cy+10}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx+12}" y1="{cy+10}" x2="{cx+32}" y2="{cy-4}" stroke="{BLUE}" stroke-width="2.4"/>')
        parts.append(f'<text x="{cx+36}" y="{cy-2}" font-size="13.5" font-weight="700" fill="{BLUE}">NH₂</text>')

    # 8. Aldehyde
    def d_ald(cx, cy):
        parts.append(f'<polyline points="{cx-46},{cy+16} {cx-18},{cy-2} {cx+10},{cy+14}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx+7}" y1="{cy+13}" x2="{cx+7}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<line x1="{cx+13}" y1="{cy+13}" x2="{cx+13}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+10}" y="{cy-18}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
        parts.append(f'<line x1="{cx+10}" y1="{cy+14}" x2="{cx+34}" y2="{cy+2}" stroke="{INK}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+42}" y="{cy+4}" font-size="13.5" font-weight="700" fill="{INK}">H</text>')

    # 9. Ketone
    def d_ket(cx, cy):
        parts.append(f'<polyline points="{cx-48},{cy+16} {cx-22},{cy} {cx},{cy+14} {cx+22},{cy} {cx+48},{cy+16}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx-3}" y1="{cy+13}" x2="{cx-3}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<line x1="{cx+3}" y1="{cy+13}" x2="{cx+3}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx}" y="{cy-18}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')

    # 10. Carboxylic Acid
    def d_acid(cx, cy):
        parts.append(f'<polyline points="{cx-48},{cy+16} {cx-20},{cy-2} {cx+6},{cy+14}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx+3}" y1="{cy+13}" x2="{cx+3}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<line x1="{cx+9}" y1="{cy+13}" x2="{cx+9}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+6}" y="{cy-18}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
        parts.append(f'<line x1="{cx+6}" y1="{cy+14}" x2="{cx+28}" y2="{cy+2}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+32}" y="{cy+5}" font-size="13.5" font-weight="700" fill="{RED}">OH</text>')

    # 11. Ester
    def d_ester(cx, cy):
        parts.append(f'<polyline points="{cx-52},{cy+14} {cx-26},{cy-2} {cx-4},{cy+14}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx-7}" y1="{cy+13}" x2="{cx-7}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<line x1="{cx-1}" y1="{cy+13}" x2="{cx-1}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx-4}" y="{cy-18}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
        parts.append(f'<line x1="{cx-4}" y1="{cy+14}" x2="{cx+15}" y2="{cy+2}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+22}" y="{cy+5}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
        parts.append(f'<polyline points="{cx+29},{cy+3} {cx+46},{cy+14} {cx+60},{cy+2}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')

    # 12. Amide
    def d_amide(cx, cy):
        parts.append(f'<polyline points="{cx-48},{cy+16} {cx-20},{cy-2} {cx+4},{cy+14}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
        parts.append(f'<line x1="{cx+1}" y1="{cy+13}" x2="{cx+1}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<line x1="{cx+7}" y1="{cy+13}" x2="{cx+7}" y2="{cy-14}" stroke="{RED}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+4}" y="{cy-18}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
        parts.append(f'<line x1="{cx+4}" y1="{cy+14}" x2="{cx+26}" y2="{cy+2}" stroke="{BLUE}" stroke-width="2.2"/>')
        parts.append(f'<text x="{cx+30}" y="{cy+5}" font-size="13.5" font-weight="700" fill="{BLUE}">NH₂</text>')

    items = [
        (0, 0, "Alkene", "-ene", "e.g., olive oil, ethylene", d_alkene),
        (1, 0, "Alkyne", "-yne", "e.g., acetylene welding gas", d_alkyne),
        (2, 0, "Aromatic (Arene)", "benzene ring", "e.g., aspirin, vanillin", d_arom),
        (3, 0, "Alkyl Halide", "halo-", "e.g., leaving groups in SN2", d_halide),
        (0, 1, "Alcohol", "-ol", "e.g., ethanol, menthol", d_alcohol),
        (1, 1, "Ether", "-oxy- / ether", "e.g., THF solvent, anesthetics", d_ether),
        (2, 1, "Amine", "-amine", "e.g., caffeine, dopamine", d_amine),
        (3, 1, "Aldehyde", "-al", "e.g., cinnamaldehyde, vanillin", d_ald),
        (0, 2, "Ketone", "-one", "e.g., acetone, carvone", d_ket),
        (1, 2, "Carboxylic Acid", "-oic acid", "e.g., vinegar, ibuprofen", d_acid),
        (2, 2, "Ester", "-oate", "e.g., fruit aromas, aspirin", d_ester),
        (3, 2, "Amide", "-amide", "e.g., proteins, acetaminophen", d_amide),
    ]
    for args in items:
        card(*args)

    write_svg("fig02_functional_groups.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 3: Resonance & Electron Delocalization (Carboxylate & Allylic Cation)
# ---------------------------------------------------------------------------
def make_fig03() -> None:
    w, h = 760, 355
    parts = []

    # Panel A: Carboxylate anion
    parts.append(f'<rect x="16" y="14" width="728" height="162" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="30" y="36" font-size="13" font-weight="700" fill="{INK}">A. Carboxylate Anion (Why carboxylic acids are ~10¹¹× more acidic than alcohols)</text>')

    # Left resonance contributor
    cy = 104
    parts.append(f'<text x="48" y="{cy+5}" font-size="14" font-weight="700" fill="{INK}">R</text>')
    parts.append(f'<line x1="62" y1="{cy}" x2="96" y2="{cy}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<text x="105" y="{cy+5}" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">C</text>')
    # Top C=O
    parts.append(f'<line x1="112" y1="{cy-7}" x2="142" y2="{cy-27}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<line x1="116" y1="{cy-1}" x2="146" y2="{cy-21}" stroke="{RED}" stroke-width="2.2"/>')
    parts.append(f'<text x="155" y="{cy-23}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
    # Bottom C-O-
    parts.append(f'<line x1="113" y1="{cy+6}" x2="144" y2="{cy+26}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<text x="155" y="{cy+35}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<circle cx="170" cy="{cy+22}" r="7" fill="{RED_LT}" stroke="{RED}" stroke-width="1.2"/>')
    parts.append(f'<text x="170" y="{cy+26}" text-anchor="middle" font-size="11" font-weight="700" fill="{RED}">−</text>')
    # Lone pair dots on bottom O
    parts.append(f'<circle cx="151" cy="{cy+44}" r="1.7" fill="{BLUE}"/>')
    parts.append(f'<circle cx="159" cy="{cy+44}" r="1.7" fill="{BLUE}"/>')
    # Curved arrow 1: lone pair on bottom O -> C-O bond
    parts.append(f'<path d="M 146 {cy+42} Q 124 {cy+42} 126 {cy+20}" fill="none" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arr-blue)"/>')
    # Curved arrow 2: top C=O pi bond -> top O
    parts.append(f'<path d="M 129 {cy-18} Q 134 {cy-44} 151 {cy-38}" fill="none" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arr-blue)"/>')

    # Double-headed resonance arrow
    parts.append(f'<line x1="204" y1="{cy}" x2="254" y2="{cy}" stroke="{INK}" stroke-width="2" marker-start="url(#arr-ink)" marker-end="url(#arr-ink)"/>')
    parts.append(f'<text x="229" y="{cy-10}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{MUTED}">Resonance</text>')

    # Right resonance contributor
    ox = 236
    parts.append(f'<text x="{48+ox}" y="{cy+5}" font-size="14" font-weight="700" fill="{INK}">R</text>')
    parts.append(f'<line x1="{62+ox}" y1="{cy}" x2="{96+ox}" y2="{cy}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<text x="{105+ox}" y="{cy+5}" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">C</text>')
    # Top C-O-
    parts.append(f'<line x1="{113+ox}" y1="{cy-6}" x2="{144+ox}" y2="{cy-26}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<text x="{155+ox}" y="{cy-23}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<circle cx="{170+ox}" cy="{cy-35}" r="7" fill="{RED_LT}" stroke="{RED}" stroke-width="1.2"/>')
    parts.append(f'<text x="{170+ox}" y="{cy-31}" text-anchor="middle" font-size="11" font-weight="700" fill="{RED}">−</text>')
    # Bottom C=O
    parts.append(f'<line x1="{112+ox}" y1="{cy+7}" x2="{142+ox}" y2="{cy+27}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<line x1="{116+ox}" y1="{cy+1}" x2="{146+ox}" y2="{cy+21}" stroke="{RED}" stroke-width="2.2"/>')
    parts.append(f'<text x="{155+ox}" y="{cy+35}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')

    # Equivalence symbol -> Hybrid box
    parts.append(f'<text x="450" y="{cy+6}" text-anchor="middle" font-size="22" font-weight="700" fill="{GREEN}">≡</text>')
    parts.append(f'<rect x="478" y="48" width="250" height="114" rx="8" fill="{GREEN_LT}" stroke="{GREEN}" stroke-width="1.4"/>')
    parts.append(f'<text x="603" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="{GREEN}">True Resonance Hybrid</text>')
    hx = 480
    parts.append(f'<text x="{hx+22}" y="{cy+5}" font-size="14" font-weight="700" fill="{INK}">R</text>')
    parts.append(f'<line x1="{hx+36}" y1="{cy}" x2="{hx+70}" y2="{cy}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<text x="{hx+79}" y="{cy+5}" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<line x1="{hx+87}" y1="{cy-6}" x2="{hx+118}" y2="{cy-26}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<line x1="{hx+91}" y1="{cy-1}" x2="{hx+122}" y2="{cy-21}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="4,3"/>')
    parts.append(f'<line x1="{hx+87}" y1="{cy+6}" x2="{hx+118}" y2="{cy+26}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<line x1="{hx+91}" y1="{cy+1}" x2="{hx+122}" y2="{cy+21}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="4,3"/>')
    parts.append(f'<text x="{hx+129}" y="{cy-23}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<text x="{hx+129}" y="{cy+35}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<text x="{hx+160}" y="{cy-23}" font-size="11.5" font-weight="700" fill="{RED}">δ− (½)</text>')
    parts.append(f'<text x="{hx+160}" y="{cy+35}" font-size="11.5" font-weight="700" fill="{RED}">δ− (½)</text>')
    parts.append(f'<text x="603" y="153" text-anchor="middle" font-size="10.5" fill="{SLATE}">Equal bond lengths (1.26 Å), shared charge</text>')

    # Panel B: Allylic Carbocation
    parts.append(f'<rect x="16" y="190" width="728" height="150" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="30" y="212" font-size="13" font-weight="700" fill="{INK}">B. Allylic Carbocation (Delocalizing a positive charge across two carbons)</text>')

    cy2 = 278
    # Left: CH2=CH-CH2+
    parts.append(f'<polyline points="54,{cy2+14} 102,{cy2-14} 150,{cy2+14}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    parts.append(f'<line x1="59" y1="{cy2+19}" x2="102" y2="{cy2-6}" stroke="{BLUE}" stroke-width="2.4"/>')
    parts.append(f'<circle cx="158" cy="{cy2+2}" r="8" fill="{AMBER_LT}" stroke="{AMBER}" stroke-width="1.3"/>')
    parts.append(f'<text x="158" y="{cy2+6}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">+</text>')
    # Curved arrow moving pi bond to right bond
    parts.append(f'<path d="M 80 {cy2-4} Q 104 {cy2-36} 126 {cy2-4}" fill="none" stroke="{BLUE}" stroke-width="1.9" marker-end="url(#arr-blue)"/>')
    parts.append(f'<text x="102" y="{cy2+36}" text-anchor="middle" font-size="10.5" fill="{SLATE}">π electrons slide over</text>')

    # Resonance arrow
    parts.append(f'<line x1="204" y1="{cy2}" x2="254" y2="{cy2}" stroke="{INK}" stroke-width="2" marker-start="url(#arr-ink)" marker-end="url(#arr-ink)"/>')

    # Right: +CH2-CH=CH2
    parts.append(f'<polyline points="292,{cy2+14} 340,{cy2-14} 388,{cy2+14}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    parts.append(f'<line x1="340" y1="{cy2-6}" x2="383" y2="{cy2+19}" stroke="{BLUE}" stroke-width="2.4"/>')
    parts.append(f'<circle cx="284" cy="{cy2+2}" r="8" fill="{AMBER_LT}" stroke="{AMBER}" stroke-width="1.3"/>')
    parts.append(f'<text x="284" y="{cy2+6}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">+</text>')
    parts.append(f'<text x="340" y="{cy2+36}" text-anchor="middle" font-size="10.5" fill="{SLATE}">Atoms never move — only e⁻</text>')

    # Hybrid
    parts.append(f'<text x="450" y="{cy2+6}" text-anchor="middle" font-size="22" font-weight="700" fill="{PURPLE}">≡</text>')
    parts.append(f'<rect x="478" y="224" width="250" height="104" rx="8" fill="{PURPLE_LT}" stroke="{PURPLE}" stroke-width="1.4"/>')
    parts.append(f'<text x="603" y="243" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PURPLE}">Delocalized Allylic Hybrid</text>')
    parts.append(f'<polyline points="545,{cy2+16} 603,{cy2-14} 661,{cy2+16}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    parts.append(f'<polyline points="550,{cy2+21} 603,{cy2-6} 656,{cy2+21}" fill="none" stroke="{PURPLE}" stroke-width="2.2" stroke-dasharray="5,3"/>')
    parts.append(f'<text x="530" y="{cy2+8}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">δ+</text>')
    parts.append(f'<text x="676" y="{cy2+8}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">δ+</text>')
    parts.append(f'<text x="603" y="319" text-anchor="middle" font-size="10.5" fill="{SLATE}">Spreading charge = huge stability boost</text>')

    write_svg("fig03_resonance_hybrid.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 4: Newman Projections & Rotational Energy Profile of Butane
# ---------------------------------------------------------------------------
def make_fig04() -> None:
    w, h = 760, 410
    parts = []

    # Helper to draw a Newman projection at (cx, cy) with back dihedral angle deg (0 = top eclipsed)
    def newman(cx: float, cy: float, angle_deg: float, label: str, energy: str, accent: str):
        r = 18
        # Back bonds (drawn first, starting from circle edge)
        vis_offset = 22 if (angle_deg % 120 == 0) else 0
        back_angles = [90 - angle_deg - vis_offset, 90 - angle_deg - 120 - vis_offset, 90 - angle_deg - 240 - vis_offset]
        back_lbls = ["CH₃", "H", "H"]
        for ang, lbl in zip(back_angles, back_lbls):
            rad = math.radians(ang)
            x1 = cx + r * math.cos(rad)
            y1 = cy - r * math.sin(rad)
            x2 = cx + (r + 14) * math.cos(rad)
            y2 = cy - (r + 14) * math.sin(rad)
            col = accent if lbl == "CH₃" else SLATE
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.0"/>')
            tx = cx + (r + 25) * math.cos(rad)
            ty = cy - (r + 25) * math.sin(rad) + 3.5
            fw = "700" if lbl == "CH₃" else "500"
            parts.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="9.5" font-weight="{fw}" fill="{col}">{lbl}</text>')

        # Back carbon circle
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>')

        # Front bonds (from center)
        front_angles = [90, 210, 330]
        front_lbls = ["CH₃", "H", "H"]
        for ang, lbl in zip(front_angles, front_lbls):
            rad = math.radians(ang)
            x2 = cx + (r + 11) * math.cos(rad)
            y2 = cy - (r + 11) * math.sin(rad)
            col = BLUE if lbl == "CH₃" else INK
            parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.2"/>')
            tx = cx + (r + 22) * math.cos(rad)
            ty = cy - (r + 22) * math.sin(rad) + 3.5
            fw = "700" if lbl == "CH₃" else "500"
            parts.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="9.5" font-weight="{fw}" fill="{col}">{lbl}</text>')

        parts.append(f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{INK}"/>')
        parts.append(f'<text x="{cx}" y="{cy+64}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{accent}">{label}</text>')
        parts.append(f'<text x="{cx}" y="{cy+78}" text-anchor="middle" font-size="10.2" fill="{SLATE}">{energy}</text>')

    # Top row: 4 key Newman conformations in clean boxes
    confs = [
        (100, 0, "Totally Eclipsed (0°)", "19 kJ/mol — highest", RED),
        (287, 60, "Gauche (60°)", "3.8 kJ/mol — slight clash", AMBER),
        (473, 120, "Eclipsed (120°)", "16 kJ/mol — H/CH₃ clash", RED),
        (660, 180, "Anti (180°)", "0 kJ/mol — most stable", GREEN),
    ]
    for cx, ang, lbl, en, col in confs:
        parts.append(f'<rect x="{cx-86}" y="12" width="172" height="156" rx="8" fill="{CARD}" stroke="{BORDER}" stroke-width="1"/>')
        newman(cx, 74, ang, lbl, en, col)

    # Bottom: Rotational energy curve (0 to 360 deg)
    gx0, gx1 = 84, 716
    gy_bot, gy_top = 356, 224
    parts.append(f'<rect x="20" y="182" width="720" height="216" rx="10" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    # Grid lines
    for ej in (0, 5, 10, 15, 20):
        yy = gy_bot - (ej / 21.0) * (gy_bot - gy_top)
        parts.append(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx1}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        parts.append(f'<text x="{gx0-10}" y="{yy+4:.1f}" text-anchor="end" font-size="10.5" fill="{SLATE}">{ej}</text>')
    # Axes
    parts.append(f'<line x1="{gx0}" y1="{gy_top-6}" x2="{gx0}" y2="{gy_bot}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<line x1="{gx0}" y1="{gy_bot}" x2="{gx1+8}" y2="{gy_bot}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="38" y="284" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}" transform="rotate(-90 38 284)">Energy (kJ/mol)</text>')
    parts.append(f'<text x="{(gx0+gx1)/2}" y="388" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">Dihedral Angle Between CH₃ Groups (degrees)</text>')

    # Smooth realistic butane potential curve V(phi)
    # V(0)=19, V(60)=3.8, V(120)=16, V(180)=0
    # Cosine Fourier fit: c0 + c1 cos(x) + c2 cos(2x) + c3 cos(3x)
    # Solve:
    # 0:   c0 + c1 + c2 + c3 = 19.0
    # 60:  c0 + .5c1 - .5c2 - c3 = 3.8
    # 120: c0 - .5c1 - .5c2 + c3 = 16.0
    # 180: c0 - c1 + c2 - c3 = 0.0
    # Exact solution:
    # (0)+(180): 2c0 + 2c2 = 19 -> c0 + c2 = 9.5
    # (60)+(120): 2c0 - c2 = 19.8 -> 3c0 = 29.3 -> c0 = 9.767, c2 = -0.267
    # (0)-(180): 2c1 + 2c3 = 19 -> c1 + c3 = 9.5
    # (120)-(60): -c1 + 2c3 = 12.2 -> 3c3 = 21.7 -> c3 = 7.233, c1 = 2.267
    c0, c1, c2, c3 = 9.7667, 2.2667, -0.2667, 7.2333
    pts = []
    for deg in range(0, 361, 2):
        rad = math.radians(deg)
        val = c0 + c1 * math.cos(rad) + c2 * math.cos(2 * rad) + c3 * math.cos(3 * rad)
        px = gx0 + (deg / 360.0) * (gx1 - gx0)
        py = gy_bot - (val / 21.0) * (gy_bot - gy_top)
        pts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')

    # Tick marks & key points
    key_pts = [
        (0, 19.0, "Totally\nEclipsed", RED, 14, -10),
        (60, 3.8, "Gauche", AMBER, 0, 18),
        (120, 16.0, "Eclipsed", RED, 0, -10),
        (180, 0.0, "Anti (lowest!)", GREEN, 0, -24),
        (240, 16.0, "Eclipsed", RED, 0, -10),
        (300, 3.8, "Gauche", AMBER, 0, 18),
        (360, 19.0, "Totally\nEclipsed", RED, -18, -10),
    ]
    for deg, val, lbl, col, dx, dy in key_pts:
        px = gx0 + (deg / 360.0) * (gx1 - gx0)
        py = gy_bot - (val / 21.0) * (gy_bot - gy_top)
        parts.append(f'<line x1="{px:.1f}" y1="{gy_bot}" x2="{px:.1f}" y2="{gy_bot+5}" stroke="{INK}" stroke-width="1.4"/>')
        parts.append(f'<text x="{px:.1f}" y="{gy_bot+18}" text-anchor="middle" font-size="10.5" fill="{SLATE}">{deg}°</text>')
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>')
        lines = lbl.split("\n")
        for i, line in enumerate(lines):
            ly = py + dy + (i - (len(lines) - 1)) * 12
            parts.append(f'<text x="{px+dx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{col}">{line}</text>')

    write_svg("fig04_newman_butane.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 5: Cyclohexane Chair Flip (Axial <-> Equatorial)
# ---------------------------------------------------------------------------
def make_fig05() -> None:
    w, h = 760, 315
    parts = []

    # Left panel: Axial methyl (less stable, ~5%)
    parts.append(f'<rect x="16" y="14" width="302" height="286" rx="10" fill="{RED_LT}" stroke="#fecaca" stroke-width="1.4"/>')
    parts.append(f'<text x="167" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">Axial Methyl (~5% at 25 °C)</text>')
    parts.append(f'<text x="167" y="55" text-anchor="middle" font-size="11" fill="{SLATE}">1,3-Diaxial steric clash with axial H\'s</text>')

    # Chair 1 coordinates (C1 right-up, C2 front-right-down, C3 front-left-up, C4 left-down, C5 back-left-up, C6 back-right-down)
    # Wait: classic neat cyclohexane chair:
    # Let's define crisp coordinates for Chair 1 (right-side-up / left-side-down):
    # C1 = (242, 160) [right-up flap]
    # C2 = (205, 204) [front-right down]
    # C3 = (128, 192) [front-left up]
    # C4 = (90,  220) [left-down flap]
    # C5 = (128, 174) -> avoid overlap! Use classic wide clear projection:
    # C1 (top-right): (250, 152)
    # C2 (front-right): (212, 206)
    # C3 (front-left): (122, 194)
    # C4 (bottom-left): (82, 224)  -> Wait let's make parallel pairs exact!
    # In a real chair projection:
    #   v12 = (C2 - C1) == v45 = (C4 - C5)
    #   v23 = (C3 - C2) == v56 = (C5 - C6)
    #   v34 = (C4 - C3) == v61 = (C6 - C1)
    # Let's build Chair 1 from exact parallel vectors!
    # Set C4 = (82, 212) [leftmost, slightly lower]
    # C3 = (132, 198) [front-left, up-right]  -> v43 = (+50, -14)
    # C2 = (212, 216) [front-right, down-right] -> v32 = (+80, +18)
    # C1 = (252, 166) [rightmost, up-right] -> v21 = (+40, -50)
    # Now reverse parallel vectors for back:
    # C6 = C1 - v43 = (252-50, 166+14) = (202, 180)
    # C5 = C6 - v32 = (202-80, 180-18) = (122, 162)
    # Check C4 = C5 - v21 = (122-40, 162+50) = (82, 212) EXACT!
    # Wait: check vertical positions of C1, C3, C5 (UP carbons: axial points UP!) and C2, C4, C6 (DOWN carbons: axial points DOWN!)
    # Let's verify:
    # C1 (252, 166) is higher than C2 (212, 216) & C6 (202, 180) -> UP carbon! Axial UP!
    # C3 (132, 198) is higher than C2 (212, 216) & C4 (82, 212) -> UP carbon! Axial UP!
    # C5 (122, 162) is higher than C4 (82, 212) & C6 (202, 180) -> UP carbon! Axial UP!
    # C2, C4, C6 are all lower than their neighbors -> DOWN carbons! Axial DOWN!
    # That geometry is 100% mathematically authentic!
    c1 = (252, 166)
    c2 = (212, 216)
    c3 = (132, 198)
    c4 = (82, 212)
    c5 = (122, 162)
    c6 = (202, 180)

    def draw_chair(pts, bold_front=True):
        p1, p2, p3, p4, p5, p6 = pts
        # Back bonds (lighter/normal)
        parts.append(f'<polyline points="{p4[0]},{p4[1]} {p5[0]},{p5[1]} {p6[0]},{p6[1]} {p1[0]},{p1[1]}" fill="none" stroke="{SLATE}" stroke-width="2.2" stroke-linejoin="round"/>')
        # Front bonds (darker/slightly thicker for 3D depth)
        parts.append(f'<polyline points="{p4[0]},{p4[1]} {p3[0]},{p3[1]} {p2[0]},{p2[1]} {p1[0]},{p1[1]}" fill="none" stroke="{INK}" stroke-width="3.0" stroke-linejoin="round"/>')

    draw_chair([c1, c2, c3, c4, c5, c6])

    # Axial CH3 on C1 (straight UP)
    parts.append(f'<line x1="{c1[0]}" y1="{c1[1]}" x2="{c1[0]}" y2="{c1[1]-54}" stroke="{RED}" stroke-width="2.8"/>')
    parts.append(f'<rect x="{c1[0]-22}" y="{c1[1]-76}" width="44" height="22" rx="5" fill="{RED}"/>')
    parts.append(f'<text x="{c1[0]}" y="{c1[1]-61}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">CH₃</text>')
    # Equatorial H on C1 (pointing down-right)
    parts.append(f'<line x1="{c1[0]}" y1="{c1[1]}" x2="{c1[0]+28}" y2="{c1[1]+14}" stroke="{SLATE}" stroke-width="1.6"/>')
    parts.append(f'<text x="{c1[0]+35}" y="{c1[1]+19}" font-size="11" fill="{SLATE}">H</text>')

    # Axial H's on C3 and C5 (straight UP)
    for cx, cy in (c3, c5):
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-44}" stroke="{AMBER}" stroke-width="2.0"/>')
        parts.append(f'<text x="{cx}" y="{cy-49}" text-anchor="middle" font-size="12" font-weight="700" fill="{AMBER}">H</text>')

    # Steric clash red dashed arcs between C1-CH3 and C3-H, C5-H
    parts.append(f'<path d="M {c5[0]+10} {c5[1]-52} Q 186 92 {c1[0]-25} {c1[1]-64}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4,3" marker-start="url(#arr-red)" marker-end="url(#arr-red)"/>')
    parts.append(f'<path d="M {c3[0]+10} {c3[1]-48} Q 192 132 {c1[0]-24} {c1[1]-56}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4,3" marker-start="url(#arr-red)" marker-end="url(#arr-red)"/>')
    parts.append(f'<text x="184" y="87" text-anchor="middle" font-size="10.5" font-weight="700" fill="{RED}">Steric clash!</text>')

    # Carbon number badges on Chair 1
    for idx, (px, py, dx, dy) in enumerate([
        (c1[0], c1[1], 13, -6), (c2[0], c2[1], 4, 16), (c3[0], c3[1], -12, 16),
        (c4[0], c4[1], -14, 4), (c5[0], c5[1], -14, -4), (c6[0], c6[1], 8, -9)
    ], 1):
        parts.append(f'<text x="{px+dx}" y="{py+dy}" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">C{idx}</text>')

    parts.append(f'<text x="167" y="282" text-anchor="middle" font-size="11" font-weight="600" fill="{RED}">Higher energy (+7.6 kJ/mol)</text>')

    # Center equilibrium arrows
    parts.append(f'<line x1="330" y1="152" x2="426" y2="152" stroke="{GREEN}" stroke-width="2.8" marker-end="url(#arr-green)"/>')
    parts.append(f'<line x1="398" y1="170" x2="352" y2="170" stroke="{RED}" stroke-width="2.0" marker-end="url(#arr-red)"/>')
    parts.append(f'<text x="380" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">Ring Flip</text>')
    parts.append(f'<text x="380" y="194" text-anchor="middle" font-size="10.5" fill="{SLATE}">All axial ↔</text>')
    parts.append(f'<text x="380" y="208" text-anchor="middle" font-size="10.5" fill="{SLATE}">equatorial swap!</text>')

    # Right panel: Equatorial methyl (more stable, ~95%)
    parts.append(f'<rect x="442" y="14" width="302" height="286" rx="10" fill="{GREEN_LT}" stroke="#bbf7d0" stroke-width="1.4"/>')
    parts.append(f'<text x="593" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="{GREEN}">Equatorial Methyl (~95% at 25 °C)</text>')
    parts.append(f'<text x="593" y="55" text-anchor="middle" font-size="11" fill="{SLATE}">Points outward into open space</text>')

    # Flipped Chair 2: mirror vertical flip of Chair 1 so C1 moves DOWN-right and C4 moves UP-left!
    # Let's build Chair 2 with exact parallel vectors (left-up flap C4, right-down flap C1):
    # Shift x by +430 roughly, keep C1 on right, C4 on left:
    # C4' = (498, 166) [leftmost, UP carbon!]
    # C3' = (538, 216) [front-left, DOWN carbon] -> v43 = (+40, +50)
    # C2' = (618, 198) [front-right, UP carbon] -> v32 = (+80, -18)
    # C1' = (668, 212) [rightmost, DOWN carbon!] -> v21 = (+50, +14)
    # C6' = C1' - v43 = (628, 162) [back-right, UP carbon]
    # C5' = C6' - v32 = (548, 180) [back-left, DOWN carbon]
    # Check C4' = C5' - v21 = (498, 166) EXACT!
    d1 = (668, 212)
    d2 = (618, 198)
    d3 = (538, 216)
    d4 = (498, 166)
    d5 = (548, 180)
    d6 = (628, 162)

    # Back bonds: d4-d5-d6-d1
    parts.append(f'<polyline points="{d4[0]},{d4[1]} {d5[0]},{d5[1]} {d6[0]},{d6[1]} {d1[0]},{d1[1]}" fill="none" stroke="{SLATE}" stroke-width="2.2" stroke-linejoin="round"/>')
    # Front bonds: d4-d3-d2-d1
    parts.append(f'<polyline points="{d4[0]},{d4[1]} {d3[0]},{d3[1]} {d2[0]},{d2[1]} {d1[0]},{d1[1]}" fill="none" stroke="{INK}" stroke-width="3.0" stroke-linejoin="round"/>')

    # On C1' (DOWN carbon): CH3 is still UP relative to ring, so it is now EQUATORIAL (pointing up-right)!
    parts.append(f'<line x1="{d1[0]}" y1="{d1[1]}" x2="{d1[0]+38}" y2="{d1[1]-20}" stroke="{GREEN}" stroke-width="2.8"/>')
    parts.append(f'<rect x="{d1[0]+22}" y="{d1[1]-44}" width="44" height="22" rx="5" fill="{GREEN}"/>')
    parts.append(f'<text x="{d1[0]+44}" y="{d1[1]-29}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">CH₃</text>')
    # Axial H on C1' now points straight DOWN
    parts.append(f'<line x1="{d1[0]}" y1="{d1[1]}" x2="{d1[0]}" y2="{d1[1]+34}" stroke="{SLATE}" stroke-width="1.8"/>')
    parts.append(f'<text x="{d1[0]}" y="{d1[1]+47}" text-anchor="middle" font-size="11" fill="{SLATE}">H (ax)</text>')

    # Equatorial H's on C3' and C5' (formerly axial UP -> now equatorial UP-ish)
    parts.append(f'<line x1="{d3[0]}" y1="{d3[1]}" x2="{d3[0]-26}" y2="{d3[1]+16}" stroke="{SLATE}" stroke-width="1.6"/>')
    parts.append(f'<text x="{d3[0]-36}" y="{d3[1]+23}" font-size="11" fill="{SLATE}">H</text>')
    parts.append(f'<line x1="{d5[0]}" y1="{d5[1]}" x2="{d5[0]+22}" y2="{d5[1]-20}" stroke="{SLATE}" stroke-width="1.6"/>')
    parts.append(f'<text x="{d5[0]+29}" y="{d5[1]-21}" font-size="11" fill="{SLATE}">H</text>')

    # Carbon number badges on Chair 2
    for idx, (px, py, dx, dy) in enumerate([
        (d1[0], d1[1], 14, 15), (d2[0], d2[1], 0, 17), (d3[0], d3[1], 12, 16),
        (d4[0], d4[1], -14, -4), (d5[0], d5[1], -13, 12), (d6[0], d6[1], 4, -10)
    ], 1):
        parts.append(f'<text x="{px+dx}" y="{py+dy}" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">C{idx}</text>')

    parts.append(f'<text x="593" y="282" text-anchor="middle" font-size="11" font-weight="600" fill="{GREEN}">Lower energy (roomy &amp; favored)</text>')

    write_svg("fig05_chair_flip.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 6: Chirality & CIP (R/S) Mirror-Image Enantiomers of 2-Butanol
# ---------------------------------------------------------------------------
def make_fig06() -> None:
    w, h = 760, 345
    parts = []

    # Mirror plane in center
    mx = 380
    parts.append(f'<line x1="{mx}" y1="22" x2="{mx}" y2="296" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7,5"/>')
    parts.append(f'<rect x="{mx-46}" y="14" width="92" height="22" rx="11" fill="{BLUE_LT}" stroke="{BLUE}" stroke-width="1.2"/>')
    parts.append(f'<text x="{mx}" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">Mirror Plane</text>')

    def draw_enantiomer(cx: float, cy: float, is_R: bool):
        # Chiral center C at (cx, cy)
        # Priority 1: -OH (top)
        # Priority 4: -H (hashed/dashed going away, upper-inner)
        # Priority 2: -CH2CH3 (bold wedge coming out toward viewer, lower-outer)
        # Priority 3: -CH3 (in-plane, lower-inner)
        # Check R/S carefully!
        # Let's place H (4) in back (dashed, upper-left for left molecule, upper-right for right molecule):
        # Wait: make it 100% geometrically unambiguous!
        # Put:
        #   OH (1) straight UP: (0, -68)
        #   H  (4) DASHED (pointing AWAY, back-top-right or back-bottom):
        #   Actually classic tetrahedral view with H pointing BACK-LEFT or BACK-RIGHT:
        #   Left molecule (R):
        #     1: OH straight UP (cx, cy - 68)
        #     2: CH2CH3 bottom-RIGHT (cx + 76, cy + 44)  [wedge or in-plane]
        #     3: CH3 bottom-LEFT (cx - 76, cy + 44)      [in-plane or wedge]
        #     4: H dashed going BACK (cx + 42, cy - 26) or (cx, cy + 10)
        #   Let's check the 3D cross product for exact R/S chirality!
        #   Vector from C to 1 (OH):     (0, +1, 0)   [up]
        #   Vector from C to 2 (Et):     (+0.86, -0.5, +0.35) [bottom-right, slightly forward = WEDGE]
        #   Vector from C to 3 (Me):     (-0.86, -0.5, +0.35) [bottom-left, in-plane/forward]
        #   Vector from C to 4 (H):      (0, -0.1, -1.0)      [pointing AWAY into page = DASHED]
        #   Looking down C->4 (into page):
        #     1 is at 12 o'clock (top)
        #     2 is at 4 o'clock (bottom-right)
        #     3 is at 8 o'clock (bottom-left)
        #   1 -> 2 -> 3 goes 12 -> 4 -> 8 = CLOCKWISE = (R)!
        #   Exact mirror reflection across vertical mirror at x = mx:
        #     1 is at 12 o'clock (top)
        #     2 is at 8 o'clock (bottom-left)
        #     3 is at 4 o'clock (bottom-right)
        #     4 is still pointing AWAY into page (dashed)
        #   1 -> 2 -> 3 goes 12 -> 8 -> 4 = COUNTERCLOCKWISE = (S)!
        #   100% stereochemically exact!

        s = 1 if is_R else -1  # s=+1 -> Et on right (R); s=-1 -> Et on left (S)

        # Panel background card
        card_x = 24 if is_R else 404
        accent = BLUE if is_R else PURPLE
        bg = BLUE_LT if is_R else PURPLE_LT
        title = "(R)-2-Butanol" if is_R else "(S)-2-Butanol"
        sub = "1 → 2 → 3 Clockwise (R)" if is_R else "1 → 2 → 3 Counterclockwise (S)"

        parts.append(f'<rect x="{card_x}" y="48" width="332" height="248" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
        parts.append(f'<text x="{cx}" y="73" text-anchor="middle" font-size="14" font-weight="700" fill="{accent}">{title}</text>')

        # 4. Dashed bond to H (pointing into page, drawn behind)
        hx, hy = cx - s * 46, cy - 30
        for t in (0.28, 0.42, 0.56, 0.70, 0.84):
            px = cx + (hx - cx) * t
            py = cy + (hy - cy) * t
            # perpendicular half-width grows with t
            hw = 2.0 + 5.5 * t
            dx = -(hy - cy) / math.hypot(hx - cx, hy - cy) * hw
            dy = (hx - cx) / math.hypot(hx - cx, hy - cy) * hw
            parts.append(f'<line x1="{px-dx:.1f}" y1="{py-dy:.1f}" x2="{px+dx:.1f}" y2="{py+dy:.1f}" stroke="{SLATE}" stroke-width="2.0"/>')
        parts.append(f'<text x="{hx - s*12}" y="{hy - 2}" text-anchor="middle" font-size="13" font-weight="700" fill="{SLATE}">H</text>')
        # Badge 4
        b4x, b4y = hx - s * 32, hy - 7
        parts.append(f'<circle cx="{b4x}" cy="{b4y}" r="9.5" fill="#e2e8f0" stroke="{SLATE}" stroke-width="1.2"/>')
        parts.append(f'<text x="{b4x}" y="{b4y+3.5}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE}">4</text>')

        # 1. In-plane bond straight UP to OH
        ox, oy = cx, cy - 66
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{ox}" y2="{oy+12}" stroke="{INK}" stroke-width="2.6"/>')
        parts.append(f'<text x="{ox}" y="{oy+4}" text-anchor="middle" font-size="14" font-weight="700" fill="{RED}">OH</text>')
        # Badge 1
        b1x, b1y = ox + s * 28, oy - 2
        parts.append(f'<circle cx="{b1x}" cy="{b1y}" r="9.5" fill="{RED}" />')
        parts.append(f'<text x="{b1x}" y="{b1y+3.5}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">1</text>')

        # 2. Bold WEDGE to CH2CH3 (coming forward, bottom-right for R, bottom-left for S)
        ex, ey = cx + s * 68, cy + 42
        # Wedge polygon
        vx, vy = ex - cx, ey - cy
        L = math.hypot(vx, vy)
        nx, ny = -vy / L * 7.5, vx / L * 7.5
        parts.append(f'<polygon points="{cx},{cy} {ex-nx:.1f},{ey-ny:.1f} {ex+nx:.1f},{ey+ny:.1f}" fill="{INK}"/>')
        parts.append(f'<text x="{ex + s*28}" y="{ey + 12}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">CH₂CH₃</text>')
        # Badge 2
        b2x, b2y = ex + s * 28, ey + 29
        parts.append(f'<circle cx="{b2x}" cy="{b2y}" r="9.5" fill="{BLUE}"/>')
        parts.append(f'<text x="{b2x}" y="{b2y+3.5}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">2</text>')

        # 3. In-plane bond to CH3 (bottom-left for R, bottom-right for S)
        mx3, my3 = cx - s * 68, cy + 42
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{mx3}" y2="{my3}" stroke="{INK}" stroke-width="2.6"/>')
        parts.append(f'<text x="{mx3 - s*20}" y="{my3 + 12}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">CH₃</text>')
        # Badge 3
        b3x, b3y = mx3 - s * 20, my3 + 29
        parts.append(f'<circle cx="{b3x}" cy="{b3y}" r="9.5" fill="{AMBER}"/>')
        parts.append(f'<text x="{b3x}" y="{b3y+3.5}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">3</text>')

        # Chiral center dot
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#ffffff" stroke="{accent}" stroke-width="2"/>')
        parts.append(f'<text x="{cx}" y="{cy+4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="{accent}">C*</text>')

        # Circular priority arrow around C* (clockwise for R, counterclockwise for S)
        # Arc from near top-outer (1) around bottom to lower-inner (3)
        if is_R:
            parts.append(f'<path d="M {cx+24} {cy-30} A 40 40 0 1 1 {cx-34} {cy+20}" fill="none" stroke="{accent}" stroke-width="2.2" marker-end="url(#arr-blue)"/>')
        else:
            parts.append(f'<path d="M {cx-24} {cy-30} A 40 40 0 1 0 {cx+34} {cy+20}" fill="none" stroke="{accent}" stroke-width="2.2" marker-end="url(#arr-purple)"/>')

        # Bottom summary badge
        parts.append(f'<rect x="{cx-108}" y="264" width="216" height="22" rx="6" fill="{bg}"/>')
        parts.append(f'<text x="{cx}" y="279" text-anchor="middle" font-size="11" font-weight="700" fill="{accent}">{sub}</text>')

    draw_enantiomer(190, 178, True)
    draw_enantiomer(570, 178, False)

    # Bottom footer legend
    parts.append(f'<text x="380" y="324" text-anchor="middle" font-size="11.5" fill="{SLATE}"><tspan font-weight="700" fill="{INK}">CIP Priorities:</tspan>  ① –OH (O = 8)  &gt;  ② –CH₂CH₃ (C bonded to C,H,H)  &gt;  ③ –CH₃ (C bonded to H,H,H)  &gt;  ④ –H (H = 1, in back)</text>')

    write_svg("fig06_chirality_rs.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 7: SN2 vs. SN1 Energy Coordinate & Stereochemistry Comparison
# ---------------------------------------------------------------------------
def make_fig07() -> None:
    w, h = 780, 405
    parts = []

    # Left panel: SN2
    parts.append(f'<rect x="14" y="14" width="368" height="378" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<rect x="14" y="14" width="368" height="36" rx="10" fill="{BLUE}"/>')
    parts.append(f'<rect x="14" y="36" width="368" height="14" fill="{BLUE}"/>')
    parts.append(f'<text x="198" y="37" text-anchor="middle" font-size="13.5" font-weight="700" fill="#ffffff">Sₙ2: Concerted One-Step Backside Attack</text>')

    # Energy plot left
    ax0, ax1, ay_top, ay_bot = 56, 356, 74, 218
    parts.append(f'<line x1="{ax0}" y1="{ay_top}" x2="{ax0}" y2="{ay_bot}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<line x1="{ax0}" y1="{ay_bot}" x2="{ax1}" y2="{ay_bot}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="36" y="148" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE}" transform="rotate(-90 36 148)">Free Energy (G)</text>')
    parts.append(f'<text x="206" y="234" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE}">Reaction Coordinate</text>')

    # Smooth 1-hump curve
    pts_sn2 = []
    for i in range(101):
        t = i / 100.0
        # baseline drops from 158 to 192 + single Gaussian hump at 0.5
        base = 164 + 28 * (1 / (1 + math.exp(-10 * (t - 0.5))))
        hump = -64 * math.exp(-((t - 0.48) / 0.17) ** 2)
        px = ax0 + 12 + t * (ax1 - ax0 - 24)
        py = base + hump
        pts_sn2.append(f"{px:.1f},{py:.1f}")
    parts.append(f'<polyline points="{" ".join(pts_sn2)}" fill="none" stroke="{BLUE}" stroke-width="3.0"/>')
    parts.append(f'<text x="92" y="152" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">R–LG + Nu⁻</text>')
    parts.append(f'<text x="200" y="79" text-anchor="middle" font-size="10.5" font-weight="700" fill="{RED}">‡ Transition State</text>')
    parts.append(f'<text x="200" y="93" text-anchor="middle" font-size="9.5" fill="{RED}">[Nu ··· C ··· LG]‡ (no intermediate)</text>')
    parts.append(f'<text x="320" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="{GREEN}">Nu–R + LG⁻</text>')

    # Stereochemistry cartoon for SN2
    parts.append(f'<rect x="28" y="248" width="340" height="130" rx="8" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    parts.append(f'<text x="198" y="266" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">100% Walden Inversion (Umbrella Flip)</text>')
    # Left reactant: Nu attacking from left -> C -> LG on right
    parts.append(f'<text x="58" y="315" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">Nu⁻</text>')
    parts.append(f'<path d="M 74 311 L 106 311" stroke="{BLUE}" stroke-width="2" stroke-dasharray="3,2" marker-end="url(#arr-blue)"/>')
    # Reactant carbon with 3 bonds angled slightly right (umbrella pointing right)
    parts.append(f'<text x="122" y="315" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<line x1="126" y1="304" x2="138" y2="286" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<line x1="126" y1="319" x2="138" y2="336" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<line x1="131" y1="311" x2="160" y2="311" stroke="{RED}" stroke-width="2.2"/>')
    parts.append(f'<text x="172" y="315" text-anchor="middle" font-size="12" font-weight="700" fill="{RED}">LG</text>')
    # Reaction arrow
    parts.append(f'<line x1="194" y1="311" x2="230" y2="311" stroke="{INK}" stroke-width="2" marker-end="url(#arr-ink)"/>')
    # Inverted product: Nu on left, umbrella flipped left!
    parts.append(f'<text x="252" y="315" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">Nu</text>')
    parts.append(f'<line x1="264" y1="311" x2="290" y2="311" stroke="{BLUE}" stroke-width="2.2"/>')
    parts.append(f'<text x="300" y="315" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<line x1="296" y1="304" x2="284" y2="286" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<line x1="296" y1="319" x2="284" y2="336" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<text x="336" y="315" text-anchor="middle" font-size="11.5" font-weight="600" fill="{MUTED}">+ LG⁻</text>')
    parts.append(f'<text x="198" y="366" text-anchor="middle" font-size="10.5" fill="{SLATE}">Rate = k[R–LG][Nu⁻] · Best for CH₃, 1° (and 2°)</text>')

    # Right panel: SN1
    parts.append(f'<rect x="398" y="14" width="368" height="378" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<rect x="398" y="14" width="368" height="36" rx="10" fill="{PURPLE}"/>')
    parts.append(f'<rect x="398" y="36" width="368" height="14" fill="{PURPLE}"/>')
    parts.append(f'<text x="582" y="37" text-anchor="middle" font-size="13.5" font-weight="700" fill="#ffffff">Sₙ1: Two-Step Planar Carbocation Pathway</text>')

    bx0, bx1 = 440, 740
    parts.append(f'<line x1="{bx0}" y1="{ay_top}" x2="{bx0}" y2="{ay_bot}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<line x1="{bx0}" y1="{ay_bot}" x2="{bx1}" y2="{ay_bot}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="420" y="148" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE}" transform="rotate(-90 420 148)">Free Energy (G)</text>')
    parts.append(f'<text x="590" y="234" text-anchor="middle" font-size="10.5" font-weight="600" fill="{SLATE}">Reaction Coordinate</text>')

    # Smooth 2-hump curve with valley
    pts_sn1 = []
    for i in range(101):
        t = i / 100.0
        base = 164 + 28 * (1 / (1 + math.exp(-10 * (t - 0.5))))
        hump1 = -68 * math.exp(-((t - 0.34) / 0.13) ** 2)
        hump2 = -46 * math.exp(-((t - 0.72) / 0.11) ** 2)
        valley = -30 * math.exp(-((t - 0.54) / 0.10) ** 2)
        px = bx0 + 12 + t * (bx1 - bx0 - 24)
        py = base + hump1 + hump2 + valley
        pts_sn1.append(f"{px:.1f},{py:.1f}")
    parts.append(f'<polyline points="{" ".join(pts_sn1)}" fill="none" stroke="{PURPLE}" stroke-width="3.0"/>')
    parts.append(f'<text x="472" y="152" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">R–LG</text>')
    parts.append(f'<text x="540" y="82" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">TS1 (slow RDS)</text>')
    parts.append(f'<text x="598" y="164" text-anchor="middle" font-size="10.5" font-weight="700" fill="{AMBER}">R⁺ (planar)</text>')
    parts.append(f'<text x="652" y="126" text-anchor="middle" font-size="10" font-weight="700" fill="{PURPLE}">TS2 (fast)</text>')
    parts.append(f'<text x="708" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="{GREEN}">Nu–R</text>')

    # Stereochemistry cartoon for SN1
    parts.append(f'<rect x="412" y="248" width="340" height="130" rx="8" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
    parts.append(f'<text x="582" y="266" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PURPLE}">Flat Carbocation → ~50:50 Racemic Mixture</text>')
    # Planar carbocation with vertical empty p-orbital lobes
    cx_p, cy_p = 532, 314
    parts.append(f'<ellipse cx="{cx_p}" cy="{cy_p-20}" rx="9" ry="16" fill="{AMBER_LT}" stroke="{AMBER}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{cx_p}" cy="{cy_p+20}" rx="9" ry="16" fill="{AMBER_LT}" stroke="{AMBER}" stroke-width="1.6"/>')
    parts.append(f'<circle cx="{cx_p}" cy="{cy_p}" r="10" fill="#ffffff" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(f'<text x="{cx_p}" y="{cy_p+4}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{AMBER}">C⁺</text>')
    # Attack arrows from BOTH left and right faces
    parts.append(f'<text x="454" y="302" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">Nu (50%)</text>')
    parts.append(f'<line x1="484" y1="300" x2="516" y2="306" stroke="{BLUE}" stroke-width="2" marker-end="url(#arr-blue)"/>')
    parts.append(f'<text x="454" y="334" text-anchor="middle" font-size="11" font-weight="700" fill="{GREEN}">Nu (50%)</text>')
    parts.append(f'<line x1="484" y1="330" x2="516" y2="322" stroke="{GREEN}" stroke-width="2" marker-end="url(#arr-green)"/>')
    # Outcome box
    parts.append(f'<line x1="556" y1="314" x2="592" y2="314" stroke="{INK}" stroke-width="2" marker-end="url(#arr-ink)"/>')
    parts.append(f'<rect x="602" y="286" width="136" height="54" rx="7" fill="{PURPLE_LT}" stroke="{PURPLE}" stroke-width="1.2"/>')
    parts.append(f'<text x="670" y="306" text-anchor="middle" font-size="11" font-weight="700" fill="{PURPLE}">Retention + Inversion</text>')
    parts.append(f'<text x="670" y="324" text-anchor="middle" font-size="10.5" fill="{SLATE}">(R) &amp; (S) enantiomers</text>')
    parts.append(f'<text x="582" y="366" text-anchor="middle" font-size="10.5" fill="{SLATE}">Rate = k[R–LG] · Best for 3°, allylic, benzylic</text>')

    write_svg("fig07_sn2_vs_sn1.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 8: Carbonyl Reactivity Ladder & Nucleophilic Acyl Substitution
# ---------------------------------------------------------------------------
def make_fig08() -> None:
    w, h = 760, 385
    parts = []

    # Left half: Stepped Reactivity Ladder
    parts.append(f'<rect x="14" y="14" width="446" height="358" rx="10" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="237" y="38" text-anchor="middle" font-size="13.5" font-weight="700" fill="{INK}">Carbonyl Derivative Reactivity Ladder</text>')
    parts.append(f'<text x="237" y="54" text-anchor="middle" font-size="10.5" fill="{MUTED}">Better leaving group (lower conjugate-acid pKₐ) = More reactive</text>')

    rungs = [
        ("1. Acyl Chloride", "R–COCl", "LG: Cl⁻  (pKₐ HCl = −7)", RED, RED_LT, 72),
        ("2. Acid Anhydride", "R–CO–O–COR", "LG: RCOO⁻  (pKₐ ≈ 4.8)", AMBER, AMBER_LT, 144),
        ("3. Ester / Carboxylic Acid", "R–COOR' / R–COOH", "LG: RO⁻ / HO⁻  (pKₐ ≈ 16)", BLUE, BLUE_LT, 216),
        ("4. Amide (most stable)", "R–CONH₂", "LG: NH₂⁻  (pKₐ ≈ 38)", GREEN, GREEN_LT, 288),
    ]
    for title, form, lg, col, bg, ry in rungs:
        parts.append(f'<rect x="30" y="{ry}" width="318" height="58" rx="8" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="44" y="{ry+22}" font-size="12.5" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="336" y="{ry+22}" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{INK}">{form}</text>')
        parts.append(f'<text x="44" y="{ry+43}" font-size="11" fill="{SLATE}">{lg}</text>')

    # Downhill easy arrow on right side of ladder
    parts.append(f'<line x1="378" y1="86" x2="378" y2="334" stroke="{GREEN}" stroke-width="3.2" marker-end="url(#arr-green)"/>')
    parts.append(f'<text x="394" y="210" text-anchor="middle" font-size="11.5" font-weight="700" fill="{GREEN}" transform="rotate(90 394 210)">DOWNHILL = EASY (Direct reaction)</text>')

    # Uphill arrow
    parts.append(f'<line x1="432" y1="334" x2="432" y2="86" stroke="{RED}" stroke-width="2.2" stroke-dasharray="5,4" marker-end="url(#arr-red)"/>')
    parts.append(f'<text x="445" y="210" text-anchor="middle" font-size="10.5" font-weight="700" fill="{RED}" transform="rotate(-90 445 210)">UPHILL = Needs activation (e.g., SOCl₂)</text>')

    # Right half: Two-Step Nucleophilic Acyl Substitution Mechanism
    parts.append(f'<rect x="476" y="14" width="270" height="358" rx="10" fill="#ffffff" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<rect x="476" y="14" width="270" height="36" rx="10" fill="{INK}"/>')
    parts.append(f'<rect x="476" y="36" width="270" height="14" fill="{INK}"/>')
    parts.append(f'<text x="611" y="37" text-anchor="middle" font-size="12.5" font-weight="700" fill="#ffffff">Two-Step Acyl Substitution</text>')

    # Step 1: Starting carbonyl + Nu
    parts.append(f'<rect x="492" y="60" width="238" height="84" rx="8" fill="{BLUE_LT}" stroke="#bfdbfe" stroke-width="1.1"/>')
    parts.append(f'<text x="504" y="76" font-size="10.5" font-weight="700" fill="{BLUE}">Step 1: Nucleophilic Addition</text>')
    # C=O drawing
    cx, cy = 588, 127
    parts.append(f'<text x="{cx-44}" y="{cy+4}" font-size="13" font-weight="700" fill="{INK}">R</text>')
    parts.append(f'<line x1="{cx-30}" y1="{cy}" x2="{cx-10}" y2="{cy}" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<line x1="{cx-3}" y1="{cy-9}" x2="{cx-3}" y2="{cy-24}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<line x1="{cx+3}" y1="{cy-9}" x2="{cx+3}" y2="{cy-24}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy-28}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<line x1="{cx+10}" y1="{cy}" x2="{cx+32}" y2="{cy}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<text x="{cx+44}" y="{cy+4}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{RED}">LG</text>')
    parts.append(f'<text x="{cx+88}" y="{cy+4}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">+ Nu⁻</text>')
    # Arrow down
    parts.append(f'<line x1="611" y1="147" x2="611" y2="167" stroke="{INK}" stroke-width="2" marker-end="url(#arr-ink)"/>')

    # Step 2: Tetrahedral Intermediate
    parts.append(f'<rect x="492" y="170" width="238" height="90" rx="8" fill="{AMBER_LT}" stroke="#fde68a" stroke-width="1.2"/>')
    parts.append(f'<text x="504" y="186" font-size="10.5" font-weight="700" fill="{AMBER}">Tetrahedral Intermediate (sp³)</text>')
    cy2 = 236
    parts.append(f'<text x="{cx-44}" y="{cy2+4}" font-size="13" font-weight="700" fill="{INK}">R</text>')
    parts.append(f'<line x1="{cx-30}" y1="{cy2}" x2="{cx-10}" y2="{cy2}" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy2+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<line x1="{cx}" y1="{cy2-9}" x2="{cx}" y2="{cy2-23}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy2-27}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">O⁻</text>')
    parts.append(f'<line x1="{cx+10}" y1="{cy2-3}" x2="{cx+34}" y2="{cy2-13}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<text x="{cx+46}" y="{cy2-10}" text-anchor="middle" font-size="12" font-weight="700" fill="{RED}">LG</text>')
    parts.append(f'<line x1="{cx+10}" y1="{cy2+4}" x2="{cx+34}" y2="{cy2+14}" stroke="{BLUE}" stroke-width="2"/>')
    parts.append(f'<text x="{cx+46}" y="{cy2+18}" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">Nu</text>')
    parts.append(f'<text x="{cx+95}" y="{cy2-1}" text-anchor="middle" font-size="10" fill="{SLATE}">O⁻ collapses,</text>')
    parts.append(f'<text x="{cx+95}" y="{cy2+12}" text-anchor="middle" font-size="10" fill="{SLATE}">kicks out LG⁻</text>')
    # Arrow down
    parts.append(f'<line x1="611" y1="263" x2="611" y2="283" stroke="{INK}" stroke-width="2" marker-end="url(#arr-ink)"/>')

    # Step 3: Product
    parts.append(f'<rect x="492" y="286" width="238" height="78" rx="8" fill="{GREEN_LT}" stroke="#bbf7d0" stroke-width="1.2"/>')
    parts.append(f'<text x="504" y="302" font-size="10.5" font-weight="700" fill="{GREEN}">Step 2: Elimination → New Carbonyl</text>')
    cy3 = 348
    parts.append(f'<text x="{cx-44}" y="{cy3+4}" font-size="13" font-weight="700" fill="{INK}">R</text>')
    parts.append(f'<line x1="{cx-30}" y1="{cy3}" x2="{cx-10}" y2="{cy3}" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy3+4}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">C</text>')
    parts.append(f'<line x1="{cx-3}" y1="{cy3-9}" x2="{cx-3}" y2="{cy3-23}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<line x1="{cx+3}" y1="{cy3-9}" x2="{cx+3}" y2="{cy3-23}" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy3-27}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">O</text>')
    parts.append(f'<line x1="{cx+10}" y1="{cy3}" x2="{cx+32}" y2="{cy3}" stroke="{BLUE}" stroke-width="2"/>')
    parts.append(f'<text x="{cx+44}" y="{cy3+4}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{BLUE}">Nu</text>')
    parts.append(f'<text x="{cx+88}" y="{cy3+4}" text-anchor="middle" font-size="12" font-weight="600" fill="{MUTED}">+ LG⁻</text>')

    write_svg("fig08_carbonyl_ladder.svg", svg_wrap(w, h, "\n".join(parts), arrow_defs()))


# ---------------------------------------------------------------------------
# Figure 9: Simulated Clean IR Spectra (Alcohol vs. Ketone vs. Alkane)
# ---------------------------------------------------------------------------
def make_fig09() -> None:
    plt.rcParams.update({
        "svg.fonttype": "none",
        "font.family": "sans-serif",
        "font.size": 9.5,
        "axes.edgecolor": "#94a3b8",
        "axes.linewidth": 0.9,
    })

    wn = np.linspace(4000, 500, 2000)

    def lorentz(x, x0, width, depth):
        return depth / (1.0 + ((x - x0) / width) ** 2)

    def gauss(x, x0, sigma, depth):
        return depth * np.exp(-0.5 * ((x - x0) / sigma) ** 2)

    # 1. 1-Butanol (Alcohol): broad O-H ~3340, sp3 C-H ~2950/2870, C-H bend ~1465/1380, C-O ~1070
    t_alc = (
        97.0
        - gauss(wn, 3340, 125, 62)
        - lorentz(wn, 2960, 28, 48)
        - lorentz(wn, 2875, 25, 34)
        - lorentz(wn, 1465, 22, 22)
        - lorentz(wn, 1380, 18, 16)
        - lorentz(wn, 1072, 32, 56)
        - lorentz(wn, 990, 25, 22)
    )

    # 2. 2-Butanone (Ketone): NO O-H, sp3 C-H ~2975/2910, sharp C=O ~1715, alpha-CH bend ~1365/1170
    t_ket = (
        97.0
        - lorentz(wn, 2975, 24, 34)
        - lorentz(wn, 2915, 22, 22)
        - lorentz(wn, 1715, 16, 78)
        - lorentz(wn, 1458, 18, 22)
        - lorentz(wn, 1365, 16, 36)
        - lorentz(wn, 1170, 20, 32)
        - lorentz(wn, 945, 18, 15)
    )

    # 3. Hexane (Alkane): ONLY sp3 C-H ~2930/2860, CH2/CH3 bends ~1465/1378, rock ~725
    t_alk = (
        97.0
        - lorentz(wn, 2955, 22, 56)
        - lorentz(wn, 2925, 22, 64)
        - lorentz(wn, 2860, 20, 44)
        - lorentz(wn, 1465, 18, 34)
        - lorentz(wn, 1378, 14, 22)
        - lorentz(wn, 725, 15, 18)
    )

    fig, axes = plt.subplots(3, 1, figsize=(7.4, 5.1), sharex=True, dpi=150)
    fig.patch.set_facecolor("white")

    specs = [
        (axes[0], t_alc, "1-Butanol (Alcohol)", BLUE),
        (axes[1], t_ket, "2-Butanone (Ketone)", RED),
        (axes[2], t_alk, "Hexane (Alkane)", SLATE),
    ]

    for ax, y, title, col in specs:
        ax.set_facecolor("white")
        ax.axvspan(1500, 500, color="#f1f5f9", alpha=0.85, zorder=0)
        ax.plot(wn, np.clip(y, 5, 100), color=col, linewidth=1.6, zorder=3)
        ax.set_ylim(0, 108)
        ax.set_xlim(4000, 500)
        ax.set_yticks([20, 60, 100])
        ax.set_ylabel("% T", fontsize=9, color=SLATE)
        ax.text(3940, 14, title, fontsize=10, fontweight="bold", color=col,
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#e2e8f0", alpha=0.95))
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="x", linestyle=":", alpha=0.35, color="#94a3b8")

    # Targeted, non-overlapping annotations
    axes[0].annotate(
        "Broad O–H stretch\n(~3340 cm⁻¹)",
        xy=(3340, 36), xytext=(3660, 58),
        fontsize=8.8, fontweight="bold", color=BLUE, ha="center",
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
    )
    axes[0].annotate(
        "C–O stretch (~1070)",
        xy=(1072, 40), xytext=(1260, 16),
        fontsize=8.3, color=SLATE, ha="right",
        arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.0),
    )

    axes[1].annotate(
        "Sharp, strong C=O\n(~1715 cm⁻¹)",
        xy=(1715, 19), xytext=(2280, 34),
        fontsize=8.8, fontweight="bold", color=RED, ha="center",
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
    )
    axes[1].text(3350, 66, "No broad O–H band!", fontsize=8.5, style="italic", color=MUTED, ha="center")

    axes[2].annotate(
        "sp³ C–H stretch\n(2850–2980 cm⁻¹)",
        xy=(2925, 32), xytext=(2380, 44),
        fontsize=8.8, fontweight="bold", color=INK, ha="center",
        arrowprops=dict(arrowstyle="->", color=INK, lw=1.1),
    )
    axes[2].text(1000, 16, "Fingerprint Region\n(< 1500 cm⁻¹)", fontsize=8.5, color=MUTED, ha="center", style="italic")
    axes[2].set_xlabel("Wavenumber (cm⁻¹)", fontsize=10, fontweight="bold", color=INK)

    fig.tight_layout(h_pad=0.55)
    out_path = OUT / "fig09_ir_spectra.svg"
    fig.savefig(out_path, format="svg", bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out_path.name} ({out_path.stat().st_size:,} bytes)")


# ---------------------------------------------------------------------------
# Figure 10: Simulated 1H NMR Spectrum of Ethyl Acetate (400 MHz)
# ---------------------------------------------------------------------------
def make_fig10() -> None:
    plt.rcParams.update({
        "svg.fonttype": "none",
        "font.family": "sans-serif",
        "font.size": 9.5,
        "axes.edgecolor": "#94a3b8",
        "axes.linewidth": 0.9,
    })

    ppm = np.linspace(5.2, -0.3, 4500)
    J_ppm = 7.1 / 400.0  # 7.1 Hz at 400 MHz = 0.01775 ppm
    lw = 0.0055

    def lorentz(x, x0, amp):
        return amp * (lw ** 2) / ((x - x0) ** 2 + lw ** 2)

    spec = np.zeros_like(ppm)

    # Quartet at 4.12 ppm (2H, O-CH2-CH3): 1:3:3:1
    for offset, wgt in [(-1.5, 1), (-0.5, 3), (0.5, 3), (1.5, 1)]:
        spec += lorentz(ppm, 4.12 + offset * J_ppm, wgt * 0.25)

    # Singlet at 2.05 ppm (3H, CH3-C=O): 1 tall peak
    spec += lorentz(ppm, 2.05, 1.35)

    # Triplet at 1.26 ppm (3H, -CH2-CH3): 1:2:1
    for offset, wgt in [(-1.0, 1), (0.0, 2), (1.0, 1)]:
        spec += lorentz(ppm, 1.26 + offset * J_ppm, wgt * 0.44)

    # TMS reference at 0.00 ppm
    spec += lorentz(ppm, 0.00, 0.22)

    fig, ax = plt.subplots(figsize=(7.4, 3.85), dpi=150)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Plot baseline + color-coded regions
    ax.plot(ppm, spec, color=INK, linewidth=1.25, zorder=2)
    mask_q = (ppm > 3.95) & (ppm < 4.29)
    mask_s = (ppm > 1.92) & (ppm < 2.18)
    mask_t = (ppm > 1.08) & (ppm < 1.44)
    ax.plot(ppm[mask_q], spec[mask_q], color=BLUE, linewidth=1.6, zorder=3)
    ax.plot(ppm[mask_s], spec[mask_s], color=RED, linewidth=1.6, zorder=3)
    ax.plot(ppm[mask_t], spec[mask_t], color=GREEN, linewidth=1.6, zorder=3)

    ax.set_xlim(5.1, -0.3)
    ax.set_ylim(-0.08, 1.78)
    ax.set_yticks([])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Chemical Shift, δ (ppm)   ←  Downfield (Deshielded)  |  Upfield (Shielded)  →",
                  fontsize=9.5, fontweight="bold", color=INK)
    ax.grid(axis="x", linestyle=":", alpha=0.35, color="#94a3b8")

    # Header molecular map inside plot top
    ax.text(2.45, 1.66, "Ethyl Acetate:   CH₃(a) — C(=O) — O — CH₂(b) — CH₃(c)",
            ha="center", va="center", fontsize=10.5, fontweight="bold", color=INK,
            bbox=dict(boxstyle="round,pad=0.38", facecolor=CARD, edgecolor=BORDER))

    # Callout boxes
    ax.annotate(
        "b: –O–CH₂–  (2H)\nδ 4.12 · Quartet (1:3:3:1)\n3 neighbors → 3 + 1 = 4",
        xy=(4.12, 0.78), xytext=(4.12, 1.24),
        ha="center", fontsize=8.5, fontweight="bold", color=BLUE,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=BLUE_LT, edgecolor=BLUE, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
    )

    ax.annotate(
        "a: CH₃–C=O  (3H)\nδ 2.05 · Singlet\n0 neighbors → 0 + 1 = 1",
        xy=(2.05, 1.36), xytext=(2.82, 1.05),
        ha="center", fontsize=8.5, fontweight="bold", color=RED,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=RED_LT, edgecolor=RED, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
    )

    ax.annotate(
        "c: –CH₂–CH₃  (3H)\nδ 1.26 · Triplet (1:2:1)\n2 neighbors → 2 + 1 = 3",
        xy=(1.26, 0.90), xytext=(0.62, 1.24),
        ha="center", fontsize=8.5, fontweight="bold", color=GREEN,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=GREEN_LT, edgecolor=GREEN, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.2),
    )

    ax.annotate(
        "TMS\n(0.00)",
        xy=(0.00, 0.23), xytext=(-0.02, 0.56),
        ha="center", fontsize=8.0, color=MUTED,
        arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.9),
    )

    fig.tight_layout()
    out_path = OUT / "fig10_nmr_ethyl_acetate.svg"
    fig.savefig(out_path, format="svg", bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out_path.name} ({out_path.stat().st_size:,} bytes)")


def main() -> None:
    make_fig01()
    make_fig02()
    make_fig03()
    make_fig04()
    make_fig05()
    make_fig06()
    make_fig07()
    make_fig08()
    make_fig09()
    make_fig10()
    print("All 10 figures generated successfully!")


if __name__ == "__main__":
    main()
