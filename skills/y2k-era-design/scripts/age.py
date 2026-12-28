#!/usr/bin/env python3
"""Takes the modern smoothness out of a picture: does what screens, file formats and habits of a given year did.

  python age.py render.png -o photo.jpg  --year 1999            # photo or render for a page
  python age.py icon.png   -o icon.gif   --year 1999            # .gif = small palette, dithering, 1-bit transparency
  python age.py bg.png     -o bg.png     --year 2001 --bits 16  # 16-bit screen: bands plus a fine grid
  python age.py poster.png -o poster.jpg --printed              # scanned print: shifted inks, paper grain
  python age.py --frames f0.png f1.png f2.png -o move.gif --colors 48 --ms 120   # frames -> GIF, the dithering stays put
  python age.py --gradient "3976df 0,448bf0 5,2259d4 30,2461df 86,1941a5 100" --height 30 -o bar.png   # 8 px strip for repeat-x

What --year sets (you can override each one): 1996 web-safe palette with error diffusion, 1998 32 colours, 1999 64 colours and
JPG 58, 2001 JPG 66, 2004 JPG 72, 2007 JPG 84. Pass the picture at its final size: scaling afterwards ruins the effect.
"""
import argparse, io, os
import numpy as np
from PIL import Image, ImageFilter
B = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22], [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25], [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]]) / 64 - .5
YEARS = {1996: dict(sharpen=60, noise=0, colors='web', jpg=50), 1998: dict(sharpen=110, noise=2, colors=32, jpg=52), 1999: dict(sharpen=130, noise=2, colors=64, jpg=58), 2001: dict(sharpen=110, noise=1.5, colors=128, jpg=66), 2004: dict(sharpen=80, noise=1.5, colors=255, jpg=72), 2007: dict(sharpen=50, noise=1, colors=255, jpg=84)}
hx = lambda s: tuple(int(s.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
def bayer(w, h): return np.tile(B, (h // 8 + 1, w // 8 + 1))[:h, :w, None]
def sharpen_img(im, amount): return im.filter(ImageFilter.UnsharpMask(radius=.7, percent=int(amount), threshold=0)) if amount else im
def add_noise(im, s, seed=1):
    if not s: return im
    a = np.asarray(im, float); return Image.fromarray(np.clip(a + np.random.default_rng(seed).normal(0, s, a.shape[:2])[..., None], 0, 255).astype('uint8'))
def bits16(im, r=(5, 6, 5)):
    """High Color 565 with ordered dithering: a faint grid and bands in gradients."""
    a = np.asarray(im.convert('RGB'), float); k = bayer(a.shape[1], a.shape[0]); n = np.array([2 ** b - 1 for b in r]); return Image.fromarray((np.clip(np.round(a / 255 * n + k * .9), 0, n) / n * 255).round().astype('uint8'))
def palette(im, colors, ordered=False):
    """colors: a number or 'web'. Error diffusion by default; ordered=True gives a Bayer grid."""
    im = im.convert('RGB')
    if colors == 'web':
        a = np.asarray(im, float)
        if ordered: return Image.fromarray((np.clip(np.round(a / 51 + bayer(im.width, im.height)), 0, 5) * 51).astype('uint8')).quantize(216, dither=0)
        p = Image.new('P', (1, 1)); p.putpalette(sum([[r * 51, g * 51, b * 51] for r in range(6) for g in range(6) for b in range(6)], []) + [0] * 120); return im.quantize(palette=p, dither=Image.Dither.FLOYDSTEINBERG)
    if ordered: im = Image.fromarray(np.clip(np.asarray(im, float) + bayer(im.width, im.height) * (300 / max(4, colors) ** .72), 0, 255).astype('uint8'))
    pal = pick_palette(im, colors) if colors >= 16 else im.quantize(colors, dither=0); return im.quantize(palette=pal, dither=0) if ordered else diffuse(im, pal)
def pick_palette(im, n, protect=6):
    """A palette with room for rare, strong colours (a red LED, a blue fish) that ordinary quantisation averages away."""
    im = im.convert('RGB'); a = np.asarray(im, float).reshape(-1, 3); q = im.quantize(max(2, n - protect), method=Image.Quantize.MEDIANCUT, dither=0); b = np.asarray(q.convert('RGB'), float).reshape(-1, 3); e = np.abs(a - b).sum(1); g = a[e >= np.partition(e, -max(8, len(e) // 90))[-max(8, len(e) // 90)]]
    x = Image.fromarray(g.astype('uint8')[None]).quantize(protect, method=Image.Quantize.MEDIANCUT, dither=0); pal = (q.getpalette() + [0] * 768)[:(n - protect) * 3] + (x.getpalette() + [0] * 24)[:protect * 3]; P = Image.new('P', (1, 1)); P.putpalette(pal + pal[-3:] * (256 - n)); return P
def diffuse(im, pal, threshold=120):
    """Dithering without sparks: a pixel that landed on a colour far from the original gets the nearest one."""
    im = im.convert('RGB'); q = im.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG); z = im.quantize(palette=pal, dither=0); e = np.abs(np.asarray(q.convert('RGB'), int) - np.asarray(im, int)).sum(2); d = np.where(e > threshold, np.array(z), np.array(q)).astype('uint8'); g = Image.fromarray(d); g.putpalette(pal.getpalette()); return g
def jpg(im, q, times=1):
    for _ in range(times): b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=q, subsampling=2); im = Image.open(io.BytesIO(b.getvalue())).convert('RGB')
    return im
def printed(im, seed=3):
    """A scanned poster: inks off by a fraction of a pixel, paper fibre, worn blacks, yellowing."""
    a = np.asarray(im.convert('RGB').filter(ImageFilter.GaussianBlur(.45)), float); q = np.random.default_rng(seed); h, w = a.shape[:2]
    import cv2
    for c, (dx, dy) in enumerate(((.8, -.3), (0, 0), (-.7, .6))): a[..., c] = cv2.warpAffine(a[..., c], np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
    n = q.normal(0, 1, (h, w)).astype('float32'); wl = cv2.GaussianBlur(n, (0, 0), 1.1) * 5 + cv2.GaussianBlur(n, (0, 0), 14) * 55 + q.normal(0, 3.2, (h, w)); a = a + wl[..., None] * (.35 + .65 * a.mean(2, keepdims=True) / 255)
    specks = cv2.GaussianBlur(q.random((h, w)).astype('float32'), (0, 0), .8); blacks = a.mean(2) < 70; a[blacks & (specks > np.quantile(specks, .998))] += 95    # unprinted specks in the blacks
    return Image.fromarray(np.clip(a * [.985, .965, .90] + [14, 11, 8], 0, 255).astype('uint8'))
def save_img(im, out, colors=64, quality=58, ordered=False, matte=(255, 255, 255)):
    e = os.path.splitext(out)[1].lower(); A = np.asarray(im.split()[3]) if im.mode == 'RGBA' else None; t = im.convert('RGB')
    if A is not None: t = Image.new('RGB', im.size, matte); t.paste(im, mask=im.split()[3])
    if e in ('.jpg', '.jpeg'): t.save(out, quality=quality, subsampling=2)
    elif e == '.gif':
        n = min(255, 216 if colors == 'web' else colors); p = palette(t, colors if colors == 'web' else n, ordered)
        if A is not None: d = np.array(p); d[A < 128] = n; g = Image.fromarray(d); g.putpalette((p.getpalette() + [0] * 768)[:n * 3] + [255, 0, 255]); g.save(out, transparency=n)
        else: p.save(out)
    else: (im if A is not None else t).save(out)
    return out
def animation(frames, out, colors=48, ms=120, matte=(255, 255, 255), threshold=14):
    """A GIF with one palette for all frames. Pixels that barely changed get exactly the same colour as in the first frame:
    the dithering stays still instead of crawling all over the picture, and the file gets smaller."""
    R = [np.asarray(k.convert('RGBA')) for k in frames]; A = [r[..., 3] for r in R]; ma = any((x < 128).any() for x in A); M = []
    for r in R: al = r[..., 3:].astype(float) / 255; M.append((r[..., :3] * al + np.array(matte) * (1 - al)).round().astype('uint8'))
    n = min(255 if ma else 256, colors); pal = pick_palette(Image.fromarray(np.concatenate(M)), n) if n >= 16 else Image.fromarray(np.concatenate(M)).quantize(n, dither=0); d0 = np.array(diffuse(Image.fromarray(M[0]), pal)); K = []
    for m, x in zip(M, A):
        st = np.abs(m.astype(int) - M[0]).max(2) < threshold; w = np.where(st[..., None], M[0], m).astype('uint8'); d = np.array(diffuse(Image.fromarray(w), pal)); d = np.where(st, d0, d).astype('uint8')
        if ma: d[x < 128] = n
        g = Image.fromarray(d); g.putpalette((pal.getpalette() + [0] * 768)[:n * 3] + ([255, 0, 255] if ma else [])); K.append(g)
    K[0].save(out, save_all=True, append_images=K[1:], duration=ms, loop=0, optimize=False, **(dict(transparency=n, disposal=2) if ma else dict(disposal=1))); return out
def gradient(stops, height, width=8, bits=(5, 5, 5)):
    P = sorted((float(p), hx(c)) for c, p in (s.split() for s in stops.split(','))); y = np.linspace(0, 100, height); a = np.stack([np.interp(y, [p for p, _ in P], [c[i] for _, c in P]) for i in range(3)], 1)[:, None, :].repeat(width, 1)
    return bits16(Image.fromarray(a.round().astype('uint8')), bits)
if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file', nargs='?'); p.add_argument('-o', '--out', required=True); p.add_argument('--year', type=int, default=1999)
    p.add_argument('--sharpen', type=float); p.add_argument('--noise', type=float); p.add_argument('--colors'); p.add_argument('--quality', type=int); p.add_argument('--bits', type=int, choices=[16]); p.add_argument('--bayer', action='store_true', help='ordered dithering instead of error diffusion')
    p.add_argument('--matte', default='ffffff'); p.add_argument('--printed', action='store_true'); p.add_argument('--gradient'); p.add_argument('--frames', nargs='+', help='pliki kolejnych klatek -> animowany GIF'); p.add_argument('--ms', type=int, default=120); p.add_argument('--height', type=int, default=30); a = p.parse_args()
    if a.gradient: gradient(a.gradient, a.height).save(a.out)
    elif a.frames: animation([Image.open(f) for f in a.frames], a.out, int(a.colors or 48), a.ms, hx(a.matte))
    else:
        u = dict(YEARS[max((r for r in YEARS if r <= a.year), default=1996)]); k = a.colors or u['colors']; k = k if k == 'web' else int(k); im = Image.open(a.file); im = im.convert('RGBA' if 'A' in im.getbands() or 'transparency' in im.info else 'RGB'); al = im.split()[3] if im.mode == 'RGBA' else None; t = im.convert('RGB')
        if a.printed: t = printed(t)
        t = add_noise(sharpen_img(t, u['sharpen'] if a.sharpen is None else a.sharpen), u['noise'] if a.noise is None else a.noise); t = bits16(t) if a.bits else t
        if al: t.putalpha(al)
        save_img(t, a.out, k, a.quality or u['jpg'], a.bayer, hx(a.matte))
    print(a.out, os.path.getsize(a.out), 'B')
