# Graphic styles: Y2K futurism, UrBling, Metro, McBling

Y2K futurism and UrBling carry whole websites; start from the specimens `futurism.html` and `urbling.html`. Metro and McBling live mostly in posters, banners, covers and wallpapers.

**The object first, the ornament second.** In both page styles the strength comes from one 3D object rendered from the subject of the project (a wheel, a radio), not from vector decoration. A page or poster made only of flat ornaments (wings, splats, flourishes) looks like clip art. If there is time for one thing, spend it on the render.

## Vector graphics

Tool: `scripts/vectors.py` as a Python module; the order of layers is given with each style below. The result is SVG; for print or publishing make a PNG with `shoot.py file.svg --sizes 1200x1700`.

Show a finished poster in two versions: clean, and after `age.py --printed` (paper, shifted inks, dust).

Fonts: install the package (`npm i @fontsource/pirata-one`) and give the path to the woff2 file in `@font-face`. An SVG inserted with `<img>` will not load a font from the network, so for a web page hand over a PNG or paste the SVG into the code.

Gradient ids in SVG must be unique when several graphics land on one page. Add a prefix.

## Frutiger Metro (Vectordelia), c. 2004-2010

**Principle:** flat and rich. No shadows or textures on shapes, but many overlapping layers.

**Layers from the bottom:** light gradient → rays at 40-50% opacity → large concentric rings (uneven thickness) → a ribbon of 4-6 bands → flourishes with leaves → a black silhouette → text on a solid field.

**Colours:** 4-5 from the set lime `#99CC00`, orange `#FF6A00`, magenta `#E6007E`, cyan `#00A3E0`, yellow `#FFCC00`, plus black `#141414` and white. Black holds the composition together: a silhouette, a band with text, a few dots.

**Composition:** one huge ring, off the axis, about 2/3 of the width. The ribbon enters at one corner and leaves at another. Three scales of rings: large, medium, small. A flourish always grows out of something: a silhouette, an edge, a letter.

**Type:** a rounded or geometric sans-serif, lower case, tight: VAG Rounded, today Varela Round. Dates and places in an ordinary sans-serif.

**Silhouettes.** These come out well in code: a city, birds, a speaker, headphones, a tree, a street lamp, a bicycle. Human silhouettes drawn in code look clumsy: ask the user for their own photo to trace, or choose another motif.

**Variants:** pastels and musical notes; black, neon and club splats; flowers and butterflies.

## UrBling / Urban Grunge, c. 2000-2008

**Principle:** a crest against a dirty city. A central emblem, symmetry, weight, wear.

**As a website** (`assets/specimens/urbling.html`):
- Hero: a real place, rendered: brick wall, wet floor, one warm light behind the object. The object is chrome, has studs or engraving, and reflects both cold white and orange. `wheel.pov` shows how: bright panels behind the camera make the chrome.
- Title: `prerender.py --letters`, then `title-chrome.pov` twice (letters and mask), then a black outline of about 6 px and a gold one of 3 px outside it. Let it overlap the object.
- Menu: riveted metal plates with engraved stencil type, lit orange on hover.
- Around it: treadplate as the page tile, thin gold lines, a news strip in stencil, black content boxes.
- What people used it for: a price builder, a shoutbox, opening hours. In 2004 the front page would often be a Flash intro: a loading bar, a flash, the title slams in.
- The object reacts: a push makes the wheel spin faster, friction slows it down.

**As a poster, layers:** radial gradient with a warm centre → rays → clouds of dirt (noise) → halftone from the bottom → skyline with lamps and wires → tribal at the sides → wings → shield → title in blackletter → splats with drips → a worn stamp.

**Colours:** black `#120806`, concrete grey, sepia, rust `#C8701E`, yellow `#D89A18`, deep red `#7C1408`, bone `#E4DCCB`. Cold colours only as an exception.

**Lettering:** the title in blackletter or graffiti, in chrome with a hard break and a double outline (thick black, thinner gold). Numbers and slogans in stencil. Information in a narrow sans-serif on a solid dark field.

**Wear:** the `GRUNGE` filter from `vectors.py`, on one or two pieces of text only. Informative text stays clean.

**Cultural background:** much of this style came from the commercial appropriation of hip-hop culture and of Black and Latino communities. Stay with the craft (crest, city, tuning, skateboard, basketball) and avoid caricatures of people, gangs and neighbourhoods.

## Y2K futurism, c. 1997-2003

**Principle:** a rounded, shining object in empty, light space.

- Shapes: capsule, lens, ring, rounded triangle; joined by "bridges" like drops of mercury.
- Material: silver with a blue reflection of the sky and a dark horizon line, clear plastic in ice, tangerine or lime.
- The best method: a prerender. `capsule.pov` for buttons, `pod.pov` for the main object (a blob of tinted plastic with an opaque core you can see through it), `materials.inc` for metal and light.
- As a website (`assets/specimens/futurism.html`): the background of the page continues the background of the render, the object turns by itself, capsules are the navigation, and the visitor can change the colour of the plastic. One working gadget that belongs to the object (here a tuner) beats three paragraphs.
- When you draw by hand:
- Chrome, stops downwards: `#FFFFFF`, `#C9D3E0`, `#7E8DA3`, `#2B3444` (the horizon line, sharp), `#A9B7C9`, `#F4F8FC`.
- Extras: crosshairs, dot grids, arrows, crosses, version numbers, codes, 7-8 px captions in the corners.
- Type: wide and technical: Eurostile Extended, Bank Gothic, Handel Gothic; today Michroma (in `assets/fonts`) or Syncopate. Small, with a lot of air around it.
- Colours: silver, white, icy blue, one acid accent.

## McBling, c. 2003-2007

Pink, gold, purple; rhinestones in rows along the outline of letters; ornate script with tails; leopard print, crowns, hearts, little wings; photos with hard flash. A sparkle is a four-pointed star blinking in 3-4 frames.

## Formats of the time

| Format | Size |
|---|---|
| banner | 468x60 |
| button | 88x31, 120x60 |
| skyscraper | 120x600 |
| wallpaper | 800x600, 1024x768, 1280x1024 |
| avatar, messenger | 48x48, 96x96 |
| CD cover | 1417x1417 (12 cm, 300 dpi) |

An animated banner: 3 frames of 1.5-2 s each, the last one with a "Click here!" button.
