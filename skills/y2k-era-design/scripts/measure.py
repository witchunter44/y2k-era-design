#!/usr/bin/env python3
"""Measures a reference: gradient stops, a cut through an edge, the palette.

  python measure.py picture.png --column 500 672 698     # colours downwards, x=500, y from 672 to 698
  python measure.py picture.png --row 400 228 372        # colours across, y=400, x from 228 to 372
  python measure.py picture.png --palette 14             # main colours with their share and the nearest web-safe one
  python measure.py picture.png --column 500 672 698 --css   # a ready linear-gradient
"""
import argparse
from PIL import Image
hx = lambda c: '#%02x%02x%02x' % tuple(c[:3])
def simplify(k, threshold):
    """Keeps only the points that a straight line between neighbours cannot reproduce (Ramer-Douglas-Peucker)."""
    if len(k) < 3: return list(range(len(k)))
    def rdp(a, b):
        best, idx = 0, None
        for i in range(a + 1, b):
            t = (i - a) / (b - a); d = max(abs(k[i][c] - (k[a][c] + (k[b][c] - k[a][c]) * t)) for c in range(3))
            if d > best: best, idx = d, i
        return rdp(a, idx)[:-1] + rdp(idx, b) if best > threshold else [a, b]
    return rdp(0, len(k) - 1)
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file'); p.add_argument('--column', nargs=3, type=int); p.add_argument('--row', nargs=3, type=int)
p.add_argument('--palette', type=int); p.add_argument('--css', action='store_true'); p.add_argument('--threshold', type=int, default=9, help='tolerancja przy upraszczaniu gradientu'); a = p.parse_args()
im = Image.open(a.file).convert('RGB'); print('size', im.size)
for name, os_, direction in (('column', a.column, 'to bottom'), ('row', a.row, 'to right')):
    if not os_: continue
    s, since, do = os_; k = [im.getpixel((s, i) if name == 'column' else (i, s)) for i in range(since, do)]
    if a.css: n = len(k) - 1; print(f'linear-gradient({direction},' + ','.join(f'{hx(k[i])} {100 * i / n:.0f}%' for i in simplify(k, a.threshold)) + ')')
    else:
        last = None
        for i, c in enumerate(k):
            if c != last: print(since + i, hx(c)); last = c
if a.palette:
    q = im.quantize(a.palette).convert('RGB'); n = im.size[0] * im.size[1]
    for count, c in sorted(q.getcolors(1 << 20), reverse=True): print(f'{100 * count / n:5.1f}%  {hx(c)}  web-safe {hx([round(v / 51) * 51 for v in c])}')
