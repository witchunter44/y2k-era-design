#!/usr/bin/env python3
"""Seamless background tiles in the style of 1996-2006: small, few colours, ready for background-repeat.

  python textures.py paper  -o bg.gif --color c4b693 --size 200
  python textures.py list             # all patterns
  python textures.py water -o w.gif --color 006699 --colors 24 --dither

They are seamless because the noise is computed in the frequency domain (an FFT is periodic), and the small palette comes from
saving to GIF. Both are exactly what you see in tiles from the time.
"""
import argparse, sys
import numpy as np
from PIL import Image, ImageDraw

def noise(n, beta, rng, kx=1.0, ky=1.0):
    """Periodic 1/f^beta noise, normalised to 0..1. kx, ky stretch it along an axis (metal, wood)."""
    fx = np.fft.fftfreq(n)[None, :] * n * kx
    fy = np.fft.fftfreq(n)[:, None] * n * ky
    r = np.sqrt(fx ** 2 + fy ** 2); r[0, 0] = 1
    s = np.fft.ifft2(np.fft.fft2(rng.standard_normal((n, n))) / r ** beta).real
    lo, hi = np.percentile(s, [0.5, 99.5])
    return np.clip((s - lo) / (hi - lo), 0, 1)

def relief(h, amount=1.0):
    """Light from the upper left, like the Emboss / Bevel filter."""
    dx = np.roll(h, -1, 1) - np.roll(h, 1, 1); dy = np.roll(h, -1, 0) - np.roll(h, 1, 0)
    v = -(dx + dy) * amount
    return v

def tint(color, v, span_=0.35):
    """v in -1..1 lightens / darkens the base colour (shadows warmer and darker, light closer to white)."""
    c = np.array(color, float)[None, None, :]; v = np.clip(v, -1, 1)[..., None]
    return np.where(v > 0, c + (255 - c) * v * span_ * 1.2, c * (1 + v * span_ * 1.3))

def paper(n, k, rng):       # crumpled paper: flat facets folded along edges, plus grain
    yy, xx = np.mgrid[0:n, 0:n]; v = np.zeros((n, n))
    for m, weight in ((max(7, n // 16), .75), (max(16, n // 6), .45)):
        pts = rng.uniform(0, n, (m, 2)); slope = rng.uniform(-1, 1, m); bend = rng.uniform(-1, 1, (m, 2))
        wx = (noise(n, 1.9, rng) - .5) * n * .10; wy = (noise(n, 1.9, rng) - .5) * n * .10
        dx = (xx + wx - pts[:, 0, None, None] + n / 2) % n - n / 2; dy = (yy + wy - pts[:, 1, None, None] + n / 2) % n - n / 2
        d = np.hypot(dx, dy); w = np.exp(-(d - d.min(0)) / (n * .012)); w /= w.sum(0)
        v += weight * (w * (slope[:, None, None] * .5 + (dx * bend[:, 0, None, None] + dy * bend[:, 1, None, None]) / n * 4)).sum(0)
    v += (noise(n, 1.0, rng) - .5) * .45 + relief(noise(n, 1.5, rng), 1.6) * .5
    return tint(k, v * .55)

def stars(n, k, rng):      # night sky: 1-2 px stars, a few crosses
    a = np.zeros((n, n, 3)) + np.array(k, float) * .12
    neb = np.clip(noise(n, 2.2, rng) - .55, 0, 1)[..., None] * np.array(k, float) * .9
    a = a + neb
    for _ in range(int(n * n / 420)):
        x, y = rng.integers(0, n, 2); a[y, x] = rng.choice([90, 130, 180, 255]) * np.array(rng.choice([[1, 1, 1], [.8, .9, 1], [1, .95, .75]]))
    for _ in range(max(2, n // 45)):
        x, y = rng.integers(0, n, 2); a[y, x] = 255
        for ddx, ddy in ((1, 0), (-1, 0), (0, 1), (0, -1)): a[(y + ddy) % n, (x + ddx) % n] = 150
    return a

def water(n, k, rng):         # caustics like at the bottom of a pool
    yy, xx = np.mgrid[0:n, 0:n]; m = max(9, n // 14); pts = rng.uniform(0, n, (m, 2))
    wx = (noise(n, 2.2, rng) - .5) * n * .22; wy = (noise(n, 2.2, rng) - .5) * n * .22
    d = np.stack([np.hypot((xx + wx - px + n / 2) % n - n / 2, (yy + wy - py + n / 2) % n - n / 2) for px, py in pts]); d.sort(0)
    e = np.exp(-(d[1] - d[0]) / (n * .022)); v = e * 1.15 - .28 + (noise(n, 2.0, rng) - .5) * .35
    return tint(k, v, .55)

def metal(n, k, rng):        # brushed aluminium
    v = (noise(n, .35, rng, kx=14, ky=.5) - .5) * .9 + (noise(n, .9, rng, kx=7, ky=.6) - .5) * .5
    return tint(k, v * .6)

def marble(n, k, rng):
    t = noise(n, 1.9, rng); yy, xx = np.mgrid[0:n, 0:n]
    z = np.abs(np.sin(2 * np.pi * ((xx + yy) / n) + t * 9)); v = .55 - np.exp(-z * 7) * 1.5 + (noise(n, 1.3, rng) - .5) * .5
    return tint(k, v * .7)

def carbon(n, k, rng):       # 8x8 weave, size rounded to a multiple of 8
    n = max(8, n // 8 * 8); yy, xx = np.mgrid[0:n, 0:n]; b = ((xx // 4 + yy // 4) % 2)
    g = np.where(b, (yy % 4) / 3, (xx % 4) / 3); return tint(k, (g - .55) * 1.1, .5)

def treadplate(n, k, rng):       # tread plate
    n = max(32, n // 32 * 32); h = np.zeros((n, n)); yy, xx = np.mgrid[0:32, 0:32]
    def rom(cx, cy, s):
        u = ((xx - cx + 16) % 32 - 16); w = ((yy - cy + 16) % 32 - 16)
        a = (u + s * w) / 1.414; b = (u - s * w) / 1.414; return np.clip(1.15 - (a / 6.2) ** 2 - (b / 2.1) ** 2, 0, 1) ** .5
    tile = np.maximum(rom(8, 8, 1), np.maximum(rom(24, 8, -1), np.maximum(rom(24, 24, 1), rom(8, 24, -1))))
    h = np.tile(tile, (n // 32, n // 32)); return tint(k, relief(h, 1.0) + (noise(n, .7, rng) - .5) * .25)

def clouds(n, k, rng):
    v = np.clip((noise(n, 2.1, rng) - .45) * 2.6, 0, 1)[..., None]; c = np.array(k, float)
    return c * (1 - v) + 252 * v

def canvas(n, k, rng):       # canvas / fabric, safe under text
    yy, xx = np.mgrid[0:n, 0:n]; v = ((xx % 2) * .5 + (yy % 2) * .5 - .5) * .35 + (noise(n, .5, rng) - .5) * .4
    return tint(k, v * .6)

def concrete(n, k, rng):        # UrBling / Urban Grunge
    v = (noise(n, 1.6, rng) - .5) * 1.3 + (noise(n, .4, rng) - .5) * .5; crack = np.exp(-np.abs(noise(n, 1.7, rng) - .5) * 60)
    return tint(k, v - crack * .5, .5)

def wood(n, k, rng):       # vertical planks: grain, gaps, a few knots
    yy, xx = np.mgrid[0:n, 0:n]; wave = (noise(n, 2.4, rng, kx=1.2, ky=.35) - .5)
    grain = np.sin(2 * np.pi * (xx / n * 9 + wave * 5.5)) * .32 + (noise(n, .55, rng, kx=.7, ky=11) - .5) * 1.1 + (noise(n, 1.2, rng, kx=1, ky=5) - .5) * .5
    d = n / 2; edge = xx % d; grain = grain - (edge < 1.5) * 1.9 + ((edge >= 1.5) & (edge < 2.5)) * .7 - (edge > d - 1.5) * .8
    return tint(k, grain * .58, .5)

def sand(n, k, rng):       # fine gravel, a calm background for text
    v = (noise(n, .15, rng) - .5) * 1.1 + relief(noise(n, .8, rng), 1.6) * .5 + (noise(n, 2.2, rng) - .5) * .25
    return tint(k, v * .42)

def scanlines(n, k, rng):        # horizontal 1 px lines, panels from 2000-2005
    n = max(4, n // 4 * 4); yy, xx = np.mgrid[0:n, 0:n]; return tint(k, np.where(yy % 4 < 2, .22, 0.02), .5)

def diagonal(n, k, rng):         # diagonal Web 2.0 stripes
    n = max(8, n // 8 * 8); yy, xx = np.mgrid[0:n, 0:n]; return tint(k, np.where((xx + yy) % 8 < 4, .16, 0.0), .5)

def checker(n, k, rng):  # 50% dither between the colour and white, like the slider track in Win9x
    n = 2; a = np.full((2, 2, 3), 255.); a[0, 0] = a[1, 1] = k; return a

PATTERNS = {f.__name__: f for f in (paper, stars, water, metal, marble, carbon, treadplate, clouds, canvas, concrete, wood, sand, scanlines, diagonal, checker)}

def make(pattern, color='999999', size=128, seed=1, colors=48, dither=False):
    k = tuple(int(color.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    a = PATTERNS[pattern](size, k, np.random.default_rng(seed))
    im = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
    return im.quantize(colors, dither=Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE) if colors else im

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('pattern'); p.add_argument('-o', '--out', default='tlo.gif'); p.add_argument('--color', default='999999')
    p.add_argument('--size', type=int, default=128); p.add_argument('--seed', type=int, default=1)
    p.add_argument('--colors', type=int, default=48, help='0 = full colour (PNG/JPG)'); p.add_argument('--dither', action='store_true')
    a = p.parse_args()
    if a.pattern == 'list': print(' '.join(PATTERNS)); sys.exit()
    if a.pattern not in PATTERNS: sys.exit('Unknown pattern. Available: ' + ' '.join(PATTERNS))
    im = make(a.pattern, a.color, a.size, a.seed, a.colors, a.dither)
    if a.out.lower().endswith(('jpg', 'jpeg')): im.convert('RGB').save(a.out, quality=62)
    else: im.save(a.out)
    print(a.out, im.size, 'colors:', a.colors or 'full palette')
