#!/usr/bin/env python3
"""Looks for anachronisms in HTML/CSS/SVG: things that could not be done in a given year, or that nobody did.

  python check_era.py page.html --year 1999
  python check_era.py page.html --year 2007 --mode museum

Local stylesheets and scripts linked from the file are read too. The rules only point at places to look at:
the decision is yours, because a 2 px shadow in 1999 could have been made in Photoshop and reached the page as a picture.
In "comfort" mode, code in @media for phones and reduced motion is skipped.
"""
import argparse, os, re, sys

def strip_media(css):
    out, i = '', 0
    for m in re.finditer(r'@media[^{]*(?:max-width|prefers-|pointer|hover)[^{]*\{', css):
        if m.start() < i: continue
        out += css[i:m.start()]; g, j = 1, m.end()
        while j < len(css) and g: g += (css[j] == '{') - (css[j] == '}'); j += 1
        i = j
    return out + css[i:]

def px(s): return float(re.match(r'-?[\d.]+', s).group())
WHY = dict(font='a typeface from another decade', shape='this is how interfaces look after 2013', technique='impossible or unused in this year', layout='a layout from modern templates', content='a word or fact from another time', icon='an icon set from another time')
R = []
def rule(cat, since, pattern_, kind, condition=None, flags_=re.I): R.append((cat, since, re.compile(pattern_, flags_), kind, condition))
# since = the first year in which this stops being an anachronism (9999 = always)
rule('font', 9999, r'font[^;{}]*\b(Inter|Poppins|Space Grotesk|Montserrat|DM Sans|Manrope|Plus Jakarta|Outfit|Geist|Satoshi|Playfair|Orbitron|Press Start 2P|SF Pro|system-ui|-apple-system)\b', 'modern typeface')
rule('icon', 9999, r'(lucide|feather-icons|heroicons|font-?awesome|material-(icons|symbols)|phosphor|tabler)', 'line icon library')
rule('icon', 9999, r'[\U0001F300-\U0001FAFF\u2728\u2B50\u26A1\u2705]', 'emoji as an icon; draw a 16 or 32 px icon')
rule('technique', 9999, r'cdn\.tailwindcss|class="[^"]*\b(rounded-(xl|2xl|3xl)|shadow-(lg|xl|2xl)|backdrop-blur|bg-gradient-to)', 'Tailwind classes')
rule('technique', 2006, r'backdrop-filter\s*:\s*(?!none)', 'blurred glass before Vista')
rule('shape', 9999, r'backdrop-filter\s*:[^;]*blur\((\d+)', 'blur above 10 px is 2020 glassmorphism, not Aero', lambda m: px(m.group(1)) > 10)
rule('shape', 2004, r'(?<![\w-])border-radius\s*:\s*(\d+)px', 'radius above 9 px (until 2004 corners were GIFs, usually 3-9 px)', lambda m: 9 < px(m.group(1)) < 40)
rule('shape', 9999, r'(?<![\w-])border-radius\s*:\s*(\d+)px', 'radius of 18-39 px on a large element: a card from 2020', lambda m: 18 <= px(m.group(1)) < 40)
rule('shape', 9999, r'box-shadow\s*:\s*0(?:px)?\s+\d+px\s+(\d+)px', 'wide, soft shadow with no direction', lambda m: px(m.group(1)) >= 24)
rule('technique', 2004, r'(?<![\w-])transition\s*:\s*(?!none)', 'smooth transition; in this year states changed at once (image swap)')
rule('layout', 9999, r':hover\s*\{[^}]*translateY\(-', 'card that lifts on hover')
rule('layout', 9999, r'IntersectionObserver|scroll-snap|animation-timeline|data-aos', 'scroll effects')
rule('layout', 9999, r'font-size\s*:\s*(?:clamp\(|[\d.]+vw)', 'fluid type size')
rule('layout', 2005, r'font(?:-size)?\s*:[^;{}]*?\b(\d+)px', 'text above 40 px as live type; at the time it would be a picture (add relief to the heading or keep it on purpose)', lambda m: px(m.group(1)) > 40)
rule('layout', 9999, r'letter-spacing\s*:\s*0?\.\d+em[^}]*text-transform\s*:\s*uppercase|text-transform\s*:\s*uppercase[^}]*letter-spacing\s*:\s*0?\.\d+em', 'letter-spaced all-caps eyebrow')
rule('layout', 9999, r'linear-gradient\([^)]*#(?:667eea|764ba2|6366f1|8b5cf6|a855f7|ec4899)', 'purple-pink template gradient')
rule('layout', 9999, r'(vaporwave|synthwave|outrun)', 'vaporwave is from the 2010s')
rule('content', 9999, r'(?:©|&copy;)\s*(?:20[12]\d)', 'footer date from another time')
rule('content', 9999, r'>[^<]*\b(App Store|Google Play|TikTok|Instagram|smartphone\w*|smartfon\w*|streaming\w*|hashtag\w*|GDPR|RODO|chatbot\w*|cryptocurrenc\w*|kryptowalut\w*)\b', 'word from another time', None)
rule('content', 2005, r'>[^<]*\b(podcast\w*|blog\w*|RSS|AJAX|YouTube)\b', 'too early for this word', None)
rule('content', 2000, r'>[^<]*\bGadu-Gadu\b', 'Gadu-Gadu started in 2000', None)
rule('technique', 1998, r'\.png\b', 'PNG hardly used yet', None)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('file'); p.add_argument('--year', type=int, required=True); p.add_argument('--mode', choices=['comfort', 'museum'], default='comfort'); a = p.parse_args()
    base = os.path.dirname(os.path.abspath(a.file)); src = open(a.file, encoding='utf-8').read(); srcs = [(os.path.basename(a.file), src)]
    for u in re.findall(r'<link[^>]+href="([^"]+\.css)"|<script[^>]+src="([^"]+)"', src):
        u = u[0] or u[1]; f = os.path.join(base, u)
        if '://' in u: print(f'[technique] external file: {u}'); continue
        if os.path.exists(f): srcs.append((u, open(f, encoding='utf-8').read()))
    n = 0
    for name, t in srcs:
        t = re.sub(r'data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+', 'data:', t); t = re.sub(r'/\*.*?\*/|<!--.*?-->', lambda m: '\n' * m.group().count('\n'), t, flags=re.S)
        if a.mode == 'comfort': t = strip_media(t)
        for cat, since, pattern_, kind, cond in R:
            if a.year >= since: continue
            tr = [m for m in pattern_.finditer(t) if not cond or cond(m)]
            if tr:
                n += len(tr); excerpt = re.sub(r'\s+', ' ', tr[0].group())[:70]; print(f'[{cat}] {name}: {kind} ({WHY[cat]}) x{len(tr)}  e.g. "{excerpt}"')
    everything = ' '.join(t for _, t in srcs); lines = len(re.findall(r'\b1px\b', everything)); ob = len(re.findall(r'\.(?:gif|jpe?g|png)|data:image', everything)); roz = [px(x) for x in re.findall(r'font(?:-size)?\s*:[^;{}]*?\b(\d+(?:\.\d+)?)px', strip_media(everything))]
    print(f'\nFindings: {n} | uses of 1px: {lines} | pictures: {ob} | median type size in CSS: {sorted(roz)[len(roz) // 2] if roz else "?"} px')
    if a.year < 2010 and lines < 12: print('Few 1 px lines. Relief of the time is made of edges, not blurred shadows: check buttons, frames and panels.')
    if a.year < 2005 and ob < 4: print('Few pictures. Pages before 2005 stood on GIFs and JPGs: add a background tile, icons, a heading, buttons.')
    if a.year < 2005 and not re.search(r'Crisp |Silkscreen', everything): print('No bitmap font: letters will be smoothed, and until 2004 they were not. Link assets/fonts/crisp.css and assets/js/crisp.js.')
    vecs = [m for m in re.findall(r'<svg.*?</svg>', src, re.S) if len(m) > 1500]
    if a.year < 2004 and vecs: print(f'Elaborate SVG drawings in the page: {len(vecs)}. Before 2004 these were bitmaps; run them through svg_to_gif.py or replace them with a prerender.')
    if roz and a.year < 2005 and sorted(roz)[len(roz) // 2] > 13: print('Type too large for this year. Body text was usually 10-13 px.')
if __name__ == '__main__': main()
