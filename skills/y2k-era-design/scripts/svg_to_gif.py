#!/usr/bin/env python3
"""SVG drawings -> small GIFs and JPGs like from a 1999 graphics program: 1:1 scale, few colours, dithering, 1-bit transparency.

  python svg_to_gif.py drawings.html -o images/ --matte 462014          # every <svg id="..."> becomes id.gif
  python svg_to_gif.py drawings.html -o images/ --jpg banner photo      # these two as JPG

drawings.html is an ordinary page with many <svg id="name" width height>; load fonts there too, with @font-face.
--matte is the colour the picture will stand on: half-transparent edges are mixed with it, so there is no light halo.
Needs playwright with Chromium.
"""
import argparse, io, os
import numpy as np
from PIL import Image
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file'); p.add_argument('-o', '--out', default='.'); p.add_argument('--matte', default='ffffff'); p.add_argument('--colors', type=int, default=63); p.add_argument('--jpg', nargs='*', default=[]); p.add_argument('--quality', type=int, default=68); p.add_argument('--only', nargs='*'); a = p.parse_args()
from playwright.sync_api import sync_playwright
matte = tuple(int(a.matte.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)); os.makedirs(a.out, exist_ok=True); n = min(255, a.colors)
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--disable-lcd-text']); pg = b.new_page(viewport=dict(width=1200, height=2000)); pg.goto('file://' + os.path.abspath(a.file)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
    for i in a.only or pg.eval_on_selector_all('body svg[id]', 'e=>e.map(x=>x.id)'):
        im = Image.open(io.BytesIO(pg.locator('#' + i).screenshot(omit_background=True))).convert('RGBA')
        if i in a.jpg: f = os.path.join(a.out, i + '.jpg'); t = Image.new('RGB', im.size, matte); t.paste(im, mask=im.split()[3]); t.save(f, quality=a.quality)
        else:
            A = np.array(im)[..., 3]; t = Image.new('RGB', im.size, matte); t.paste(im, mask=im.split()[3]); q = t.quantize(n, dither=Image.Dither.FLOYDSTEINBERG); d = np.array(q); d[A < 128] = n; g = Image.fromarray(d); g.putpalette((q.getpalette() + [0] * 768)[:n * 3] + [255, 0, 255]); f = os.path.join(a.out, i + '.gif'); g.save(f, transparency=n)
        print(f, im.size, os.path.getsize(f), 'B')
    b.close()
