#!/usr/bin/env python3
"""Vector motif generator: Frutiger Metro (Vectordelia), UrBling (Urban Grunge), Frutiger Aero, Web 2.0.

From a terminal (one motif = one SVG file with a transparent background):
  python vectors.py list
  python vectors.py flourish -o f.svg --colors 9acd00 --seed 3
  python vectors.py ribbon   -o r.svg --colors ff6600 ffcc00 99cc00 00a8e0 --width 1200 --height 500

From Python (a composition): every function returns an SVG fragment to put inside <g transform="...">.
  import vectors as v;  svg = v.document(800, 600, v.rings(200, 300, 180, ['ff6600','fff']) + v.flourish(...))
"""
import argparse, math, random, sys

def H(k): k = str(k); return k if k.startswith(('#', 'url', 'none', 'rgb')) else '#' + k
def pt(P): return ' '.join('%.1f,%.1f' % p for p in P)
def smooth_path(P, closed=True):
    """Catmull-Rom -> Bezier: a smooth outline through points."""
    n = len(P); s = 'M%.1f %.1f' % P[0]
    for i in range(n if closed else n - 1):
        g = lambda j: P[j % n] if closed else P[max(0, min(n - 1, j))]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        s += 'C%.1f %.1f %.1f %.1f %.1f %.1f' % (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1])
    return s + ('Z' if closed else '')
def document(w, h, body, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'
def brush(P, W):
    """A line of varying width (P points, W widths) as a closed shape: the vector stroke of the time."""
    L, R = [], []
    for i, (x, y) in enumerate(P):
        x0, y0 = P[max(0, i - 1)]; x1, y1 = P[min(len(P) - 1, i + 1)]; d = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / d, (x1 - x0) / d; L.append((x + nx * W[i] / 2, y + ny * W[i] / 2)); R.append((x - nx * W[i] / 2, y - ny * W[i] / 2))
    return smooth_path(L + R[::-1])

# ---------- Frutiger Metro ----------
def _stem(x, y, cat, length, curl, gr, turns=1.35, straight=.42):
    """A shoot: a gentle arc that ends in an open spiral. cat in radians, curl = +1 / -1."""
    P, W = [], []; n = 72; a = cat; total = 0
    for i in range(n):
        t = i / (n - 1); P.append((x, y)); W.append(max(.8, gr * (1 - t) ** .75 + gr * .16)); u = max(0, (t - straight) / (1 - straight))
        step = length / n * (1.25 if u == 0 else 1.25 * (1 - .80 * u ** .8)); da = (.55 / n) if u == 0 else (.55 + turns * 2 * math.pi * 1.55 * u ** .55) / n / (1 - straight) * .62
        a += curl * da; x += math.cos(a) * step; y += math.sin(a) * step
    return P, W
def flourish(x=0, y=0, length=420, cat=-70, colors=('9acd00',), seed=1, branches=6, gr=15, dots=True):
    r = random.Random(seed); k = [H(c) for c in colors]; s = ''
    P, W = _stem(x, y, math.radians(cat), length * 1.12, 1, gr, 1.5, .5); W[0] = gr * .2; W[1] = gr * .75; trunk = f'<path d="{brush(P, W)}" fill="{k[0]}"/>'
    for i in range(branches):
        j = int(4 + i * 36 / max(1, branches)); bx, by = P[j]; a = math.atan2(P[j + 1][1] - by, P[j + 1][0] - bx); st = -1 if i % 2 == 0 else 1
        Q, V = _stem(bx, by, a + st * r.uniform(.25, .55), length * r.uniform(.42, .72) * (1 - i * .05), st, gr * .62, r.uniform(1.15, 1.6), r.uniform(.28, .45))
        s += f'<path d="{brush(Q, V)}" fill="{k[i % len(k)]}"/>'
        ex, ey = Q[-1]
        if dots: s += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{gr * .42:.1f}" fill="{k[i % len(k)]}"/>'
        if i % 2: # leaf
            m = Q[16]; an = math.atan2(Q[17][1] - m[1], Q[17][0] - m[0]) - st * 1.0; L = length * .13
            tip = (m[0] + math.cos(an) * L, m[1] + math.sin(an) * L); c1 = (m[0] + math.cos(an - .6) * L * .6, m[1] + math.sin(an - .6) * L * .6); c2 = (m[0] + math.cos(an + .6) * L * .6, m[1] + math.sin(an + .6) * L * .6)
            s += f'<path d="M{m[0]:.1f} {m[1]:.1f}Q{c1[0]:.1f} {c1[1]:.1f} {tip[0]:.1f} {tip[1]:.1f}Q{c2[0]:.1f} {c2[1]:.1f} {m[0]:.1f} {m[1]:.1f}Z" fill="{k[(i + 1) % len(k)]}"/>'
    return s + trunk
def ribbon(width=1200, height=500, colors=('ff6600', 'ffcc00', '99cc00', '00a8e0'), seed=1, gr=26, gap=0.0, taper=True):
    """Parallel bands flowing through the frame. taper=True: the bundle narrows and widens like on covers from 2006."""
    r = random.Random(seed); n = len(colors); A = [r.uniform(.12, .3) * height for _ in range(3)]; F = [r.uniform(0, 6.28) for _ in range(3)]
    def os(x): t = x / width; return height * .5 + A[0] * math.sin(t * 5.2 + F[0]) + A[1] * .6 * math.sin(t * 8.4 + F[1])
    X = [-60 + i * (width + 120) / 40 for i in range(41)]; s = ''
    for i, c in enumerate(colors):
        g, d = [], []
        for x in X:
            z = (.55 + .75 * (0.5 + .5 * math.sin(x / width * 4.4 + F[2]))) if taper else 1; b = (i - n / 2) * gr * z * (1 + gap); y = os(x) + b
            g.append((x, y)); d.append((x, y + gr * z + .4))
        s += f'<path d="{smooth_path(g, False)}L{smooth_path(d[::-1], False)[1:]}Z" fill="{H(c)}"/>'
    return s
def rings(x=200, y=200, r=180, colors=('ff6600', 'ffffff', 'ffcc00', 'ffffff'), n=8, uneven=True):
    R = [r * (1 - i / n) for i in range(n)]
    if uneven: R = [r * (1 - (i / n) ** (1.0 if i % 2 else .86)) if i else r for i in range(n)]
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{max(2, q):.1f}" fill="{H(colors[i % len(colors)])}"/>' for i, q in enumerate(R))
def speaker(x=200, y=200, r=160, dark='1a1a1a', light='f2f2f2', accent='ff6600'):
    o = ''.join(f'<circle cx="{x + math.cos(a) * r * .9:.1f}" cy="{y + math.sin(a) * r * .9:.1f}" r="{r * .035:.1f}" fill="{H(light)}"/>' for a in [i * math.pi / 4 + .39 for i in range(8)])
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r * q:.1f}" fill="{H(c)}"/>' for q, c in ((1, dark), (.8, light), (.74, dark), (.66, accent), (.62, dark), (.42, light), (.38, dark))) + f'<path d="M{x - r * .24:.1f} {y - r * .12:.1f}A{r * .27:.1f} {r * .27:.1f} 0 0 1 {x + r * .1:.1f} {y - r * .25:.1f}" stroke="{H(light)}" stroke-width="{r * .04:.1f}" fill="none" stroke-linecap="round"/>' + o
def splat(x=200, y=200, r=120, color='ff0066', seed=1, arms=13, drips=0):
    q = random.Random(seed); P = []; s = ''; n = arms
    for i in range(n):
        a = i / n * 2 * math.pi + q.uniform(-.1, .1); L = r * q.choice([1, 1.15, 1.35, 1.75]); w = q.uniform(.045, .085) * (r / L) * 1.5; d = 2 * math.pi / n
        P += [(a - d * .42, r * q.uniform(.6, .72)), (a - w * 1.1, r * .84), (a - w * .8, L * .93), (a - w * .4, L), (a + w * .4, L), (a + w * .8, L * .93), (a + w * 1.1, r * .84)]
        if L > r * 1.2 and q.random() < .8: D = L * q.uniform(1.12, 1.35); s += f'<circle cx="{x + math.cos(a) * D:.1f}" cy="{y + math.sin(a) * D:.1f}" r="{r * q.uniform(.03, .08):.1f}" fill="{H(color)}"/>'
    s = f'<path d="{smooth_path([(x + math.cos(a) * R, y + math.sin(a) * R) for a, R in P])}" fill="{H(color)}"/>' + s
    for i in range(drips):
        X = x + q.uniform(-.6, .6) * r; g = q.uniform(.035, .07) * r; L = q.uniform(.7, 1.9) * r; Y = y + r * .3
        s += f'<path d="M{X - g * 1.9:.1f} {Y:.1f}Q{X - g:.1f} {Y + r * .35:.1f} {X - g:.1f} {Y + L * .7:.1f}L{X - g:.1f} {Y + L:.1f}A{g * 1.0:.1f} {g * 1.25:.1f} 0 0 0 {X + g:.1f} {Y + L:.1f}L{X + g:.1f} {Y + L * .7:.1f}Q{X + g:.1f} {Y + r * .35:.1f} {X + g * 1.9:.1f} {Y:.1f}Z" fill="{H(color)}"/>'
    return s
def halftone(x=0, y=0, w=400, h=300, color='000', pitch_=10, direction='bottom', maxr=.72):
    """Halftone: dots growing towards 'bottom' | 'top' | 'right' | 'left' | 'center'."""
    s = ''; i = 0; yy = 0
    while yy <= h:
        xx = (pitch_ / 2 if i % 2 else 0)
        while xx <= w:
            t = dict(bottom=yy / h, top=1 - yy / h, right=xx / w, left=1 - xx / w, center=1 - min(1, math.hypot(xx / w - .5, yy / h - .5) * 2))[direction]
            r = pitch_ * maxr * t
            if r > .35: s += f'<circle cx="{x + xx:.1f}" cy="{y + yy:.1f}" r="{r:.1f}"/>'
            xx += pitch_
        yy += pitch_ * .866; i += 1
    return f'<g fill="{H(color)}">{s}</g>'
def rays(x=300, y=300, r=700, color='ffffff', n=18, bevel_px=0.0):
    return f'<g fill="{H(color)}">' + ''.join(f'<path d="M{x} {y}L{x + math.cos(a) * r:.1f} {y + math.sin(a) * r:.1f}L{x + math.cos(a + math.pi / n) * r:.1f} {y + math.sin(a + math.pi / n) * r:.1f}Z"/>' for a in [i * 2 * math.pi / n + bevel_px for i in range(n)]) + '</g>'

# ---------- UrBling ----------
def skyline(width=1200, height=260, color='0c0a09', seed=1, poles=True, sizes=None):
    """City silhouette with an aerial, a water tank, street lamps and power lines."""
    q = random.Random(seed); s = ''; x = -10; o = ''
    while x < width:
        w = q.choice([34, 46, 58, 74, 96]); h = q.uniform(.22, .72) * height * (1.25 if q.random() < .18 else 1); t = height - h; s += f'M{x:.0f} {height}V{t:.0f}H{x + w:.0f}V{height}Z'; z = q.random()
        if z < .22: s += f'M{x + w * .5 - 1:.1f} {t:.0f}V{t - 34:.0f}H{x + w * .5 + 1:.1f}V{t:.0f}ZM{x + w * .5 - 7:.1f} {t - 22:.0f}H{x + w * .5 + 7:.1f}V{t - 20:.0f}H{x + w * .5 - 7:.1f}Z'
        elif z < .4: c = x + w * .5; s += f'M{c - 10:.1f} {t - 10:.0f}V{t - 24:.0f}L{c:.1f} {t - 33:.0f}L{c + 10:.1f} {t - 24:.0f}V{t - 10:.0f}ZM{c - 8:.1f} {t - 11:.0f}L{c - 10:.1f} {t:.0f}H{c - 8:.1f}L{c - 6:.1f} {t - 11:.0f}ZM{c + 6:.1f} {t - 11:.0f}L{c + 8:.1f} {t:.0f}H{c + 10:.1f}L{c + 8:.1f} {t - 11:.0f}Z'
        elif z < .62: s += f'M{x + 5:.0f} {t:.0f}V{t - 9:.0f}H{x + w * .45:.0f}V{t:.0f}Z'
        if sizes:
            for wy in range(int(t) + 8, height - 10, 9):
                for wx in range(int(x) + 6, int(x + w) - 6, 7):
                    if q.random() < .16: o += f'<rect x="{wx}" y="{wy}" width="3" height="4"/>'
        x += w + q.choice([-6, 0, 0, 5])
    s = f'<path d="{s}" fill="{H(color)}"/>' + (f'<g fill="{H(sizes)}">{o}</g>' if sizes else '')
    if poles:
        k = f'stroke="{H(color)}" fill="none" stroke-linecap="square"'; X = [width * f for f in (.06, .36, .7, 1.04)]; top = -height * .28; pop = None
        for i, a in enumerate(X):
            sk = 1 - abs(i - 1) * .1; g = top + (1 - sk) * 40
            s += f'<path d="M{a} {height}V{g:.0f}" {k} stroke-width="7"/><path d="M{a - 46 * sk:.0f} {g + 14:.0f}H{a + 46 * sk:.0f}M{a - 34 * sk:.0f} {g + 36:.0f}H{a + 34 * sk:.0f}" {k} stroke-width="5"/><path d="M{a - 26:.0f} {g + 14:.0f}L{a} {g + 30:.0f}L{a + 26:.0f} {g + 14:.0f}" {k} stroke-width="2.5"/>'
            iz = [(a - 42 * sk, g + 8), (a + 42 * sk, g + 8), (a - 30 * sk, g + 30), (a + 30 * sk, g + 30)]
            s += ''.join(f'<path d="M{u:.0f} {v:.0f}v6" {k} stroke-width="4"/>' for u, v in iz)
            if pop: s += ''.join(f'<path d="M{p[0]:.0f} {p[1]:.0f}Q{(p[0] + c[0]) / 2:.0f} {(p[1] + c[1]) / 2 + 62:.0f} {c[0]:.0f} {c[1]:.0f}" {k} stroke-width="1.6"/>' for p, c in zip(pop, iz))
            pop = iz
        for a in (width * .21, width * .55, width * .86):
            g = height * .05; s += f'<path d="M{a:.0f} {height}V{g + 26:.0f}Q{a:.0f} {g:.0f} {a + 30:.0f} {g:.0f}H{a + 46:.0f}" {k} stroke-width="5"/><path d="M{a + 40:.0f} {g - 5:.0f}h26l4 9h-34z" fill="{H(color)}"/>'
    return s
def wings(x=400, y=200, w=360, colors=('d8d4cc', '8d877e', '17130f'), rows=3, n=9):
    """A pair of heraldic wings: rows of feathers with an outline and light on the edge."""
    lit, mid, shd = map(H, colors); s = ''
    for r in range(rows):
        m = n - r * 2
        for i in reversed(range(m)):
            t = i / max(1, m - 1); a = math.radians(-34 + 92 * t ** 1.15 + r * 3); L = w * (.62 - r * .135) * (1 - .52 * t); bx = w * (.075 + .30 * (1 - t) ** 1.2) - r * 5; by = -w * (.20 * (1 - t)) + w * .10 * t + r * w * .045
            g = w * .052 * (1 - r * .1); ex, ey = bx + math.cos(a) * L, by + math.sin(a) * L; nx, ny = -math.sin(a) * g, math.cos(a) * g
            u = lambda f: (bx + math.cos(a) * L * f, by + math.sin(a) * L * f); c = u(.72)
            d = f'M{bx - nx:.1f} {by - ny:.1f}L{c[0] - nx * 1.25:.1f} {c[1] - ny * 1.25:.1f}Q{ex - nx * .9:.1f} {ey - ny * .9:.1f} {ex + math.cos(a) * g:.1f} {ey + math.sin(a) * g:.1f}Q{c[0] + nx * 2.0:.1f} {c[1] + ny * 2.0:.1f} {bx + nx:.1f} {by + ny:.1f}Z'
            s += f'<path d="{d}" fill="{mid if (i + r) % 2 else lit}" stroke="{shd}" stroke-width="{w * .009:.1f}" stroke-linejoin="round"/><path d="M{bx:.1f} {by:.1f}L{u(.86)[0]:.1f} {u(.86)[1]:.1f}" stroke="{shd}" stroke-width="{w * .004:.1f}" opacity=".55"/>'
    s += f'<path d="M0 {w * .02:.1f}C{w * .06:.1f} {-w * .10:.1f} {w * .16:.1f} {-w * .30:.1f} {w * .47:.1f} {-w * .235:.1f}C{w * .36:.1f} {-w * .17:.1f} {w * .27:.1f} {-w * .02:.1f} {w * .17:.1f} {w * .20:.1f}Q{w * .08:.1f} {w * .27:.1f} 0 {w * .24:.1f}Z" fill="{lit}" stroke="{shd}" stroke-width="{w * .011:.1f}"/>'
    return f'<g transform="translate({x} {y})"><g>{s}</g><g transform="scale(-1 1)">{s}</g></g>'
def shield(x=400, y=200, w=150, colors=('8c1a10', 'd8a018', '17130f')):
    a, b, c = map(H, colors); h = w * 1.22
    p = lambda k: f'M{-w / 2 * k:.1f} {-h / 2 * k:.1f}Q{-w * .25 * k:.1f} {-h * .42 * k:.1f} 0 {-h * .54 * k:.1f}Q{w * .25 * k:.1f} {-h * .42 * k:.1f} {w / 2 * k:.1f} {-h / 2 * k:.1f}Q{w * .60 * k:.1f} {h * .12 * k:.1f} 0 {h / 2 * k:.1f}Q{-w * .60 * k:.1f} {h * .12 * k:.1f} {-w / 2 * k:.1f} {-h / 2 * k:.1f}Z'
    return f'<g transform="translate({x} {y})"><path d="{p(1.10)}" fill="{c}"/><path d="{p(1.03)}" fill="{b}"/><path d="{p(.94)}" fill="{c}"/><path d="{p(.90)}" fill="{a}"/><path d="{p(.90)}" fill="#fff" opacity=".13" clip-path="inset(0 50% 0 0)"/></g>'
def tribal(x=0, y=0, w=420, color='0c0a09', seed=1, n=7):
    """Flames / tribal: narrow pointed blades with a hook, growing to the right from one axis."""
    q = random.Random(seed); s = ''
    def blade(x0, y0, cat, L, curl, g):
        P, W = [], []; a = cat; X, Y = x0, y0; m = 26
        for i in range(m):
            t = i / (m - 1); P.append((X, Y)); W.append(max(.15, g * (1 - t) ** 1.05 * (.8 + .75 * math.sin(math.pi * min(1, t * 1.7)))))
            a += curl * (-.80 + 3.1 * t ** 1.6) / m; X += math.cos(a) * L / m; Y += math.sin(a) * L / m
        return f'<path d="{brush(P, W)}"/>', P
    for i in range(n):
        t = i / max(1, n - 1) - .5; u = -1 if t < 0 else 1; L = w * (.98 - 1.05 * abs(t)) * q.uniform(.88, 1.05)
        d, P = blade(-w * .02, t * w * .30, t * 1.15, L, u, w * .062); s += d
        h = P[9]; k = math.atan2(P[10][1] - h[1], P[10][0] - h[0]); d, _ = blade(h[0], h[1], k + u * .35, L * .46, u, w * .040); s += d
    return f'<g transform="translate({x} {y})" fill="{H(color)}">{s}</g>'
GRUNGE = ('<filter id="grunge" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="5" seed="7"/>'
          '<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -26 17.2"/><feComposite in="SourceGraphic" operator="in"/></filter>')   # filter="url(#grunge)": a worn stamp

# ---------- Frutiger Aero / Web 2.0 ----------
def bubbles(width=800, height=500, n=22, seed=1, color='ffffff', idp='b'):
    q = random.Random(seed); s = f'<defs><radialGradient id="{idp}r" cx=".5" cy=".5" r=".5"><stop offset=".62" stop-color="{H(color)}" stop-opacity="0"/><stop offset=".9" stop-color="{H(color)}" stop-opacity=".28"/><stop offset=".975" stop-color="{H(color)}" stop-opacity=".78"/><stop offset="1" stop-color="{H(color)}" stop-opacity="0"/></radialGradient><linearGradient id="{idp}g" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".92"/><stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient></defs>'
    for _ in range(n):
        r = 5 + 44 * q.random() ** 2.6; x, y = q.uniform(0, width), q.uniform(0, height)
        s += f'<g transform="translate({x:.0f} {y:.0f}) scale({r:.2f})"><circle r="1" fill="url(#{idp}r)"/><path d="M-.74 -.22C-.66 -.8 .1 -.98 .5 -.68C.1 -.74 -.42 -.62 -.74 -.22Z" fill="url(#{idp}g)"/><ellipse cx=".48" cy=".62" rx=".2" ry=".09" transform="rotate(-38 .48 .62)" fill="#fff" opacity=".6"/></g>'
    return s
def bokeh(width=800, height=500, n=26, seed=1, colors=('ffffff', 'c8ff8c', '8ce6ff'), idp='k'):
    q = random.Random(seed); s = '<defs>' + ''.join(f'<radialGradient id="{idp}{i}"><stop offset="0" stop-color="{H(c)}" stop-opacity=".32"/><stop offset=".84" stop-color="{H(c)}" stop-opacity=".46"/><stop offset=".93" stop-color="{H(c)}" stop-opacity=".62"/><stop offset="1" stop-color="{H(c)}" stop-opacity="0"/></radialGradient>' for i, c in enumerate(colors)) + '</defs>'
    return s + ''.join(f'<circle cx="{q.uniform(0, width):.0f}" cy="{q.gauss(height * .5, height * .22):.0f}" r="{q.choice([9, 14, 22, 34, 52]):d}" fill="url(#{idp}{q.randrange(len(colors))})" opacity="{q.uniform(.25, .9):.2f}"/>' for _ in range(n))
def aurora(width=1280, height=800, colors=('0b2b2c', '2f7964', '56a47c', 'c4ebc1'), seed=1, n=9):
    """Wallpaper of soft vertical streaks of light. Colours: background, two middle ones, the lightest."""
    q = random.Random(seed); k = [H(c) for c in colors]
    s = f'<defs><linearGradient id="zt" x2=".25" y2="1"><stop stop-color="{k[0]}"/><stop offset=".55" stop-color="{k[1]}"/><stop offset="1" stop-color="{k[2]}"/></linearGradient><linearGradient id="zs" x2="0" y2="1"><stop stop-color="{k[3]}" stop-opacity="0"/><stop offset=".6" stop-color="{k[3]}" stop-opacity=".42"/><stop offset="1" stop-color="{k[3]}" stop-opacity=".9"/></linearGradient><radialGradient id="zd" cx=".55" cy="1.02" r=".75"><stop stop-color="#fff" stop-opacity=".75"/><stop offset=".35" stop-color="{k[3]}" stop-opacity=".45"/><stop offset="1" stop-color="{k[3]}" stop-opacity="0"/></radialGradient><filter id="zb" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{width * .012:.0f} {width * .004:.0f}"/></filter></defs><rect width="{width}" height="{height}" fill="url(#zt)"/><g filter="url(#zb)">'
    for i in range(n):
        x = q.uniform(-.1, 1.05) * width; w = q.uniform(.04, .16) * width; d = q.uniform(.10, .24) * width
        s += f'<path d="M{x + d:.0f} {-40}C{x + d * .7:.0f} {height * .4:.0f} {x + d * .2:.0f} {height * .7:.0f} {x:.0f} {height + 40}H{x + w:.0f}C{x + w * .9 + d * .3:.0f} {height * .7:.0f} {x + w * .7 + d * .9:.0f} {height * .4:.0f} {x + d + w * .28:.0f} {-40}Z" fill="url(#zs)" opacity="{q.uniform(.25, .75):.2f}"/>'
    return s + f'</g><rect width="{width}" height="{height}" fill="url(#zd)"/>'
def meadow(width=1280, height=800, seed=1, sky=('1e6fd0', 'bfe4fb'), grass=('d4f05a', '6fb81e', '1f6a10')):
    """Sky with clouds, two gentle hills and blades of grass in the foreground."""
    q = random.Random(seed); n1, n2 = map(H, sky); t1, t2, t3 = map(H, grass); hz = height * .62
    s = f'<defs><linearGradient id="ln" x2="0" y2="1"><stop stop-color="{n1}"/><stop offset=".8" stop-color="{n2}"/></linearGradient><linearGradient id="lt" x2="0" y2="1"><stop stop-color="{t1}"/><stop offset=".3" stop-color="{t2}"/><stop offset="1" stop-color="{t3}"/></linearGradient><linearGradient id="lu" x2="0" y2="1"><stop stop-color="{t1}" stop-opacity=".9"/><stop offset=".6" stop-color="{t2}"/></linearGradient><filter id="lc" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0034 .0085" numOctaves="6" seed="{seed + 11}"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  3.4 0 0 0 -1.62"/></filter><linearGradient id="lm" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".75"/><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="lk"><rect width="{width}" height="{hz:.0f}" fill="url(#lm)"/></mask></defs>'
    s += f'<rect width="{width}" height="{height}" fill="url(#ln)"/><g mask="url(#lk)"><rect width="{width}" height="{hz:.0f}" filter="url(#lc)"/></g><path d="M0 {hz:.0f}C{width * .3:.0f} {hz - height * .1:.0f} {width * .55:.0f} {hz + height * .02:.0f} {width} {hz - height * .045:.0f}V{height}H0Z" fill="url(#lu)"/><path d="M0 {hz + height * .13:.0f}C{width * .35:.0f} {hz + height * .12:.0f} {width * .6:.0f} {hz - height * .03:.0f} {width} {hz + height * .07:.0f}V{height}H0Z" fill="url(#lt)"/>'
    for i in range(int(width / 4)):
        x = q.uniform(-10, width + 10); L = q.uniform(.05, .2) * height * q.uniform(.5, 1); d = q.uniform(-.5, .5) * L; g = q.uniform(1.5, 4)
        s += f'<path d="M{x:.0f} {height + 4}Q{x + d * .2:.0f} {height - L * .6:.0f} {x + d:.0f} {height - L:.0f}Q{x + d * .2 + g:.0f} {height - L * .55:.0f} {x + g * 1.6:.0f} {height + 4}Z" fill="{q.choice([t1, t2, t2, t3])}" opacity="{q.uniform(.65, 1):.2f}"/>'
    return s
def starburst(x=70, y=70, r=64, colors=('ff8a00', 'ffd23c'), n=22, text='', caption=''):
    """Web 2.0 starburst / violator: text turned by -12 degrees."""
    P = [(x + math.cos(i * math.pi / n) * (r if i % 2 == 0 else r * .87), y + math.sin(i * math.pi / n) * (r if i % 2 == 0 else r * .87)) for i in range(2 * n)]; a, b = map(H, colors)
    s = f'<defs><linearGradient id="gw" x2="0" y2="1"><stop stop-color="{b}"/><stop offset="1" stop-color="{a}"/></linearGradient></defs><polygon points="{pt([(p[0] + 1.5, p[1] + 2.5) for p in P])}" fill="#000" opacity=".28"/><polygon points="{pt(P)}" fill="url(#gw)" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/><path d="M{x - r * .8:.1f} {y - r * .08:.1f}A{r * .8:.1f} {r * .8:.1f} 0 0 1 {x + r * .8:.1f} {y - r * .08:.1f}Q{x} {y + r * .16:.1f} {x - r * .8:.1f} {y - r * .08:.1f}Z" fill="#fff" opacity=".3"/>'
    f = 'font-family="Trebuchet MS,Fira Sans,sans-serif" font-weight="700" text-anchor="middle" fill="#fff"'
    if text: s += f'<g transform="rotate(-12 {x} {y})"><text x="{x}" y="{y + r * (.13 if not caption else .06):.1f}" font-size="{min(r * .52, r * 2.35 / max(1, len(text))):.1f}" {f}>{text}</text>' + (f'<text x="{x}" y="{y + r * .36:.1f}" font-size="{r * .21:.1f}" {f}>{caption}</text>' if caption else '') + '</g>'
    return s

MOTIFS = dict(flourish=lambda a: flourish(a.width * .3, a.height * .95, a.height * .8, -80, a.colors or ['9acd00'], a.seed), ribbon=lambda a: ribbon(a.width, a.height, a.colors or ['ff6600', 'ffcc00', '99cc00', '00a8e0'], a.seed),
    rings=lambda a: rings(a.width / 2, a.height / 2, min(a.width, a.height) * .48, a.colors or ['ff6600', 'ffffff', 'ffcc00', 'ffffff']), speaker=lambda a: speaker(a.width / 2, a.height / 2, min(a.width, a.height) * .46),
    splat=lambda a: splat(a.width / 2, a.height * .42, min(a.width, a.height) * .24, (a.colors or ['ff0066'])[0], a.seed, drips=3), halftone=lambda a: halftone(0, 0, a.width, a.height, (a.colors or ['000000'])[0]),
    rays=lambda a: rays(a.width / 2, a.height / 2, a.width, (a.colors or ['ffcc00'])[0]), skyline=lambda a: f'<g transform="translate(0 {a.height * .4:.0f})">{skyline(a.width, int(a.height * .6), (a.colors or ["0c0a09"])[0], a.seed)}</g>',
    wings=lambda a: wings(a.width / 2, a.height * .5, a.width * .5, *([a.colors] if a.colors else [])), shield=lambda a: shield(a.width / 2, a.height / 2, a.height * .6, *([a.colors] if a.colors else [])), tribal=lambda a: tribal(10, a.height / 2, a.width * .9, (a.colors or ['0c0a09'])[0], a.seed),
    bubbles=lambda a: bubbles(a.width, a.height, seed=a.seed), bokeh=lambda a: bokeh(a.width, a.height, seed=a.seed), aurora=lambda a: aurora(a.width, a.height, *([a.colors] if a.colors else []), seed=a.seed), meadow=lambda a: meadow(a.width, a.height, a.seed),
    starburst=lambda a: starburst(a.width / 2, a.height / 2, min(a.width, a.height) * .45, *([a.colors] if a.colors else []), text=a.text))

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('motif'); p.add_argument('-o', '--out', default='motyw.svg'); p.add_argument('--colors', nargs='*')
    p.add_argument('--width', type=int, default=800); p.add_argument('--height', type=int, default=500); p.add_argument('--seed', type=int, default=1); p.add_argument('--text', default='')
    a = p.parse_args()
    if a.motif == 'list': print(' '.join(MOTIFS)); sys.exit()
    if a.motif not in MOTIFS: sys.exit('Unknown motif. Available: ' + ' '.join(MOTIFS))
    s = document(a.width, a.height, MOTIFS[a.motif](a)); open(a.out, 'w').write(s); print(a.out, len(s) // 1024, 'KB')
