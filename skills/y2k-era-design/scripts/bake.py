#!/usr/bin/env python3
"""Turns elements drawn in CSS into 1:1 bitmaps with dithering, so a page becomes a real skin.

  python bake.py skin.html -o skin-baked.html              # 16 bits, Bayer grid, hard edges
  python bake.py window.html -o window-baked.html --soft   # from 2001 on: edges with an alpha channel

Smooth gradients and rounded edges from CSS look modern, especially at x2. An old skin was a picture.
Mark the elements in HTML:
  data-bake              the whole element as one picture (buttons, displays, a case with a fixed size)
  data-bake="x"          only an 8 px strip repeated horizontally (title bars, panels with a changing width)
  data-bake-to="css"     the picture goes to the given selector and the element itself disappears (e.g. a slider thumb)
  data-grain="3"         grain of the material: metal, plastic
The pressed state (:active) and aria-pressed get their own bitmaps. Text stays live, so give it a bitmap font (crisp.css).
Needs playwright with Chromium. The .x2 class (zoom) is switched off while baking, then the result is scaled without smoothing.
"""
import argparse, base64, io, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import age, inline
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file'); p.add_argument('-o', '--out', required=True); p.add_argument('--soft', action='store_true'); p.add_argument('--bits', type=int, nargs=3, default=(5, 6, 5)); a = p.parse_args()
from playwright.sync_api import sync_playwright
URI = {}
def picture(b, noise, x=False):
    im = Image.open(io.BytesIO(b)).convert('RGBA'); al = np.asarray(im)[..., 3]; t = Image.new('RGB', im.size); t.paste(im.convert('RGB')); t = age.bits16(age.add_noise(t, noise), tuple(a.bits))
    if x: s = max(0, im.width // 2 // 8 * 8); return uri(t.crop((s, 0, s + 8, im.height)))
    if al.min() < 250: t.putalpha(Image.fromarray(al if a.soft else np.where(al > 127, 255, 0).astype('uint8')))
    return uri(t)
def uri(im): b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
HIDE = 'html,body{background:transparent!important} body *{visibility:hidden!important} body [data-pt]{visibility:visible!important;color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;transition:none!important;animation:none!important}'
css = []; tmp = os.path.join(os.path.dirname(os.path.abspath(a.file)), '.bake.html')
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--disable-lcd-text']); pg = b.new_page(viewport=dict(width=1100, height=1400)); pg.goto('file://' + os.path.abspath(a.file)); pg.evaluate('document.fonts.ready'); pg.add_style_tag(content='.x2{zoom:1!important}'); pg.wait_for_timeout(300)
    n = pg.evaluate("()=>{const e=[...document.querySelectorAll('[data-bake],[data-bake-to]')];e.forEach((x,i)=>x.dataset.pid=i);return e.length}"); st = pg.add_style_tag(content=HIDE); cd = pg.context.new_cdp_session(pg); cd.send('DOM.enable'); cd.send('CSS.enable')
    def shot(i): return pg.locator(f'[data-pid="{i}"]').screenshot(omit_background=True, animations='disabled')
    for i in range(n):
        d = pg.evaluate("i=>{const e=document.querySelector(`[data-pid=\"${i}\"]`);document.querySelectorAll('[data-pt]').forEach(x=>x.removeAttribute('data-pt'));e.setAttribute('data-pt','');const r=e.getBoundingClientRect();return {mode:e.dataset.bake||'',to:e.getAttribute('data-bake-to'),grain:+(e.dataset.grain||0),ap:e.getAttribute('aria-pressed'),btn:e.tagName==='BUTTON',w:r.width}}", i)
        if not d['w']: continue
        s = d['to'] or f'[data-pid="{i}"]'; x = d['mode'] == 'x'
        if d['ap'] is not None: pg.evaluate("i=>document.querySelector(`[data-pid=\"${i}\"]`).setAttribute('aria-pressed','false')", i)
        base = picture(shot(i), d['grain'], x)
        if x: css.append(f'{s}{{background:url({base}) 0 0 repeat-x!important;image-rendering:pixelated}}'); continue
        css.append(f'{s}{{background:url({base}) 0 0/100% 100% no-repeat border-box border-box!important;border-color:transparent!important;border-radius:0!important;box-shadow:none!important;filter:none!important;image-rendering:pixelated}}{s}::before,{s}::after{{visibility:hidden}}')
        if d['ap'] is not None:
            pg.evaluate("i=>document.querySelector(`[data-pid=\"${i}\"]`).setAttribute('aria-pressed','true')", i); css.append(f'{s}[aria-pressed=true]{{background-image:url({picture(shot(i), d["grain"])})!important}}'); pg.evaluate("([i,v])=>document.querySelector(`[data-pid=\"${i}\"]`).setAttribute('aria-pressed',v)", [i, d['ap']])
        if d['btn'] and not d['to']:
            nd = cd.send('DOM.querySelector', dict(nodeId=cd.send('DOM.getDocument')['root']['nodeId'], selector=f'[data-pid="{i}"]'))['nodeId']; cd.send('CSS.forcePseudoState', dict(nodeId=nd, forcedPseudoClasses=['active'])); w = picture(shot(i), d['grain']); cd.send('CSS.forcePseudoState', dict(nodeId=nd, forcedPseudoClasses=[]))
            if w != base: css.append(f'{s}:active{{background-image:url({w})!important}}')
    b.close()
# write the element numbers into the source in the same order, then put everything into one file
import re
src = open(a.file, encoding='utf-8').read(); k = iter(range(10 ** 6)); src = re.sub(r'<(\w+)((?:\s[^<>]*?)?\sdata-bake(?:-to)?(?:=|\s|>|/))', lambda m: f'<{m.group(1)} data-pid="{next(k)}"{m.group(2)}', src)
src = src.replace('</head>', '<style>[data-bake-to]{display:none!important}\n' + '\n'.join(css) + '</style></head>', 1); open(tmp, 'w', encoding='utf-8').write(src); sys.argv = ['inline', tmp, '-o', a.out]; inline.main(); os.remove(tmp); print('elements baked:', n)
