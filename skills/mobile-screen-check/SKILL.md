---
name: mobile-screen-check
description: Check and fix the screens of a mobile game - spacing, type sizes, element sizes, alignment, clipped or covered items - on every screen, language and screen size before a build is shown or shipped. Use before showing a build, before an APK or AAB, and when someone says "cramped", "crooked", "fonts", "spacing", "cut off", "check the screens".
---

# Mobile screen check

Ready-made buttons, panels and dialogs stay as they are. You fix the **layout**: where things stand and how far apart. Numbers are in dp at a 390 dp wide screen; in a 3D framework keep the same fractions of the screen.

**Studio rules.** Also follow section "Screens" of [`studio-rules.md`](../game-logic-first/references/studio-rules.md): corrections from shipping real games, with how often each came up.

## 1. Spacing

| Where | dp |
|---|---|
| Screen edge, left and right | 24 (16 inside gameplay) |
| Below the status bar / above the gesture bar | 16 / 24 |
| Between groups | 24 |
| Between neighbouring cards, rows, buttons | 12 |
| Inside a dialog: edges / bottom above a button on the edge | 20 / 28 |
| Icon and label / icon and number | 6 / 8 |

- Same things, same distance. Empty space at the top and bottom of a dialog differs by at most 8.
- One axis: the screen title is centred on every screen, the back button on the left is 56. Top game bar: the centres of pause, level and counter sit on one line.
- An inner item is never wider than its dialog; at least 16 to the dialog edge.
- The last row of a list scrolls fully into view: bottom padding at least 24. Lists never stop halfway above an empty strip.

## 2. Type: one family, seven sizes

| What | Size, weight |
|---|---|
| Play button | 32, Black |
| Dialog header, screen title | 28, Black |
| Primary button / regular button | 26 / 22, Black |
| Top bar: level, score | 20, Black |
| Dialog text, settings row | 18, ExtraBold |
| Label under a round button | 15, Black with outline |
| Small hint | 14, ExtraBold. **Never smaller.** |

- At most three sizes per screen, logo excluded. No second family (no system font fallback), not even in the shop.
- Text fits in 2 lines, line height 1.2. Does not fit: shorten the words first, then 10 % smaller, then stop. Never squeeze with auto-fit into tiny text.
- Readable: light on dark with an outline, dark warm red on light. Grey on yellow and brown on blue are forbidden.
- Russian and Uzbek are longer than English. Check the longest language on every screen.

## 3. Sizes

- Play button: 70 % of the width x 76. Regular button 56. Round button 64, in-game help 72, any tap target at least 48. Buttons in one column have equal width.
- Dialog: 86 % of the width, at most 420. Level tile 60 to 68, four per row.
- Logo: 60 % of the width, at least 8 away from the hero's face or hair.
- Gameplay: the main object is 25 to 45 % of the width, centred. Objects of one world share one scale.
- Nothing is clipped by the screen edge or covered by a button, panel or bubble. Every tappable thing is at least 8 from the edge.
- Tablet: content at most 560 wide, centred.

## 4. Order of work

1. Capture **all** screens: menu, gameplay (first level and the busiest level), pause, win, loss, level select, shop, settings, collection, parent gate. In every language you ship, at 360x640, 390x844 and 768x1024. Pre-cache images first so no shot is an empty dark frame.
2. Automated test: spacing helper, every text at least 14 and in the right family, nothing off-screen or overlapping, long texts not cut.
3. **Look at every shot with your own eyes** (as contact sheets). Write the problems to `docs/SCREENS.md`: screen, what is wrong, how it became.
4. Fix, capture again, make a before and after sheet.
5. One extra review of the sheet by a cheap model is enough. Empty or black shots do not count as checked.

## Pause screen rule

Pause offers Continue, Restart, Menu. Settings do not live in pause.

## Done

- [ ] Every screen x every language x 3 sizes looked at, no empty shots.
- [ ] One family, no text under 14.
- [ ] Same titles and margins on every screen.
- [ ] Nothing clipped or covered.
- [ ] Before and after sheet.
