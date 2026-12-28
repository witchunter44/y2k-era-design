#!/usr/bin/env python3
"""Screenshots at period resolutions and on a phone, plus a check for horizontal overflow and for letters
that start on a fraction of a pixel (a bitmap font goes blurry then).

  python shoot.py page.html                       # 1024x768, 800x600 and a 390x844 phone
  python shoot.py page.html --sizes 1280x1024 --full -o shots/
Needs playwright with Chromium (pip install playwright; playwright install chromium).
"""
import argparse, os, sys
UL = '''()=>{if(!document.body)return [];const z=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--z'))||1,W=document.createTreeWalker(document.body,4),o=[];let n;
while(n=W.nextNode()){if(!n.data.trim())continue;const e=n.parentElement,c=getComputedStyle(e);if(!/^"?(Crisp|Silkscreen)/.test(c.fontFamily)||c.visibility=='hidden')continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getClientRects()[0];if(!b||!b.width)continue;
const f=v=>Math.abs(v*devicePixelRatio-Math.round(v*devicePixelRatio)),k=devicePixelRatio*z,s=parseFloat(c.fontSize);if(f(b.left)>.08||f(b.top)>.08)o.push(`${e.tagName.toLowerCase()}${e.className?'.'+String(e.className).split(' ')[0]:''} "${n.data.trim().slice(0,24)}" x=${b.left.toFixed(2)} y=${b.top.toFixed(2)}`);
const m=c.fontFamily.match(/(\\d+)/);if(m&&s%m[1])o.push(`${e.tagName.toLowerCase()} "${n.data.trim().slice(0,24)}": font for ${m[1]} px used at ${s} px`)}return o}'''
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file'); p.add_argument('--sizes', nargs='*', default=['1024x768', '800x600', '390x844'])
    p.add_argument('--full', action='store_true'); p.add_argument('-o', '--out', default='.'); p.add_argument('--wait', type=int, default=500); a = p.parse_args()
    try: from playwright.sync_api import sync_playwright
    except ImportError: sys.exit('playwright not found. Look at the page in a browser at 1024x768 and on a phone.')
    url = a.file if '://' in a.file else 'file://' + os.path.abspath(a.file); os.makedirs(a.out, exist_ok=True); base = os.path.splitext(os.path.basename(a.file))[0]
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--disable-lcd-text'])
        for o in a.sizes:
            w, h = map(int, o.split('x')); phone = w < 600; pg = b.new_page(viewport=dict(width=w, height=h), device_scale_factor=2 if phone else 1, is_mobile=phone, has_touch=phone); bl = []
            pg.on('pageerror', lambda e: bl.append(str(e))); pg.on('console', lambda m: bl.append(m.text) if m.type == 'error' else None)
            pg.goto(url); pg.wait_for_timeout(a.wait); f = os.path.join(a.out, f'{base}-{o}.png'); pg.screenshot(path=f, full_page=a.full)
            sw = pg.evaluate('document.documentElement.scrollWidth'); print(f, '| content width', sw, 'WARNING: overflows sideways' if sw > w else 'OK', '| errors:', bl or 'none')
            for u in pg.evaluate(UL)[:12]: print('   blurred:', u)
            pg.close()
        b.close()
if __name__ == '__main__': main()
