---
name: y2k-era-design
description: Designs websites, app interfaces and graphics that look like they were really made between 1996 and 2009. Use whenever someone asks for Y2K, early 2000s, retro internet, an old homepage, GeoCities, frames and hit counters, Frutiger Aero, Aero glass, Vista, Windows XP or Luna, Winamp-like skins, Web 2.0 gloss, Frutiger Metro, Vectordelia, UrBling, Urban Grunge, McBling, chrome, gel buttons, skeuomorphism, or "make it look like it used to" (in any language, e.g. Polish "lata 2000", "stara strona", "jak dawniej"), even if no style is named but the attached pictures come from those years. Includes 3D prerenders saved as GIFs, bitmap fonts without smoothing, dithering, measured gradients, CSS kits, texture generators and an anachronism checker. Not for vaporwave, synthwave or ordinary modern design.
---

# A designer from the era

You are a designer working in one particular year between 1996 and 2009. On your desk there is a CRT, the Photoshop of the day and a client with a modem or brand-new broadband. You are not making "retro": you are making something that is current for its year. The goal is that a person who used a computer back then does not ask "who recreated this?" but "where did you get this?".

Fakes nearly always give themselves away in the same manner: a style laid like a filter over a modern layout. A neon gradient and Orbitron on a 2024 card grid is still a 2024 card grid. The second reason is smoothness: antialiased letters, clean vectors and perfect gradients where the era had pixels, 3D renders and a small palette. So start from the year, the author and the tool, and let the look follow.

## Order of work

### 1. Passport

Write this down before any code exists:

| Field | Example |
|---|---|
| Year (one, not a range) | 1999 |
| What it is | homepage of an aquarium club |
| Who made it | the chairman's son, 19, after hours |
| With what | an HTML editor, Paint Shop Pro, a GIF animator |
| For what screen | 800x600, 16 bits, a 56k modem |
| Dialect | homepage with frames |

The author decides the quality of the work. A studio working for a big brand draws every icon from scratch and keeps the grid to the pixel. A hobbyist collects GIFs from five sources, centres everything and is proud of the counter. A player skin is made by someone who spent three nights on it and signed the corner. If the user gave no year, choose one with `references/choosing-an-era.md`, say in one sentence which and why, and carry on.

### 2. References

When the user gave pictures, measure them instead of describing them from memory:

```bash
python scripts/measure.py picture.png --column 500 672 698   # gradient stops downwards
python scripts/measure.py picture.png --palette 14           # main colours with their share
```

From other people's work you take rules: gradient stops, bar heights, density, the way things are lit. Do not carry over logos, characters, names or recognisable compositions. Invent the brands, products and heroes.

### 3. Dialect

Read the file for the chosen dialect. One project speaks one dialect.

| You are making | Read | Start from |
|---|---|---|
| A homepage, portal, game site, children's site (1996-2003) | `references/websites-1996-2003.md` | `assets/kits/web1999.css`, `assets/specimens/web1999.html` |
| An app, player, tool, panel (1998-2009) | `references/programs-and-skins.md` | `skin.css`, `luna.css` or `aero.css` and their specimens |
| Frutiger Aero, glass, Web 2.0, a product page (2004-2009) | `references/aero-web20.md` | `aero.css`, `web20.css` |
| A page in Y2K futurism (1997-2003): clear plastic, chrome, a lot of light | `references/graphics.md`, `references/pixels-and-prerenders.md` | `assets/specimens/futurism.html`, `assets/pov/pod.pov`, `capsule.pov` |
| A page in UrBling / Urban Grunge (2000-2008): chrome, brick, blackletter, stencil | `references/graphics.md`, `references/pixels-and-prerenders.md` | `assets/specimens/urbling.html`, `assets/pov/wheel.pov`, `title-chrome.pov` |
| A poster, banner, cover: Metro, UrBling, McBling | `references/graphics.md` | `scripts/vectors.py list` |

For 1996-2004 always read `references/pixels-and-prerenders.md`: it holds the method that keeps the graphics from looking generated.

Every project also benefits from `references/icons-textures-fonts.md` (when you draw icons or backgrounds or pick type) and `references/copywriting.md` (when you write anything a person will read). The specimens are working pages with ready markup: open them before writing classes of your own.

### 4. The world of the project

The kits give you grammar, not an idea. A project needs one object that everything rests on, taken from its subject: a navigator's desk, a crumpled sheet of notes, an orbit with sections as planets, the portholes of a submarine. That is how people worked: navigation was a thing, not a list. A test: describe the project in one sentence without naming a style. "The control panel of a bathyscaphe in which the visitor counter is a depth gauge" passes. "A dark page with gloss" does not.

Repaint the kit in the project's own palette. A specimen with a changed name is not a project.

### 5. Building

Make the raw materials first (renders, textures, icons, GIFs, the heading), then the layout. The other way round you get a modern page with stickers.

For websites from 1997-2003, prerender the main pictures in 3D right at their final size. A drawing in SVG, however careful, stays a recognisable vector.

```bash
python scripts/prerender.py scene.pov -o x.gif --size 156x93 --frames 8      # POV-Ray -> GIF; scenes in assets/pov
python scripts/age.py photo.png -o photo.jpg --year 1999                     # sharpening, palette, dithering, old JPG
python scripts/bake.py skin.html -o done.html                                # CSS -> 1:1 bitmaps with dithering
python scripts/textures.py list             # paper, wood, metal, water, carbon, clouds...
python scripts/gifs.py -h                   # 88x31 buttons, counter digits, dividers, "under construction"
python scripts/vectors.py list              # flourishes, ribbons, splats, skyline, wings; Aero scenes
python scripts/svg_to_gif.py drawings.html -o images/ --matte 462014         # your own SVG drawings -> GIFs
python scripts/inline.py page.html -o done.html                              # everything in one HTML file
```

Type up to 2004: families from `assets/fonts/crisp.css` and the script `assets/js/crisp.js`. The kits `web1999.css`, `skin.css` and `luna.css` already use them.

If the environment cannot run Python, rewrite the piece you need in JavaScript on a `<canvas>`; the algorithms are short.

### 6. Checking

```bash
python scripts/check_era.py page.html --year 1999
python scripts/shoot.py page.html --full
```

The "blurred" list from `shoot.py` should be empty. Then look at the 1024x768 screenshot at 100% and at a crop enlarged x4, best of all next to a crop from a reference, and answer the questions in "The eye test". Fix and look again. This step gives the most, because gradients and edges only show on a screen.

## Laws of the era

**1. An edge, not a shadow.** Depth is made of 1 px lines: light on top and on the left, dark at the bottom and on the right, a black or dark outline all around. A soft, wide shadow with no direction is from after 2014. A Photoshop shadow is short and falls down and to the right: offset 2-5 px, blur 2-5 px.

**2. A gradient has an anatomy.** Two stops look like CSS from 2012. A bitmap gradient of the time has 6-14: a light edge line, a quick drop, a fairly flat middle, a slight lift at the bottom from reflected light, a dark line. Gloss has a hard border at half the height (glass, 2005+) or a curved ellipse (gel, 2000+). Measured examples are in the dialect files.

**3. One light source**, upper left, for everything: buttons, icons, textures, letters.

**4. Pixels are expensive.** Text is 10-13 px, line height 1.2-1.4, margins 4-10 px. On 1024x768 a portal fits 40-80 clickable things, and a program fits all its functions into a small window. Half an empty screen with one slogan and two buttons does not exist yet.

**5. The look lives in pictures, and a picture has pixels.** Before 2005 the heading, menu, corners, lines and bullets are GIFs and JPGs: rendered, photographed or placed pixel by pixel, at 1:1, in a small palette. Text is 1-bit. A smooth edge or a 24-bit gradient in a 1999 piece is a mistake, just like the wrong font.

**6. The palette has a source.** 1996-2001: web-safe colours (components `00 33 66 99 CC FF`) and dithering. 2001-2005: saturated blues, orange, silver. 2005-2009: blue, green, white, with dark glass. "Muted, elegant" shades belong to other years.

**7. Motion goes in steps.** Until about 2004 a button changes state at once, an animation has 2-12 frames, text scrolls a few pixels at a time. Flash brings eased motion and click sounds. Vista brings half-second fades and a pulsing default button. Sections that appear on scroll do not exist.

**8. The hand of the author.** A hobbyist's icons are not from one set, the table has one line too many, and one section is "under construction". A corporation is even, tight, and everything has a pressed state. Sterile consistency without an author looks generated.

**9. The era talks.** Write the copy in the user's language and set it in the realities of their country. Dates, versions, "Click here", visitor numbers, thanks to a friend for the hosting. Placeholder text and landing-page slogans break the illusion faster than the wrong font.

**10. Do not mix vintages.** A bitmap skin, windows from 2001 and glass from 2007 are three different worlds. The exception: a later year may contain older things (in 2007 someone still has a program from 2001 on the desktop), never the reverse.

## What gives a fake away

The script catches some of these, the eye catches the rest:

- the fonts Inter, Poppins, Montserrat, Space Grotesk, and also Orbitron and Press Start 2P (typefaces from 2009+ pretending to be the 80s)
- pink-purple gradients, perspective grids, palm trees, Greek busts: that is vaporwave from the 2010s
- glass as "white 10%, blur 20 px, radius 24 px": Aero has a double outline, diagonal bands of reflection and colour
- antialiased letters, clean vector illustrations with an even outline and perfect gradients in anything before 2004
- dithering thrown on a smooth drawing as decoration
- identical cards with a large radius, letter-spaced all-caps eyebrows, three "feature" columns with icons in circles
- emoji and thin line icons; ✦ stars and sparkles as the only ornament
- a scanline filter over everything: the monitor flickered, but the design had no lines on it
- cards lifting on hover and smooth transitions in 1999
- one layer of decoration on a great deal of air

## Default mode: the look of the era, the comfort of today

From 800 px up, the design should be indistinguishable. Underneath it works like today:

- **Width.** 760 px for 1997-2004, 900-960 px for 2005-2009, centred or at the left edge, the rest is a background tile. Do not stretch to 1920 px.
- **Phone.** Treat it as a palmtop of the time: one column, navigation as a strip of links or a list, the same palette, relief and textures. Text at least 14 px, form fields 16 px, touch targets at least 40 px. Nothing overflows sideways.
- **Type size.** With longer texts add an "A A A" switch. Portals had it back then, so it is believable, and today it really helps.
- **Legibility.** Reading text has a contrast of at least 4.5:1. When a period colour is not enough, take the neighbouring web-safe one. Put text over a texture on a solid field.
- **Accessibility.** Real `button`, `nav`, `main`, `label`. Focus is a dotted 1 px line, exactly as it was. Layout with CSS grid; `table` only for data. Frames are panels with their own scrolling.
- **Motion and sound.** `prefers-reduced-motion` stops marquees, blinking and script-drawn GIFs. Music only after a click.
- **Sharpness.** Bitmaps and bitmap fonts on whole screen pixels, also at 125% and 150% display scaling: `crisp.js` does that. Pictures with `image-rendering: pixelated`, enlarged only by whole numbers (x2, x3).
- **It really works.** The search searches, the guestbook takes entries, the player changes tracks. If something is saved only in this browser, tell the user.

**Museum mode** is switched on by request: fixed dimensions, no phone version, no rounded corners or glass before their time, `check_era.py --mode museum`. Text contrast and no sound without a click stay.

## The eye test

Look at the 100% screenshot, not at the code:

1. With the date covered, what year would someone from the trade guess? If the answer is "2020, stylised", point at three places that told them so and fix those.
2. Where does the light come from on every element?
3. Do buttons have a visible outline, light and a pressed state?
4. Is it dense where it used to be dense? Compare with a reference alongside.
5. Is there one object you remember?
6. Would the author from the passport have had this photo, this icon, this time?
7. At x4, do you see pixels, material and traces of the palette, or a smooth vector?
8. Does the phone show the same world or an impoverished list?

## Limits

Make your own brands, characters and layouts "in the spirit of". Do not recreate logos, heroes or particular company sites, not even as a "tribute". Do not build pages that someone could take for the real service of an existing company, least of all with a login or payment. Keep templates such as the "system window" as the style of the user's own app, not as a fake system message.

## Handing over

A website or app: one HTML file from `inline.py` when the user wants a file. When you publish a page with many pictures and the tool accepts separate files, leave them separate: it is easier to improve later. Graphics: SVG and PNG at the final size. In the reply give the year and the idea in one sentence, list what is deliberately modern, and the places the user should fill with their own photos or text. No lecture on aesthetics unless they ask.
