#!/usr/bin/env python3
"""Two model compositions built with vectors.py: Frutiger Metro and UrBling. They show the order of layers.
Run: python posters.py [folder]   ->  metro.svg, urbling.svg (600x850)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
import vectors as w
CDN = 'https://cdn.jsdelivr.net/npm/@fontsource/%s/files/%s-%s-400-normal.woff2'
def webfonts(*n): return '<style>' + ''.join(f'@font-face{{font-family:"{r}";src:url({CDN % (s, s, sub)});unicode-range:{u}}}' for r, s in n for sub, u in (('latin', 'U+0000-00FF,U+2013-2014'), ('latin-ext', 'U+0100-02BA'))) + '</style>'

def metro():
    # background (gradient) -> rays -> rings -> ribbon -> flourishes -> black silhouettes -> text on a solid field
    d = webfonts(('Varela Round', 'varela-round')) + '<linearGradient id="mt" x2="0" y2="1"><stop stop-color="#fffbe0"/><stop offset=".55" stop-color="#d9f07a"/><stop offset="1" stop-color="#8fcf1a"/></linearGradient>'
    s = '<rect width="600" height="850" fill="url(#mt)"/><g opacity=".45">' + w.rays(410, 330, 900, 'ffffff', 20, .08) + '</g>'
    s += w.rings(410, 330, 215, ['ff6a00', 'ffffff', 'ffb400', 'ffffff'], 10) + w.rings(120, 500, 92, ['00a3e0', 'ffffff', '00a3e0', 'ffffff'], 6) + w.rings(545, 560, 60, ['e6007e', 'ffffff', 'e6007e'], 5)
    s += f'<g transform="translate(0 345) rotate(-7 300 250)">{w.ribbon(640, 420, ["e6007e", "ff6a00", "ffcc00", "ffffff", "00a3e0"], 6, 30)}</g>'
    s += w.flourish(520, 640, 330, -98, ['5a9a00', '2f6b00'], 3, 7, 13) + w.flourish(40, 660, 250, -72, ['e6007e', 'ff6a00'], 8, 6, 10)
    s += w.splat(300, 640, 78, '141414', 5, 15) + f'<g transform="translate(0 610)">{w.skyline(600, 240, "141414", 4, poles=False)}</g>' + w.speaker(410, 330, 118, '141414', 'ffffff', 'ff6a00')
    for x, y, k in ((90, 300, 1), (150, 262, .8), (215, 300, .62), (60, 235, .5)): s += f'<path transform="translate({x} {y}) scale({k})" d="M0 0C-14-20-40-24-58-10C-40-14-22-6-10 10C-6 16 6 16 10 10C22-6 44-12 62-4C46-22 16-20 0 0Z" fill="#141414"/>'
    t = 'font-family="VAG Rounded,Varela Round,Arial Rounded MT Bold,sans-serif"'
    s += f'<text x="36" y="104" {t} font-size="80" fill="#141414" letter-spacing="-4">summer on</text><text x="36" y="178" {t} font-size="80" fill="#e6007e" letter-spacing="-4">the roof</text>'
    s += f'<rect y="768" width="600" height="82" fill="#141414"/><text x="36" y="802" {t} font-size="23" fill="#fff">July 12-14, 2007, Old Brewery</text><text x="36" y="830" {t} font-size="17" fill="#ffcc00">three stages, three nights</text>'
    return w.document(600, 850, s, d)

def urbling():
    # dirty concrete -> sun -> city and wires -> tribal -> wings + shield -> blackletter -> drips -> wear over everything
    d = webfonts(('Pirata One', 'pirata-one'), ('Black Ops One', 'black-ops-one')) + '<radialGradient id="ut" cx=".5" cy=".4" r=".85"><stop stop-color="#f0c46a"/><stop offset=".45" stop-color="#c8701e"/><stop offset="1" stop-color="#3a140a"/></radialGradient><filter id="brud" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .018" numOctaves="6" seed="4"/><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .03  0 0 0 0 .01  1.9 1.2 0 0 -1.28"/></filter><linearGradient id="chr" x2="0" y2="1"><stop stop-color="#fffdf4"/><stop offset=".46" stop-color="#b9b2a4"/><stop offset=".5" stop-color="#4c463d"/><stop offset=".62" stop-color="#d8d0be"/><stop offset="1" stop-color="#fff8e4"/></linearGradient>' + w.GRUNGE
    s = '<rect width="600" height="850" fill="url(#ut)"/><g opacity=".30">' + w.rays(300, 345, 900, '3a140a', 22) + '</g><rect width="600" height="850" filter="url(#brud)"/>'
    s += w.halftone(0, 470, 600, 380, '1a0c06', 9, 'bottom', .62) + f'<g transform="translate(0 500)">{w.skyline(600, 350, "120806", 7)}</g>'
    s += f'<g opacity=".95">{w.tribal(300, 350, 300, "120806", 2)}<g transform="translate(600 0) scale(-1 1)">{w.tribal(300, 350, 300, "120806", 2)}</g></g>'
    s += w.wings(300, 330, 300, ['e4dccb', '9b8f7c', '120806']) + w.shield(300, 345, 168, ['7c1408', 'd89a18', '120806'])
    s += '<text x="300" y="372" text-anchor="middle" font-family="Black Ops One,Stencil,Impact" font-size="74" fill="url(#chr)" stroke="#120806" stroke-width="2">43</text><text x="300" y="300" text-anchor="middle" font-family="Black Ops One,Stencil,Impact" font-size="17" fill="#e4dccb">ZONE</text>'
    g = 'text-anchor="middle" font-family="Pirata One,Old English Text MT,serif" font-size="104"'
    s += f'<g><text x="300" y="150" {g} fill="none" stroke="#120806" stroke-width="16" stroke-linejoin="round">Concrete Cup</text><text x="300" y="150" {g} fill="none" stroke="#d89a18" stroke-width="7" stroke-linejoin="round">Concrete Cup</text><text x="300" y="150" {g} fill="url(#chr)" stroke="#120806" stroke-width="2">Concrete Cup</text></g>'
    s += w.splat(470, 560, 60, '7c1408', 9, 12, 4) + w.splat(110, 590, 40, 'd89a18', 3, 11, 3)
    s += '<rect x="0" y="742" width="600" height="108" fill="#120806"/><g filter="url(#grunge)"><text x="300" y="788" text-anchor="middle" font-family="Black Ops One,Stencil,Impact" font-size="33" fill="#f0c46a">3X3 STREET BASKETBALL</text></g><text x="300" y="822" text-anchor="middle" font-family="Arial Narrow,Liberation Sans Narrow,Arial" font-weight="700" font-size="19" fill="#e4dccb" letter-spacing=".5">STATION COURT / MAY 22, 2004 / ENTRY FEE $5</text>'
    return w.document(600, 850, s, d)

if __name__ == '__main__':
    k = sys.argv[1] if len(sys.argv) > 1 else '.'
    for n, f in (('metro', metro), ('urbling', urbling)): open(os.path.join(k, n + '.svg'), 'w').write(f()); print(n + '.svg')
