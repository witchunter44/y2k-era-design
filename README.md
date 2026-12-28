<p align="center"><img src="docs/banner.gif" width="640" height="110" alt="Y2K Era Design: chrome letters standing in rippling water"></p>

**A skill that teaches AI agents to design like it is actually 1999 (or 2002, or 2007).**

[Polska wersja](README.pl.md)

This is not an app or a library. It is an [Agent Skill](https://agentskills.io/specification): a folder of design knowledge, measured references and small tools that an AI agent such as Claude reads before it starts working. You ask for a website, an app interface or a poster, and the agent follows the craft of the chosen year instead of putting a retro filter on a modern layout.

## Why

Ask an AI for "Y2K" and you usually get a purple gradient, Orbitron and smooth vector art. Real work from that time looks different, because it was made differently: one-bit text, 3D renders saved as 64-colour GIFs, 1 px bevels, crowded 760 px layouts.

Left: smooth output before the skill learned about pixels. Right: after.

<p align="center"><img src="docs/before-after.png" width="800" alt="Zoomed comparison: antialiased text and a vector jar on the left, one-bit text and a dithered 3D render on the right"></p>

## What it can do

| Style | Years |
|---|---|
| Personal homepages with frames, tiled backgrounds and hit counters | 1996-2001 |
| Portals, shops, game and toy sites | 1998-2003 |
| Bitmap and chrome skins for players and small tools | 1998-2005 |
| Window interfaces in the 2001 manner | 2001-2005 |
| Y2K futurism: clear plastic, capsules and chrome | 1997-2003 |
| UrBling: chrome, brick, blackletter and stencil | 2000-2008 |
| Frutiger Aero and Web 2.0 gloss | 2004-2009 |

<p align="center"><img src="docs/styles.png" width="820" alt="Two music player skins, a 2002 window, a glass window, a wheel workshop page from 2004 and a see-through radio page from 2001"></p>

## Example

[`examples/czarna-woda`](examples/czarna-woda) is a complete homepage of a fictional aquarium keeper, dated 1999. The navigation is a shelf of specimen jars, the visitor counter is a water meter. It also works on a phone. The page itself is in Polish.

<p align="center"><img src="docs/jar-fish.gif" alt="Jar with an angelfish"> <img src="docs/jar-camera.gif" alt="Jar with a webcam"> <img src="docs/jar-book.gif" alt="Jar with a guestbook"></p>
<p align="center"><img src="docs/czarna-woda.gif" width="788" alt="The example homepage in motion: rippling water, swimming fish and a spinning envelope"></p>
<p align="center"><img src="docs/czarna-woda.png" width="788" alt="The same page in its version with frames"></p>

## Install

**Claude Code:** copy the skill folder into your skills directory.

```bash
git clone https://github.com/witchunter44/y2k-era-design
mkdir -p ~/.claude/skills
cp -r y2k-era-design/skills/y2k-era-design ~/.claude/skills/
```

**Claude app:** zip the `skills/y2k-era-design` folder and upload it as a skill.

**Other agents** that support the Agent Skills format: put the same folder where your agent looks for skills.

Then just ask:

> Make me a music player with a skin from 2000, with a case like a bakelite radio.

> Build a homepage for my bike workshop as if it were 1999.

Write in any language: the instructions are in English, but the finished design uses your language.

## Tools inside

The agent runs these on its own, but they also work from a terminal.

| Script | What it does |
|---|---|
| `prerender.py` | POV-Ray scene to a period-correct GIF or JPG, still or animated |
| `crisp_font.py` | turns any TTF into a one-bit bitmap webfont for one size |
| `age.py` | ages an image: palette, dithering, 16-bit colour, old JPG, printed-and-scanned look |
| `bake.py` | bakes CSS gradients and buttons into real bitmaps |
| `textures.py`, `gifs.py`, `vectors.py` | seamless tiles, 88x31 buttons and counters, vector motifs |
| `measure.py` | measures gradients and palettes in reference screenshots |
| `check_era.py`, `shoot.py` | find anachronisms and blurred text |

```bash
pip install -r skills/y2k-era-design/scripts/requirements.txt
playwright install chromium
sudo apt install povray fonts-dejavu fonts-liberation   # or povray.org
```

Without these the agent can still use the guides, CSS kits and fonts.

## Good to know

- Everything here is original: no logos, mascots or copies of real sites. Please keep it that way when you contribute.
- Style names such as Frutiger Aero or UrBling were coined later by researchers, mainly at [CARI](https://cari.institute). Sources are listed in `references/sources.md`.
- Product names are used only to describe a style. This project is not affiliated with any of those companies.
- Built together with Claude.

## License

[MIT](LICENSE) for the code, guides, scenes and pictures. The bundled fonts keep their own free licences, included in `skills/y2k-era-design/assets/fonts`.
