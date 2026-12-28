# Icons, textures, fonts

## Icons

Emoji and thin line icons give the date away at once. Draw your own in SVG or in pixels.

| Years | Style | Sizes | Light and shadow |
|---|---|---|---|
| 1995-2000 | pixels, 16 or 256 colours, black outline, seen at an angle | 16, 32 | light edge at the upper left, no soft shadow |
| 2001-2005 | saturated gradients, rounded solids, an outline in a dark shade of the solid's colour, not in black | 16, 32, 48 | light from the upper left; shadow black 75%, angle 135, distance 2, size 2 |
| 2006-2010 | realism, less saturation, glass, metal, paper | 16, 24, 32, 48, 256 | shadow 22-50%, angle 120-130, distance 3 and size 7 at 256 px, distance 1 and size 2 at 32 px |

Common rules:
- Up to 16 px draw straight on and simplify. Larger objects in perspective, seen from slightly above. Toolbar icons always straight on.
- Up to 24 px, no shadow.
- Do not shrink a large icon to 16 px; draw the small one separately.
- An overlay (an arrow, a plus) takes about a quarter of the icon, in the lower right corner for an annotation.
- Metaphors of the time: floppy disk, envelope, printer, folder, CD, magnifier, key, padlock, globe, CRT monitor, telephone with a handset.

The surest way to a 3D icon is `prerender.py` at the final size (32 and 48 px separately, 16 px in pixels). A recipe for a solid from 2001 in SVG: a shape with a radial gradient (`cx=.35 cy=.25`: light → full colour → dark), a 1 px outline in a colour half as bright, a white highlight of 40-60% on the upper edge, a shadow 2 px down and to the right.

## Textures

`scripts/textures.py` makes seamless tiles. What to choose:

| Pattern | For what |
|---|---|
| paper, canvas, sand | background under content, game sites, notebooks |
| wood | a narrow navigation strip, shelves, desks, radios |
| stars, water, clouds | homepages; text always on a separate field |
| metal, carbon, treadplate | cases, UrBling, tuning, tools |
| marble | company sites from 1998 |
| concrete | UrBling |
| scanlines, diagonal | panels 2000-2005, Web 2.0 headers |
| checker | slider track, selection, half-shade in the 16-colour manner |

- Size 64-200 px, 16-64 colours. `--dither` for years up to 1999.
- Change `--seed` until the repeat stops catching the eye, or leave it visible on a hobbyist's page.
- The contrast of a tile under text should be low. When in doubt, put the text on a field.
- A photo: scale it to the final size, sharpen, save as JPG at 55-65, 1 px border. Do not scale it in CSS.

## Fonts

Up to 2004 start the stack with a bitmap font (`Crisp ...`, described in `pixels-and-prerenders.md`) and leave the ordinary typeface as a fallback. From 2005 on use system typefaces. They are on Windows and macOS computers; Linux and Android need a substitute, so always give a stack.

| Role | Stack |
|---|---|
| page text | `Verdana, "DejaVu Sans", Geneva, sans-serif` |
| page text, tighter | `Arial, "Liberation Sans", Helvetica, sans-serif` |
| default of the 90s | `"Times New Roman", "Liberation Serif", Times, serif` |
| windows until 2005 | `Tahoma, "DejaVu Sans Condensed", Verdana, sans-serif` |
| window titles, Web 2.0 | `"Trebuchet MS", "Fira Sans", sans-serif` |
| windows 2006+ | `"Segoe UI", "Open Sans", "Noto Sans", sans-serif` |
| hobbyist | `"Comic Sans MS", "Comic Neue", cursive` |
| hacker, console | `"Courier New", "Liberation Mono", monospace` |
| pixels | `"Silkscreen PL"` from `assets/fonts` |

**Silkscreen PL** is Silkscreen (Jason Kottke, OFL licence) with Polish letters added. Use it at 8, 16, 24 px; at other sizes it blurs. For displays, 88x31 buttons, captions in skins and on pages from 2000-2004.

Decorative OFL typefaces that include Central European letters (packages `@fontsource/...`): Varela Round (for VAG Rounded), Michroma (for Eurostile Extended), Pirata One (blackletter), Black Ops One (stencil), Hind and Istok Web (close to Frutiger), Patrick Hand and Kalam (handwriting), Alfa Slab One (heavy slab). Without those letters: Permanent Marker, Rock Salt, Syncopate and Comic Neue. Check that a font covers the user's language before you use it. `Michroma.woff2` and `BlackOpsOne.woff2` lie in `assets/fonts`, with basic Latin only; for other alphabets take the `latin-ext` file from the package.

Orbitron, Audiowide and similar "futuristic" typefaces were made around 2010 and look it.

**Smoothing.** Until 2004 text was 1-bit. Do not try to get this with an SVG filter or `font-smooth`: on Windows and Linux it does not work or spoils the letters. Only real bitmap fonts from `assets/fonts` do the job.
