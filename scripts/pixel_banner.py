"""Draws assets/pixel-banner.svg: 'UTKARSH PAL' in a 5x7 pixel font."""
from pathlib import Path

FONT = {
    "U": ["10001","10001","10001","10001","10001","10001","01110"],
    "T": ["11111","00100","00100","00100","00100","00100","00100"],
    "K": ["10001","10010","10100","11000","10100","10010","10001"],
    "A": ["01110","10001","10001","11111","10001","10001","10001"],
    "R": ["11110","10001","10001","11110","10100","10010","10001"],
    "S": ["01111","10000","10000","01110","00001","00001","11110"],
    "H": ["10001","10001","10001","11111","10001","10001","10001"],
    "P": ["11110","10001","10001","11110","10000","10000","10000"],
    "L": ["10000","10000","10000","10000","10000","10000","11111"],
    " ": ["000","000","000","000","000","000","000"],
}

TEXT = "UTKARSH PAL"
CELL, GAP = 14, 2          # pixel size and spacing
BG, FG, SHADOW, DIM = "#0d1117", "#a371f7", "#3b2a5c", "#161b22"
W, H = 1200, 260

cols = sum(len(FONT[c][0]) + 1 for c in TEXT) - 1
x0 = (W - cols * CELL) // 2
y0 = (H - 7 * CELL) // 2 - 10

rects = []
# faint background grid, like a contribution graph
for gy in range(0, H, CELL * 2):
    for gx in range(0, W, CELL * 2):
        rects.append(f'<rect x="{gx+GAP}" y="{gy+GAP}" width="{CELL*2-GAP*2}" height="{CELL*2-GAP*2}" rx="3" fill="{DIM}"/>')

x = x0
for i, ch in enumerate(TEXT):
    glyph = FONT[ch]
    for r, row in enumerate(glyph):
        for c, bit in enumerate(row):
            if bit == "1":
                px, py = x + c * CELL, y0 + r * CELL
                delay = round((i * 0.08) + (r * 0.02), 2)
                rects.append(f'<rect x="{px+4}" y="{py+4}" width="{CELL-GAP}" height="{CELL-GAP}" fill="{SHADOW}"/>')
                rects.append(f'<rect x="{px}" y="{py}" width="{CELL-GAP}" height="{CELL-GAP}" fill="{FG}">'
                             f'<animate attributeName="opacity" values="0;1" dur="0.4s" begin="{delay}s" fill="freeze"/></rect>')
    x += (len(glyph[0]) + 1) * CELL

sub = "SOFTWARE ENGINEER  ·  AI/ML  ·  FULL-STACK"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="UTKARSH PAL">
<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>
{chr(10).join(rects)}
<text x="{W//2}" y="{H-34}" text-anchor="middle" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="20" letter-spacing="4" fill="#c9d1d9">{sub}</text>
</svg>
'''
out = Path(__file__).resolve().parent.parent / "assets" / "pixel-banner.svg"
out.write_text(svg, encoding="utf-8")
print("wrote", out)
