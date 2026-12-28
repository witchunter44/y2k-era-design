# Sources

Collected on 28 December 2026. When the user asks "how do you know", or you want to go deeper into a dialect, start here.

## Researchers of aesthetics

- CARI, Frutiger Aero: https://cari.institute/aesthetics/frutiger-aero (c. 2005-2013, skeuomorphism, gloss, humanist sans-serifs)
- CARI, Urban Grunge (UrBling): https://cari.institute/aesthetics/urban-grunge (motifs, colours, type; named by Froyo Tam)
- CARI, Y2K: https://cari.institute/aesthetics/y2k-aesthetic
- CARI, McBling: https://cari.institute/aesthetics/mcbling
- CARI thread on the early 2000s: https://threadreaderapp.com/thread/1376752540570677248.html
- Wikipedia, Frutiger Aero: https://en.wikipedia.org/wiki/Frutiger_Aero (motifs, reception, successors)
- Frutiger Metro: https://aesthetics.fandom.com/wiki/Frutiger_Metro (variants; a community wiki)
- daisyUI Trends, UrBling and Vectordelia: https://trends.daisyui.com/trend/urbling/ and https://trends.daisyui.com/trend/vectordelia-frutiger-metro/

The sources differ on dates. Frutiger Aero was named in 2017 or 2018, depending on the source, and the style begins somewhere between 2004 and 2005. The name "Frutiger Metro" is later, and some researchers consider it misleading. CARI gives the 1990s for Y2K and describes neither its colours nor its type, so the description of Y2K futurism in `graphics.md` rests on general knowledge and practice.

## Guidelines from the era

- Microsoft, Vista icons: https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons (light, shadow, sizes, perspective)
- Microsoft, XP icons: https://learn.microsoft.com/previous-versions/ms997636(v=msdn.10) (shadow 75%, angle 135, distance 2, size 2)
- Windows XP Visual Guidelines, a copy: https://windowsdevops.github.io/docs/folders.htm (Tahoma 8 pt, `#215DC6`, watermarks at 12-15%)
- Windows Vista UX Guide, a PDF copy: https://microsoftsharedsourceinitiative.github.io/docs/
- A guide to the Web 2.0 style, 2007: https://issuu.com/gsuez/docs/web_2.0_how-to_design_style_guide
- Web 2.0 effects in Photoshop: https://www.sitepoint.com/web-2-0-effects-photoshop-2/

## The old web

- A guide to 90s web design: https://www.worldwidemart.com/history/90s-web-design/ (frames, spacer GIFs, counters, webrings)
- An archive of more than 29 thousand 88x31 buttons from GeoCities: hellnet.work
- GIFs from GeoCities: https://gifcities.org
- The web-safe palette: https://webstyleguide.com/wsg2/graphics/safe.html
- A tutorial on Winamp 2.x skins: https://hugi.scene.org/online/hugi26/ (how the bitmaps are divided)

Archives of GIFs and buttons are for looking at. They are other people's work, so for a project draw your own with `gifs.py`.

## Program

- POV-Ray, a ray tracer developed since 1991: https://www.povray.org (package `povray` on Debian and Ubuntu)
- The Crisp typefaces were made from DejaVu and Liberation by 1-bit rasterisation (FreeType, hinting interpreter v35).

## Own measurements

The gradients of the 2001 taskbar, the dark glass from 2007, both skins, the shop and the toy site were measured pixel by pixel on screenshots (`scripts/measure.py`). The screenshots had gone through JPG, so the values are off by a few units per channel. Button and title bar gradients in the kits were matched to those measurements by eye.
