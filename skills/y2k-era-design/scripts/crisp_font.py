#!/usr/bin/env python3
"""Turns any TTF into a bitmap font for ONE size: letters built from whole pixels, no smoothing at all.

  python crisp_font.py DejaVuSans.ttf 11 -o crisp-sans-11.woff2 --name "Crisp Sans 11"
  python crisp_font.py --all-fonts ../assets/fonts        # the set bundled with the skill (free typefaces, Central European letters)

FreeType rasterises the letters in 1-bit mode with the old hinting interpreter (v35), the way Windows drew them before ClearType.
Every pixel becomes a square in the outline, so in CSS use the font ONLY at its own size (or x2, x3) and on whole pixels;
assets/js/crisp.js takes care of that.
Keep a font made from a commercial typeface (Verdana, Tahoma) on your own computer: its licence usually forbids sharing it.
"""
import os
os.environ.setdefault('FREETYPE_PROPERTIES', 'truetype:interpreter-version=35')
import argparse, glob, subprocess
import freetype as ft
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
CHARS = [chr(c) for c in list(range(32, 127)) + list(range(0xA0, 0x100))] + list('ąćęłńóśźżĄĆĘŁŃÓŚŹŻěščřžďťňůĚŠČŘŽŐőŰű–—‘’‚“”„•…‹›€™←↑→↓▲▼◄►■□●○')
U = 100   # units per pixel

def outline_path(px):
    """Set of pixels (x, y from the bottom) -> closed contours along the grid lines, filled on the right-hand side."""
    E = {}
    def kr(a, b): E.setdefault(a, []).append(b)
    for x, y in px:
        if (x, y + 1) not in px: kr((x, y + 1), (x + 1, y + 1))
        if (x + 1, y) not in px: kr((x + 1, y + 1), (x + 1, y))
        if (x, y - 1) not in px: kr((x + 1, y), (x, y))
        if (x - 1, y) not in px: kr((x, y), (x, y + 1))
    P = []
    while E:
        s = next(iter(E)); p = [s]; c = E[s].pop(); E[s] or E.pop(s); d = (c[0] - s[0], c[1] - s[1])
        while c != s:
            p.append(c); o = E[c]; praw = (c[0] + d[1], c[1] - d[0]); n = praw if praw in o else o[0]   # where corners touch, turn right so that contours never cross
            o.remove(n); o or E.pop(c); d = (n[0] - c[0], n[1] - c[1]); c = n
        P.append([q for i, q in enumerate(p) if not ((p[i - 1][0] == q[0] == p[(i + 1) % len(p)][0]) or (p[i - 1][1] == q[1] == p[(i + 1) % len(p)][1]))])
    return P

def make(ttf, size, out, name, bold=False, italic=False):
    f = ft.Face(ttf); f.set_pixel_sizes(0, size); G, M, C, order = {'.notdef': TTGlyphPen(None).glyph()}, {'.notdef': (size * U // 2, 0)}, {}, ['.notdef']
    for z in dict.fromkeys(CHARS):
        if not f.get_char_index(z): continue
        f.load_char(z, ft.FT_LOAD_RENDER | ft.FT_LOAD_TARGET_MONO | ft.FT_LOAD_MONOCHROME); g = f.glyph; b = g.bitmap; px = set()
        for r in range(b.rows):
            for c in range(b.width):
                if b.buffer[r * b.pitch + c // 8] >> (7 - c % 8) & 1: px.add((g.bitmap_left + c, g.bitmap_top - 1 - r))
        p = TTGlyphPen(None)
        for k in outline_path(px):
            p.moveTo((k[0][0] * U, k[0][1] * U)); [p.lineTo((x * U, y * U)) for x, y in k[1:]]; p.closePath()
        n = 'u%04X' % ord(z); order.append(n); C[ord(z)] = n; G[n] = p.glyph(); M[n] = (round(g.advance.x / 64) * U, min([x for x, _ in px], default=0) * U)
    m = f.size; asc, desc = round(m.ascender / 64) * U, round(m.descender / 64) * U
    fb = FontBuilder(size * U, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(C); fb.setupGlyf(G); fb.setupHorizontalMetrics(M); fb.setupHorizontalHeader(ascent=asc, descent=desc)
    style = {(0, 0): 'Regular', (1, 0): 'Bold', (0, 1): 'Italic', (1, 1): 'Bold Italic'}[(int(bold), int(italic))]
    fb.setupNameTable(dict(familyName=name, styleName=style, fullName=f'{name} {style}', psName=(name + '-' + style).replace(' ', ''), version='1.0')); fb.setupOS2(sTypoAscender=asc, sTypoDescender=desc, sTypoLineGap=0, usWinAscent=asc, usWinDescent=-desc, usWeightClass=700 if bold else 400); fb.setupPost()
    gs = newTable('gasp'); gs.version = 1; gs.gaspRange = {0xFFFF: 0}; fb.font['gasp'] = gs      # asks the system not to smooth
    fb.font.flavor = 'woff2' if out.endswith('woff2') else None; fb.save(out); return out

def find_font(n):
    for k in ('/usr/share/fonts', os.path.expanduser('~/.fonts'), '/Library/Fonts', 'C:/Windows/Fonts'):
        t = glob.glob(k + '/**/' + n, recursive=True)
        if t: return t[0]
    raise SystemExit('Typeface not found: ' + n + ' (packages fonts-dejavu and fonts-liberation)')
SET = [('Crisp Sans', 'DejaVuSans%s.ttf', ('', '-Bold'), (10, 11, 13, 15)), ('Crisp Narrow', 'DejaVuSansCondensed%s.ttf', ('', '-Bold'), (11, 13)),
           ('Crisp Grotesk', 'LiberationSans-%s.ttf', ('Regular', 'Bold'), (11, 12, 13, 16)), ('Crisp Serif', 'LiberationSerif-%s.ttf', ('Regular', 'Bold'), (13, 16)), ('Crisp Mono', 'LiberationMono-%s.ttf', ('Regular', 'Bold'), (13,))]
if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('ttf', nargs='?'); p.add_argument('size', type=int, nargs='?'); p.add_argument('-o', '--out'); p.add_argument('--name', default='Crisp'); p.add_argument('--bold', action='store_true'); p.add_argument('--all-fonts', metavar='FOLDER'); a = p.parse_args()
    if a.all_fonts:
        css = '/* Bitmap fonts. Family = typeface + size; font-size must equal the number in the name (or a multiple of it). */\n'
        for n, pattern_, st, R in SET:
            for r in R:
                for i, s in enumerate(st):
                    pl = f"{n.lower().replace(' ', '-')}-{r}{'-b' if i else ''}.woff2"; make(find_font(pattern_ % s), r, os.path.join(a.all_fonts, pl), f'{n} {r}', bool(i)); css += f'@font-face{{font-family:"{n} {r}";font-weight:{700 if i else 400};src:url({pl}) format("woff2")}}\n'
        open(os.path.join(a.all_fonts, 'crisp.css'), 'w').write(css); print(sum(os.path.getsize(f) for f in glob.glob(a.all_fonts + '/crisp-*')) // 1024, 'KB')
    else: print(make(a.ttf, a.size, a.out or f'crisp-{a.size}.woff2', a.name, a.bold))
