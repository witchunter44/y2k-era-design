<p align="center"><img src="docs/banner.gif" width="640" height="110" alt="Y2K Era Design: chromowe litery stojące w falującej wodzie"></p>

**Skill, który uczy agentów AI projektować tak, jakby naprawdę był rok 1999 (albo 2002, albo 2007).**

[English version](README.md)

To nie jest aplikacja ani biblioteka. To [Agent Skill](https://agentskills.io/specification): folder z wiedzą projektową, zmierzonymi wzorami i małymi narzędziami, który agent AI, na przykład Claude, czyta przed rozpoczęciem pracy. Prosisz o stronę, interfejs aplikacji albo plakat, a agent pracuje według rzemiosła wybranego roku, zamiast nakładać filtr retro na współczesny układ.

## Po co

Na prośbę o „Y2K” AI zwykle daje fioletowy gradient, Orbitron i gładkie wektory. Prawdziwe prace z tamtych lat wyglądają inaczej, bo inaczej powstawały: pismo 1-bitowe, rendery 3D zapisane w GIF-ach po 64 kolory, krawędzie po 1 px, ciasne układy na 760 pikseli.

Po lewej gładki wynik, zanim skill nauczył się pikseli. Po prawej wynik po zmianie.

<p align="center"><img src="docs/before-after.png" width="800" alt="Porównanie w zbliżeniu: po lewej wygładzony tekst i słoik z wektorów, po prawej tekst 1-bitowy i render 3D z ditheringiem"></p>

## Co potrafi

| Styl | Lata |
|---|---|
| Strony domowe z ramkami, kafelkowym tłem i licznikiem | 1996-2001 |
| Portale, sklepy, strony gier i zabawek | 1998-2003 |
| Skórki bitmapowe i chromowe do odtwarzaczy i małych programów | 1998-2005 |
| Interfejsy okienkowe w duchu 2001 | 2001-2005 |
| Futuryzm Y2K: przezroczysty plastik, kapsuły i chrom | 1997-2003 |
| UrBling: chrom, cegła, gotyk i szablon | 2000-2008 |
| Frutiger Aero i Web 2.0 | 2004-2009 |

<p align="center"><img src="docs/styles.png" width="820" alt="Dwie skórki odtwarzacza, okno z 2002, szklane okno, strona warsztatu z felgami z 2004 i strona przezroczystego radia z 2001"></p>

## Przykład

[`examples/czarna-woda`](examples/czarna-woda) to kompletna strona domowa zmyślonego akwarysty z 1999 roku. Nawigacja jest półką ze słoikami, a licznik gości wodomierzem. Działa też na telefonie.

<p align="center"><img src="docs/jar-fish.gif" alt="Słoik ze skalarem"> <img src="docs/jar-camera.gif" alt="Słoik z kamerą"> <img src="docs/jar-book.gif" alt="Słoik z księgą gości"></p>
<p align="center"><img src="docs/czarna-woda.gif" width="788" alt="Strona przykładowa w ruchu: falująca woda, pływające ryby i obracająca się koperta"></p>
<p align="center"><img src="docs/czarna-woda.png" width="788" alt="Ta sama strona w wersji z ramkami"></p>

## Instalacja

**Claude Code:** skopiuj folder skilla do katalogu ze skillami.

```bash
git clone https://github.com/witchunter44/y2k-era-design
mkdir -p ~/.claude/skills
cp -r y2k-era-design/skills/y2k-era-design ~/.claude/skills/
```

**Aplikacja Claude:** spakuj folder `skills/y2k-era-design` do ZIP-a i wgraj jako skill.

**Inne agenty** obsługujące format Agent Skills: umieść ten sam folder tam, gdzie agent szuka skilli.

Potem po prostu poproś:

> Zrób mi odtwarzacz muzyki ze skórką z 2000 roku, obudowa jak bakelitowe radio.

> Zrób stronę mojego warsztatu rowerowego, jakby był 1999.

Możesz pisać po polsku: instrukcje w środku są po angielsku, ale projekt powstaje w Twoim języku.

## Narzędzia w środku

Agent uruchamia je sam, ale działają też z terminala.

| Skrypt | Co robi |
|---|---|
| `prerender.py` | scena POV-Ray jako GIF lub JPG z epoki, nieruchomy albo animowany |
| `crisp_font.py` | robi z dowolnego TTF 1-bitowy font na jeden rozmiar |
| `age.py` | postarza obraz: paleta, dithering, 16 bitów, stary JPG, skan wydruku |
| `bake.py` | zamienia gradienty i przyciski z CSS na prawdziwe bitmapy |
| `textures.py`, `gifs.py`, `vectors.py` | kafelki, przyciski 88x31 i liczniki, motywy wektorowe |
| `measure.py` | mierzy gradienty i palety na zrzutach |
| `check_era.py`, `shoot.py` | szukają anachronizmów i rozmytego tekstu |

```bash
pip install -r skills/y2k-era-design/scripts/requirements.txt
playwright install chromium
sudo apt install povray fonts-dejavu fonts-liberation   # albo povray.org
```

Bez nich agent nadal korzysta z opisów, arkuszy CSS i fontów.

## Warto wiedzieć

- Wszystko tutaj jest własne: bez logotypów, maskotek i kopii prawdziwych stron. Proszę, trzymaj się tego, gdy coś dodajesz.
- Nazwy takie jak Frutiger Aero czy UrBling nadali później badacze, głównie z [CARI](https://cari.institute). Źródła są w `references/sources.md`.
- Nazwy produktów służą tylko do opisania stylu. Projekt nie jest powiązany z żadną z tych firm.
- Powstało razem z Claude.

## Licencja

[MIT](LICENSE) dla kodu, opisów, scen i obrazków. Dołączone fonty mają własne wolne licencje, które leżą w `skills/y2k-era-design/assets/fonts`.
