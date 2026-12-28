# Pixels and prerenders: how to kill smoothness

Read this before drawing anything from 1996-2004. The most common complaint about AI work is "too smooth". There are four reasons, and each has its own cure.

| What gives it away | How it was | Tool |
|---|---|---|
| Letters with grey edges | 1-bit text: a pixel is there or it is not (until about 2004; the system default until Vista) | `assets/fonts/crisp.css`, `assets/js/crisp.js`, `scripts/crisp_font.py` |
| Vector objects: clean areas, an even outline | a 3D render, a photo or pixels placed by hand; a lot of fine detail in a small picture | `scripts/prerender.py`, scenes in `assets/pov` |
| Gradients in 16 million colours | 16-64 colours with error diffusion, or a 16-bit screen with a fine grid | `scripts/age.py`, `scripts/bake.py` |
| No traces of the file or the medium | blocky JPG at 50-65, too much sharpening, hard transparency, a dusty scan | `scripts/age.py`, option `--printed` |

Dithering alone on a smooth vector does not help: you get a smooth vector with dots. Material and light first, then fewer colours.

## Bitmap type

```html
<script src="crisp.js"></script>
<link rel="stylesheet" href="crisp.css">
```
```css
body{font:11px/15px "Crisp Sans 11",Verdana,sans-serif}
```

- The family name contains the size: `Crisp Sans 11` works only at `font-size:11px` (or 22, 33). Changing the size means changing the family.
- Counterparts: Crisp Sans is Verdana (10, 11, 13, 15), Crisp Narrow is Tahoma (11, 13), Crisp Grotesk is Arial (11, 12, 13, 16), Crisp Serif is Times (13, 16), Crisp Mono is Courier (13). All have Western and Central European letters. `crisp_font.py` makes other sizes, typefaces and character sets.
- `crisp.js` fits the page scale to the pixels of the screen (125%, 150%, phones), aligns letters that the browser placed on a fraction of a pixel, and moves marquees by whole pixels. After changing content from a script, call `snapText()`.
- Compute window height as `calc(100dvh / var(--z,1))`.
- `shoot.py` prints "blurred" lines. The list should be empty. Fractions come from a unitless `line-height`, `em`, `vertical-align:middle`, `border-collapse:collapse` and centring.
- Do not use `transform` with fractions on text, or `letter-spacing` below 1 px.
- For comfort add an "A A A" switch that changes the family: 11, 13, 15. On a phone start from 13.

From 2005 on, in Aero and Web 2.0, text was already smoothed, so leave ordinary typefaces there.

## 3D prerenders

Metal titles, spheres, jars, spinning envelopes: in 1997-2003 they were made in 3D programs and reached the page as GIFs. POV-Ray comes from that time and still works, so nothing has to be faked.

```bash
apt-get install -y povray
python scripts/prerender.py capsule.pov -o start.gif --size 132x44 -D KR=.1 KG=.55 KB=1 --label "Start"
python scripts/prerender.py capsule.pov -o start2.gif --size 132x44 -D KR=.1 KG=.55 KB=1 LIT=1 --label "Start"   # hovered
python scripts/prerender.py spin.pov -o mail.gif --size 48x40 --frames 12 --alpha --matte ffffcc -D KIND=0
```

| Scene | What it does |
|---|---|
| `capsule.pov` | a Y2K button: clear plastic in chrome, colour through KR KG KB, lit state LIT=1 |
| `title-water.pov` | a metal title mirrored in water, 6-8 frames of waves; NIGHT=1 for a cold version |
| `title-chrome.pov` | chiselled chrome letters with a warm horizon, plus a mask for outlines; for blackletter and stencil |
| `spin.pov` | a spinning envelope, @, globe, arrow, star |
| `wheel.pov` | a studded chrome wheel in a brick garage, 8 frames; ANG, SIDE, LOOK set the framing |
| `pod.pov` | a three-lobed body of clear plastic in a ring, 12 frames; ANG and SIDE set the framing |
| `example-jar/` | a larger example: specimens sunk in jars as navigation, dark and lit state, motion |
| `materials.inc` | chrome, gold, brass, plastic, two skies for reflections, light from the upper left |

Rules:
1. **Render at the final size.** 156x93 on the page is 156x93 from the renderer. A big render scaled down in CSS is smooth again.
2. **An object of your own, not a stock sphere.** The starter scenes show the material. Build a thing from the subject of the project out of it: 10-20 solids are enough, because the picture is a few dozen pixels.
3. **Reflections make metal.** A sky with a sharp horizon gives chrome. Without it metal looks like grey plastic.
4. **Light from the upper left**, a shadow on the ground or the wall, the same camera for the whole set.
5. **Two states** for navigation: dark (a still GIF) and lit (animated, 8 frames of 120-160 ms).
6. **Add text after rendering** in 1-bit type (`--label`), as in a graphics program.
7. **Animate little and in a loop**: 6-12 frames. `age.animation` keeps the dithering in place so that the background does not crawl.

**A large animation on a page** (the wheel, the pod): save frame 0 as one JPG, cut the moving rectangle out of every frame, put the cuts side by side in a second JPG and move `background-position` by whole frames. Twelve frames of 367x319 px weigh about 250 KB. Both specimens do it this way.

When POV-Ray is unavailable: a drawing in SVG with real light and texture, then `svg_to_gif.py`. Tell the user the result will be flatter.

## Dithering: which one when

| Year and thing | Method | Command |
|---|---|---|
| 1996, amateur page | web-safe, error diffusion | `age.py x.png -o x.gif --year 1996` |
| 1998-2000, GIF | 32-64 colours, error diffusion | `--year 1999` |
| icons, titles, small gradients | Bayer grid | `--bayer --colors 16` |
| skins and windows 1998-2003 | 16 bits, grid | `bake.py`, `--bits 16` |
| photos | no dithering, JPG 50-65, sharpened | `-o x.jpg --year 1999` |
| shadow of a transparent GIF | a checkerboard, every second pixel | see below |
| 2004 and later | dithering disappears; JPG compression and light grain remain | `--year 2004` |

A grid does not suit large photos or work from 2007. Error diffusion does not suit buttons repeated side by side, because each comes out different.

A rare, strong colour (an LED, a fish, one red button) gets lost in a small palette; `age.pick_palette` reserves six places for such colours.

**A GIF on a texture.** Transparency is 1-bit. Give `--matte` in the average colour of the background so that the edge has no light halo. Draw the shadow as a checkerboard: every second pixel black, the rest transparent.

## Skins and windows: bake them

Write a skin in CSS (kits `skin.css`, `luna.css`), because that is the quickest way to improve it. At the end mark elements with `data-bake` and run:

```bash
python scripts/bake.py skin.html   -o skin-done.html            # hard edges, 16 bits
python scripts/bake.py window.html -o window-done.html --soft   # from 2001 on, edges with alpha
```

Every button, display and bar becomes a 1:1 bitmap with dithering, separately for the normal and pressed state. A window enlarged with `.x2` then shows real pixels rather than vectors at double size. Mark elements with a changing width `data-bake="x"`.

## Posters and flyers

A file from 2004-2008 was a clean vector, but we remember it from paper or from a small JPG. `age.py poster.png -o poster.jpg --printed --year 2004 --quality 80` shifts the inks by a fraction of a pixel and adds paper fibre, dust in the blacks and yellowing. Hand over both versions: a clean one for print and a "scanned" one for showing.

## The close-up check

Cut out a 130x75 px fragment, enlarge it x4 with nearest neighbour and put it next to the same kind of crop from a real screenshot of the time. Check in turn:

1. Do the letters have exactly two colours?
2. In a 40 px object, can you see at least three materials or textures?
3. Does the outline change in thickness and brightness, or is it even as from a vector program?
4. Can you see steps or a grid in the gradient?
5. Is there at least one flaw of the format: a JPG block, a lost colour, a jagged edge?

Three "no" answers mean going back to the material, not another filter.
