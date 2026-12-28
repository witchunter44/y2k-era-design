# Frutiger Aero and Web 2.0

Kits: `aero.css`, `web20.css`. Scenes: `vectors.py aurora | meadow | bubbles | bokeh`.

## What this style is about

Technology in harmony with nature: glass, water, sky, grass, light. Researchers stress the optimism that cold Y2K did not have. If the design is pretty but holds neither an element of nature nor a promise, it is not Aero yet.

Motifs: blue sky, grass, drops, bubbles, tropical fish, aurora, flares, bokeh, planets, glass spheres, white interiors, green hills with a city on the horizon. Colours: blue and green with yellow light, white as space.

Typeface: a humanist sans-serif. On screens that was mostly Segoe UI, in print and logos Frutiger and Myriad. Today: Segoe UI, with Open Sans, Hind or Noto Sans as substitutes.

## Glass that looks like glass from 2007

The order of window layers, from outside:

1. a wide shadow with a glow all around (12-14 px), because the window floats above the desktop
2. a dark 1 px outline, almost black
3. a light 1 px line just inside
4. a tint: a colour at 35-50% opacity, never pure white
5. a vertical gradient of light: strong for the first 26 px
6. diagonal bands of reflection, 3-4 of different widths, with one sharp edge
7. background blur up to 6 px, slightly saturated

Text on glass has a white glow of 6-12 px so that it can be read. The content field has its own dark border and a white line outside it.

**What not to do:** a white pane at 10% with a 20 px blur and a 24 px radius. That is glassmorphism from 2020.

## Gloss

| Type | Construction | Years |
|---|---|---|
| Gel | dark top, light bottom, an ellipse of light with a soft lower edge on the upper half | 2000-2006 |
| Glass | two halves with a sharp border at 48-50%, the upper one lighter | 2005-2010 |
| Orb | radial light from below, a white cap on top, a dark ring | 2006-2010 |
| Wet floor | a reflection up to 30% of the height, opacity from 30% to 0 | 2005-2009 |

One screen has one or two elements with full gloss. The rest is calmer, otherwise nothing shines.

A normal button: `#F2F2F2`→`#EBEBEB` | `#DDDDDD`→`#CFCFCF`, outline `#707070`. Hovered: `#EAF6FD`→`#D9F0FC` | `#BEE6FD`→`#A7D9F5`, outline `#3C7FB1`. The vertical bar marks a hard border halfway.

Dark glass: `#5C5C5C`→`#353535` at 40% of the height →`#000000`. Taskbar: `#989AA1`→`#494C4E`, a jump, `#252728`→`#17191A`.

## Scenes and wallpapers

Building a scene with nature: background (sky or depth), middle ground (a hill, a water surface), hero (a sphere, a drop, a product), light (flare, bokeh), an out-of-focus foreground (blades of grass, bubbles). The horizon is low, at 60-70% of the height. Nothing is centred except the hero.

Aurora: 6-10 vertical streaks of different widths, blurred, on a gradient from deep green or navy to a light bottom. The lighter bottom makes room for the taskbar.

`meadow` and `aurora` are good starting points; add a hero from the subject so that it is not a stock background.

Text and edges in this style are smooth, because by 2007 they really were. Traces of the time come from JPG compression, light grain and hard borders in the gloss: `age.py --year 2007`.

## Web 2.0, 2005-2009

- 900 px wide, centred. A header with a gradient and diagonal stripes, navigation tabs growing out of its lower edge.
- A 30-36 px headline in heavy Trebuchet, Lucida Grande or VAG Rounded, one concrete sentence. Under it one big button with a caption ("Free, takes a minute").
- A BETA sticker turned by about 12 degrees.
- Community modules: recently added, a tag cloud in different sizes, stars, 48 px avatars, the orange RSS mark, "4 minutes ago".
- A yellow notice bar `#FFFBCC` with a `#E6DB55` border.
- Colours: one blue, one green or orange for the button, a lot of white, grey text `#444`.
- A footer with a gradient to white.

What did not exist yet: full-screen photos, a menu stuck to the top, three icons in circles, dark mode.
