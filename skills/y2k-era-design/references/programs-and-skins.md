# Programs, skins, panels

Kits: `skin.css` (bitmap and chrome), `luna.css` (windows 2001-2005), `aero.css` (2006-2010). Each has a specimen with working markup. Bake skins and windows up to 2004 at the end: `python scripts/bake.py skin.html -o done.html`. Without it, enlarged buttons are smooth vectors and you can tell it is CSS.

## Skin or window

Until about 2005 there was a divide: programs for fun (players, messengers, CD burners, desktop toys) had their own skin, and programs for work kept to system controls. Choose by what the app is. Today's "dashboard" made in those years would be a window with a tree on the left, a list in columns and a status bar at the bottom.

## Pattern translator

| Today | In the era |
|---|---|
| hamburger | menu bar: File, Edit, View, Tools, Help |
| sidebar with line icons | toolbar with colourful 24 px icons and captions; a 210 px task pane |
| cards on a grid | a list in columns with clickable headers, alternating rows from about 2003 |
| modal with a dimmed page | a small dialog: a 32 px icon, a sentence, OK and Cancel at the bottom right |
| toast | a balloon by the clock |
| onboarding | a wizard: Back, Next, Cancel, a 164 px picture on the left |
| switch | a checkbox; in a skin, a button with an LED |
| loading skeleton | an hourglass, a progress bar made of blocks, "Please wait..." |
| empty state | "There are no items to show in this view" and what to do |
| settings as a full page | an Options window with tabs or a tree |
| slider with a value bubble | a slider with tick marks and the value on the display |

## Bitmap skin, 1998-2003

**Size.** Main window 275x116, modules (equaliser, playlist) docked underneath at the same width. Design at 1:1 and enlarge everything with `zoom:2`; at 1x it is too small today.

**Anatomy from outside in:** a dark 1 px outline, a light line on top and on the left, a body with a barely visible horizontal gradient, a 14 px title bar with lines on both sides of the name, a sunken display (dark edge on top and left, light at the bottom and right).

**A button** in 18 rows of pixels (measured): `#EFFDFF`, `#D4E5E9`, `#BCCDD5` for most of the height, `#A4B4C2`, `#758090`, `#425061`. When pressed, it reverses the order and moves the symbol by 1 px.

**Display.** Black and one glowing colour: green, amber, blue or red. Pixel type, larger digits, spectrum bars in green, yellow and red.

**Metal.** One precious accent (gold, copper, titanium) on the title lines and slider thumbs. A second accent waters it all down.

**A material of your own.** Change the body to bakelite, tread plate, the wood of a radio, toy plastic. Thousands of skins were made that way, and this is the place for an idea.

## Chrome skin, 2002-2005

A black outline, a white line right under it, then a silver gradient that lightens in the middle. The screen has a 5 px radius, raster lines every 1 px, a cold sheen over the top 40% and a weak lift at the bottom. Round buttons 26-32 px: an ellipse of light on top, a dark band halfway, a reflection from below. A text menu with underlined shortcut letters.

The Y2K variant: the case as one rounded shape (SVG `path`), half-transparent coloured plastic, visible screws or a mould seam.

## Windows in the 2001-2005 manner

- Title bar 29 px, bold 13 px Trebuchet, a 1 px text shadow. Window text Tahoma 11 px, panel headers Tahoma 11 px bold, large titles Franklin Gothic Medium.
- Task pane: background `#7BA2E7`→`#6375D6`, box `#D6DFF7`, header white → `#C6D3F7`, text `#215DC6`.
- Button: outline `#003C74`, radius 3 px, hover is an orange inner rim, the default button has a blue one.
- Progress bar of 8 px blocks with a 2 px gap.
- Spacing: 11 px from the window edge, 7 px between controls, buttons 75x23.
- Colour in front: if you make your own app, change the blue to yours (olive, silver, burgundy). Keep the number of stops and the places where it lightens.

## Glass windows, 2006-2010

Glass only on the frame, title bar and toolbar. Content lies on white. Details in `aero-web20.md`.

## Behaviour

- Dragging by the title bar, modules snap to each other.
- Double-clicking the bar rolls the window up to its title.
- A pressed state visible on every button.
- Keyboard: shortcut letters, Enter and Escape in dialogs, arrows in lists.
- The status bar says what is going on: "Connected, 3 items, 1.4 MB".

## Phone

The window takes the full width, the title bar grows to 40 px, the menu stays in one scrolling row, list rows become 40 px. A skin grows to full width and its modules stack one below another.
