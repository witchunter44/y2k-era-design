#!/usr/bin/env python3
"""Prerendering the 1996-2003 way: POV-Ray scene -> final pixels right away -> sharpening, small palette, dithering -> GIF or JPG.

  python prerender.py capsule.pov -o start.gif --size 132x40 -D KR=.1 KG=.6 KB=1 --label "Start"
  python prerender.py spin.pov -o mail.gif --size 48x40 --frames 12 --alpha --matte ffffcc -D KIND=0
  python prerender.py --letters "BLACKWATER" Slab.ttf -o title.png        # height map with a chiselled edge for title-water.pov
  python prerender.py title-water.pov -o banner.gif --size 640x110 --frames 6 --ms 160 -D PROP=9.2

Starter scenes live in assets/pov (copy them into the project folder and rework them). The program: apt-get install povray,
brew install povray, or the installer from povray.org. POV-Ray has been around since 1991 and home-made 3D web graphics of the
time came out of it, so the character comes for free.
Render at the size the picture will have on the page. A big render scaled down looks modern.
"""
import argparse, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import age
POV = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'pov')
def letters(text, ttf, out, bevel_px=26, px=420):
    from scipy.ndimage import distance_transform_edt as edt
    f = ImageFont.truetype(ttf, px); b = f.getbbox(text); w, h = b[2] - b[0] + 40, b[3] - b[1] + 40; m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((20 - b[0], 20 - b[1]), text, font=f, fill=255)
    d = np.clip(edt(np.asarray(m) > 127) / bevel_px, 0, 1); Image.fromarray(((d * .92 + (d > 0) * .08) * 65535).astype('uint16')).save(out); print(out, f'-D PROP={w / h:.2f}')
def pov(scene, w, h, clock, defs_, alpha, out):
    if not shutil.which('povray'): sys.exit('povray not found. Install it (apt-get install povray), or draw the element in SVG and run it through svg_to_gif.py.')
    r = subprocess.run(['povray', '+I' + os.path.basename(scene), '+O' + out, f'+W{w}', f'+H{h}', f'+K{clock}', '+A0.2', '+AM2', '+R3', '+Q9', '-D', '+L' + os.path.abspath(POV), *(['+UA'] if alpha else []), *('Declare=' + z for z in defs_)], cwd=os.path.dirname(os.path.abspath(scene)), capture_output=True, text=True)
    if r.returncode or not os.path.exists(out): i = r.stderr.lower().find('error'); sys.exit(r.stderr[max(0, i - 300):i + 500])
def add_caption(im, text, xy, color, shadow, bold=True):
    """Podpis pismem bitmapowym, jak dopisywany potem w programie graficznym."""
    import crisp_font as of; t = os.path.join(tempfile.gettempdir(), 'podpis.ttf'); of.make(of.find_font('LiberationSans-%s.ttf' % ('Bold' if bold else 'Regular')), 12, t, 'Podpis', bold); f = ImageFont.truetype(t, 12); d = ImageDraw.Draw(im); d.fontmode = '1'; w = round(f.getlength(text)); x, y = xy or ((im.width - w) // 2, im.height // 2 - 7)
    if shadow: d.text((x + 1, y + 1), text, font=f, fill=shadow)
    d.text((x, y), text, font=f, fill=color); return im
if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('scene', nargs='?'); p.add_argument('-o', '--out', required=True); p.add_argument('--letters', nargs=2, metavar=('TEXT', 'TTF')); p.add_argument('--size', default='156x93'); p.add_argument('--frames', type=int, default=1); p.add_argument('--ms', type=int, default=120)
    p.add_argument('-D', nargs='*', default=[], metavar='NAME=VALUE'); p.add_argument('--alpha', action='store_true'); p.add_argument('--matte', default='ffffff'); p.add_argument('--year', type=int, default=1999); p.add_argument('--colors', type=int, default=64); p.add_argument('--label'); p.add_argument('--xy', type=int, nargs=2); p.add_argument('--color', default='ffffff'); p.add_argument('--shadow', default='000000'); a = p.parse_args()
    if a.letters: letters(*a.letters, a.out); sys.exit()
    w, h = map(int, a.size.split('x')); u = age.YEARS[max((r for r in age.YEARS if r <= a.year), default=1996)]; K = []
    with tempfile.TemporaryDirectory() as t:
        for k in range(a.frames):
            f = os.path.join(t, f'{k}.png'); pov(a.scene, w, h, k / a.frames, a.D, a.alpha, f); im = Image.open(f).convert('RGBA'); al = im.split()[3]; r = age.sharpen_img(im.convert('RGB'), u['sharpen'] * .7)
            if a.label: add_caption(r, a.label, a.xy, age.hx(a.color), age.hx(a.shadow))
            if a.alpha: r.putalpha(al)
            K.append(r)
    if a.frames > 1: age.animation(K, a.out, a.colors, a.ms, age.hx(a.matte))
    else: age.save_img(K[0] if a.alpha or a.out.lower().endswith('gif') else age.add_noise(K[0], u['noise']), a.out, a.colors, u['jpg'], matte=age.hx(a.matte))
    print(a.out, os.path.getsize(a.out), 'B')
