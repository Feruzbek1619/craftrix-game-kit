---
name: game-logic-first
description: Make a mobile game understandable and fair before making it pretty - five logic answers before any code, believable object sizes, physics where what you see is what collides. Use before coding a new mechanic, before showing any build, and when someone says "no logic", "boring", "objects too big", "physics feels fake", "I don't know what to do".
---

# Game logic first

Strict order: **logic, then sizes, then physics, then juice, then art.** While level 1 is not interesting, do not polish visuals. A beautiful level nobody understands is a failed level.

**Studio rules.** Also follow section "Game logic first" of [`studio-rules.md`](references/studio-rules.md): corrections from shipping real games, with how often each came up.

## 1. Logic: five answers before code

Write one sentence for each in `docs/LOGIC.md`. No answer means no mechanic.

1. **Goal:** what do I want? Visible on screen without text.
2. **Obstacle:** who or what stops me, and how?
3. **Choice:** what do I decide every 2 to 3 seconds? There must be two paths: a safe one and a rewarding one.
4. **Win and loss:** the exact moment, and the player sees it coming.
5. **Why:** a reason from real life. The cat runs because it stole something. The vase falls because someone bumped it.

Tests that prove the logic exists:

- **Empty hands test:** do not touch the screen. From level 2 the game must be lost. If it wins by itself, there is no logic.
- **Master test:** a good bot against a random bot. From level 4 the win rate gap is at least 40 %.
- A mistake has a visible cost, luck has a visible reward. A loss is understood at a glance.
- Help does not play for the player: aim assist is at most 20 to 30 % of the steering force.
- A new level is a new idea. The same corridor at a higher speed is not a new level.

## 2. Sizes: 1 engine unit = 1 metre

Pick one real-world scale and keep every object on it. Example for a household game (real size, then in-game size):

| Object | Metres | Object | Metres |
|---|---|---|---|
| Slipper (length) | 0.30, in game 0.40 | Door | 2.1 x 0.9 |
| Cat on two legs | 0.65, in game 0.80 | Ceiling | 2.8 |
| Bowl | 0.25, in game 0.30 | Corridor width | 3.2 |
| Adult | 1.65 | Table / chest | 0.75 / 0.85 |
| Child | 1.20 | Chair back | 0.90 |

- The hero may be up to 30 % larger than real. Decor may not. Ratios matter more than numbers: cat = 2 slippers, door = 2.6 cats.
- Object too small on screen: **move the camera, do not grow the object.**
- Portrait screen: the player's object is 16 to 22 % of the width, the target at start is at least 12 % of the height, nothing covers the target.
- All sizes live in one config file (`SizeConfig`). No stray scale numbers in code. Measure sprites by visible pixels, not by the image box.
- Everything stands on the floor: object bottom = 0, with a shadow. Nothing floats.
- **Ruler shot:** all objects in a row next to a door and an adult. Look at it before showing the build.

## 3. Physics: what you see is what collides

- **Collider = picture** (within 10 %), centres match. Targets slightly larger than visible (+10 %), hazards slightly smaller (-15 %). Turn on collider debug drawing and take a screenshot.
- Solid things are never passed through. Vase, chair, door: bounce or fall, never "flew through".
- Steering: the finger moves the object itself, response in the same frame, settle in 0.10 to 0.15 s, lean by speed. In tight spaces do not steer by turning angle: the player hits the wall at once.
- Hit: lose 25 to 40 % of speed, bounce off the normal, 60 to 100 ms hit-stop, sound and dust. Sound volume follows speed.
- Fall: gravity 9.8 x 1.5 m/s2, rotation, one or two damped bounces, then rest. No teleports.
- Light props are real rigid bodies: push = speed x mass. At most 12 live bodies. The hero's flight uses its own kinematics plus a sphere cast.
- Characters: feet touch the floor, run speed matches the stride, lean into turns, crouch before a jump. Speed up and slow down over 0.2 to 0.3 s, never instantly.
- Mass is visible: heavy things accelerate slowly and shake, light things fly away.

## 4. Acceptance: do not show the build without this

- [ ] `docs/LOGIC.md` with five answers.
- [ ] Empty hands test and master test, with numbers in the report.
- [ ] Ruler shot and collider shot.
- [ ] Automated test: nothing crosses walls, sizes equal `SizeConfig`, collider is close to the picture.
- [ ] **15-second clip** of one level: start, a mistake with a cost, a lucky moment, a win. Check it frame by frame: no passing through, no floating objects, no jumps.
- [ ] Without any text, a new player understands what to do within 5 seconds.

## Report format

Done / Not verified / Needed from you. Never write "works" unless you ran it and saw it.
