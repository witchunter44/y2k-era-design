#!/usr/bin/env python3
"""Small period GIFs drawn pixel by pixel, without smoothing.

  python gifs.py button       -o made.gif --text "MADE WITH|NOTEPAD" --color 003366 --accent ffcc00 [--blink]
  python gifs.py counter      -o digits.gif --style drum|lcd|led       # strip of digits 0-9, cell 15x20
  python gifs.py new          -o new.gif --text NEW
  python gifs.py construction -o wip.gif --text "UNDER CONSTRUCTION"
  python gifs.py line         -o hr.gif --color 0099cc --width 468     # animated divider
  python gifs.py ball         -o ball.gif --color cc0000               # 3D bullet 12x12
  python gifs.py envelope     -o mail.gif                              # envelope with a letter sliding out

The Silkscreen font (Jason Kottke, 1999, OFL licence) is in assets/fonts, extended with Polish letters.
Draw it only in multiples of 8 px, otherwise the pixels fall apart.
"""
import argparse, math, os
from PIL import Image, ImageDraw, ImageFont

F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts')
def font(px=8, bold=False): return ImageFont.truetype(os.path.join(F, 'Silkscreen-%s.ttf' % ('Bold' if bold else 'Regular')), px)
def hx(s): s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
def canvas(w, h, k=(0, 0, 0)):
    im = Image.new('RGB', (w, h), k); d = ImageDraw.Draw(im); d.fontmode = '1'; return im, d
def label(d, xy, s, f, k, shadow=None, anchor='la'):
    if shadow: d.text((xy[0] + 1, xy[1] + 1), s, font=f, fill=shadow, anchor=anchor)
    d.text(xy, s, font=f, fill=k, anchor=anchor)
def bevel(d, w, h, light, dark):
    d.line([(0, h - 1), (0, 0), (w - 1, 0)], fill=light); d.line([(w - 1, 1), (w - 1, h - 1), (0, h - 1)], fill=dark)
def save_img(fr, out, ms):
    if len(fr) == 1: fr[0].quantize(64, dither=Image.Dither.NONE).save(out); return
    # one palette for all frames so that colours do not flicker
    strip = Image.new('RGB', (fr[0].width, sum(k.height for k in fr)));  y = 0
    for k in fr: strip.paste(k, (0, y)); y += k.height
    pal = strip.quantize(64, dither=Image.Dither.NONE); fr = [k.quantize(palette=pal, dither=Image.Dither.NONE) for k in fr]
    fr[0].save(out, save_all=True, append_images=fr[1:], duration=ms, loop=0, optimize=False, disposal=1)

def button(a):
    w, h = 88, 31; k, ak = hx(a.color), hx(a.accent); rows_ = a.text.split('|')[:3]
    f = font(8); width = max(f.getlength(s) for s in rows_); icon = width <= w - 31   # text too long: the icon gives way
    if width > w - 6: raise SystemExit('Text too long: %d px, %d fit. Shorten it or split it with |.' % (width, w - 6))
    def fr(inv=False):
        im, d = canvas(w, h, k)
        for y in range(1, h - 1): d.line([(1, y), (w - 2, y)], fill=mix(mix(k, (255, 255, 255), .28), mix(k, (0, 0, 0), .35), y / h))
        if icon: d.rectangle([3, 3, 24, h - 4], fill=ak if not inv else mix(k, (0, 0, 0), .5), outline=mix(k, (0, 0, 0), .6))
        # icon: a plain cursor, our own shape instead of somebody's logo
        c = k if not inv else ak
        if icon: d.polygon([(10, 7), (10, 21), (13, 18), (16, 23), (18, 22), (15, 17), (19, 17)], fill=c)
        bevel(d, w, h, mix(k, (255, 255, 255), .75), (0, 0, 0)); y = (h - 9 * len(rows_)) // 2 - 1
        for i, s in enumerate(rows_): label(d, (27 if icon else int((w - f.getlength(s)) // 2) + 1, y + 9 * i), s, f, (255, 255, 255) if i or not inv else ak, (0, 0, 0))
        return im
    save_img([fr(), fr(True)] if a.blink else [fr()], a.out, 700)

SEG = {0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abfgcd'}
def segments(d, x, y, n, on, off):
    P = dict(a=[(2, 0), (8, 0), (7, 1), (3, 1)], g=[(2, 7), (8, 7), (7, 8), (3, 8)], d=[(3, 14), (7, 14), (8, 15), (2, 15)],
             f=[(0, 1), (0, 6), (1, 6), (1, 2)], b=[(10, 1), (10, 6), (9, 6), (9, 2)], e=[(0, 9), (0, 14), (1, 13), (1, 9)], c=[(10, 9), (10, 14), (9, 13), (9, 9)])
    for s, p in P.items(): d.polygon([(x + a, y + b) for a, b in p], fill=on if s in SEG[n] else off)
def counter(a):
    cw, ch = 15, 20; im, d = canvas(cw * 10, ch)
    for n in range(10):
        x = n * cw
        if a.style == 'drum':   # mechanical drum: rounded vertically, white paint
            for y in range(ch):
                t = math.sin(math.pi * (y + .5) / ch); d.line([(x, y), (x + cw - 2, y)], fill=tuple(int(14 + 62 * t) for _ in range(3)) if not a.red else (int(60 + 130 * t), int(6 + 24 * t), int(4 + 16 * t)))
            f = font(16, False); d.text((x + 7, 10), str(n), font=f, fill=(0, 0, 0), anchor='mm'); d.text((x + 7, 9), str(n), font=f, fill=(246, 244, 232), anchor='mm')
            d.line([(x + cw - 1, 0), (x + cw - 1, ch)], fill=(0, 0, 0)); d.line([(x, 0), (x, ch)], fill=(110, 110, 110))
        else:
            bg, on, off = ((154, 170, 138), (24, 32, 20), (142, 158, 127)) if a.style == 'lcd' else ((16, 0, 0), (255, 40, 20), (52, 6, 4))
            d.rectangle([x, 0, x + cw, ch], fill=bg); segments(d, x + 2, 2, n, on, off)
    save_img([im], a.out, 0)

def new_badge(a):
    f = font(8, True); w = int(f.getlength(a.text)) + 9; fr = []
    for t, k in (((255, 255, 0), (204, 0, 0)), ((255, 255, 255), (255, 102, 0)), ((204, 0, 0), (255, 255, 0))):
        im, d = canvas(w, 13, k); bevel(d, w, 13, mix(k, (255, 255, 255), .6), mix(k, (0, 0, 0), .5)); label(d, (5, 1), a.text, f, t); fr.append(im)
    save_img(fr, a.out, 220)

def construction(a):
    f = font(8, True); w = max(150, int(f.getlength(a.text)) + 30); h = 40; fr = []
    for t in range(4):
        im, d = canvas(w, h, (255, 204, 0))
        for x in range(-h, w + 24, 16):
            for y0 in (0, h - 9): d.polygon([(x + t * 4, y0 + 8), (x + 8 + t * 4, y0 + 8), (x + 16 + t * 4, y0), (x + 8 + t * 4, y0)], fill=(0, 0, 0))
        bevel(d, w, h, (255, 240, 150), (120, 90, 0)); label(d, (w // 2, h // 2), a.text, f, (0, 0, 0), anchor='mm')
        on = t % 2 == 0
        for x in (10, w - 11): d.ellipse([x - 4, 15, x + 4, 23], fill=(255, 60, 0) if on else (130, 30, 0), outline=(60, 0, 0)); d.point((x - 1, 17), fill=(255, 230, 200))
        fr.append(im)
    save_img(fr, a.out, 180)

def line_gif(a):
    k = hx(a.color); fr = []; w = a.width; n = 12
    for t in range(n):
        im, d = canvas(w, 4);
        for x in range(w):
            u = (x / w - t / n) % 1; g = max(0, 1 - abs(u - .5) * 5); c = mix(mix(k, (0, 0, 0), .35), (255, 255, 255), g)
            d.point((x, 0), fill=mix(c, (255, 255, 255), .45)); d.point((x, 1), fill=c); d.point((x, 2), fill=mix(c, (0, 0, 0), .3)); d.point((x, 3), fill=mix(c, (0, 0, 0), .65))
        fr.append(im)
    save_img(fr, a.out, 90)

def ball(a):
    k = hx(a.color); im = Image.new('P', (12, 12), 0); pal = [(255, 0, 255)] + [mix((0, 0, 0), k, .35 + .65 * i / 7) for i in range(8)] + [mix(k, (255, 255, 255), .3 + .7 * i / 6) for i in range(7)]
    im.putpalette(sum(map(list, pal), []))
    for y in range(12):
        for x in range(12):
            nx, ny = (x - 5.5) / 5.6, (y - 5.5) / 5.6; r = nx * nx + ny * ny
            if r <= 1:
                l = max(0, -nx * .5 - ny * .6 + math.sqrt(1 - r) * .62); im.putpixel((x, y), min(15, 1 + int(l * 7.9)) if l < .93 else min(15, 9 + int((l - .93) * 95)))
    im.save(a.out, transparency=0)

def envelope(a):
    fr = []
    for t in (0, 0, 3, 7, 11, 11, 11, 7, 3):
        im = Image.new('RGB', (40, 40), (255, 0, 255)); d = ImageDraw.Draw(im)
        if t: d.rectangle([7, 18 - t, 32, 34], fill=(255, 255, 255), outline=(90, 90, 110)); [d.line([(10, 21 - t + 3 * i), (27 - 4 * (i % 2), 21 - t + 3 * i)], fill=(0, 51, 153)) for i in range(4)]
        d.rectangle([3, 16, 36, 36], fill=(240, 224, 176), outline=(96, 72, 24)); d.line([(4, 35), (19, 25), (20, 25), (35, 35)], fill=(170, 140, 80))
        d.polygon([(3, 16), (36, 16), (20, 28 if not t else 27), (19, 28 if not t else 27)], fill=(252, 240, 204), outline=(96, 72, 24)); fr.append(im)
    pal = fr[4].quantize(15); kq = []
    for k in fr:
        q = k.quantize(palette=pal, dither=Image.Dither.NONE); kq.append(q)
    tr = kq[0].getpixel((0, 0)); kq[0].save(a.out, save_all=True, append_images=kq[1:], duration=130, loop=0, transparency=tr, disposal=2, optimize=False)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    CO = dict(button=button, counter=counter, new=new_badge, construction=construction, line=line_gif, ball=ball, envelope=envelope)
    p.add_argument('kind', choices=CO); p.add_argument('-o', '--out', default='out.gif'); p.add_argument('--text', default='NEW'); p.add_argument('--color', default='003366')
    p.add_argument('--accent', default='ffcc00'); p.add_argument('--style', default='drum', choices=['drum', 'lcd', 'led']); p.add_argument('--width', type=int, default=468); p.add_argument('--blink', action='store_true'); p.add_argument('--red', action='store_true', help='counter: a red drum for the last digit')
    a = p.parse_args(); CO[a.kind](a); print(a.out, os.path.getsize(a.out), 'B')
