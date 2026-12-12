---
name: mobile-game-engineering
description: Engineering rules for mobile games and apps on any stack (Unity, Flutter, Godot, native, React Native) - a 5 ms logic budget per frame, nothing blocking the main thread, no allocations in hot paths, lifecycle and backgrounding, crash-proof saves, and the QA matrix before release. Use when writing gameplay or UI code, reviewing performance, handling pause and resume, or designing save files.
---

# Mobile game engineering

Ask before writing any gameplay or UI code: "will this hold 60 fps on a three-year-old mid-range Android?" If unclear, say so before generating, not after. A feature that runs at 40 fps is a bug.

**Studio rules.** Also follow section "Engineering" of [`studio-rules.md`](../game-logic-first/references/studio-rules.md): corrections from shipping real games, with how often each came up.

## 1. Frame budget

| Target | Frame | Game logic + input + UI state on the main or game thread |
|---|---|---|
| 60 Hz | 16.67 ms | **at most 5 ms** |
| 90 Hz | 11.1 ms | at most 5 ms (aim for 3) |
| 120 Hz | 8.33 ms | at most 5 ms (aim for 2.5) |

Working target for the whole frame: 12 ms at 60 Hz, leaving room for thermal throttling. Anything longer is split across frames or moved off the main thread.

## 2. Never on the main thread

- Synchronous network, disk or database access, large JSON parsing, image decoding, crypto, synchronous preference commits.
- Blocking waits: `runBlocking`, `Future.get`, `Thread.join`, semaphores, `DispatchQueue.main.sync`.
- Heavy SDK initialization at app start.
- Synchronous loading of models, textures, shaders or audio banks.

## 3. Hot paths allocate nothing

Hot path = anything called every frame or on every input or scroll event: `Update`, `_process`, `build`, gesture handlers, list item builders.

- No new objects, closures, string concatenation, LINQ or boxing there.
- Cache references once (`GetComponent` in `Awake`, `get_node` in `_ready`).
- **Pool** everything that spawns often: projectiles, particles, floating texts, list cells.
- UI updates on data change, not every frame. Setting a label's text every frame is forbidden.
- Lazy lists only, with stable keys. Decode images at display size. Under 100 draw calls per frame; atlases, batching, instancing. No stacked full-screen transparent layers.

## 4. Lifecycle

The OS may freeze or kill the app in the background without calling any callback. **Save when going to the background, not on exit.** Exit callbacks are not guaranteed on mobile.

When going to the background:
1. Pause the simulation; show the pause menu on return (except turn-based and idle games).
2. Save progress atomically (section 5).
3. Stop or duck audio, release audio focus.
4. Stop sensors, camera, vibration, timers, animation loops.
5. Reset unfinished gestures (otherwise a button stays "stuck" after return).
6. Flush buffered analytics.

On return:
- Game timers use monotonic clocks, not wall time. Rewards tied to real time do not trust the device clock.
- Never feed a huge delta to the simulation: clamp it (for example to 100 ms) or reset the accumulator.
- The GPU context may be lost: recreate resources.
- Permissions may have been revoked: check again.

Test with "Don't keep activities", killing the process in the background, rotation and theme change. "Launched and it works" is not a test.

## 5. Saves that never brick the game

- **Atomic write:** write a temp file, flush, rename over the main file. Never overwrite the main file in place.
- **Backup slot:** keep the previous valid save and load it if the main one fails validation.
- **Corrupt save:** copy it aside (for example `save.bad`) and start clean. A broken save must never crash the launch forever.
- **Schema version** in every save, with tested migrations from version N to N+1.
- **Integrity:** HMAC over the data, key in Android Keystore or iOS Keychain, never in code. On mismatch load the backup, do not crash.
- Anything with real value (paid currency, purchases, leaderboards) is authoritative on a server. Local protection only raises the cost of cheating.
- Tokens and keys live in Keychain or Keystore, never in plain preferences, files or logs.

## 6. Game systems

- Prices, rewards and progression curves in config (remote config with bundled defaults), not in code.
- No dark patterns: no loot boxes without published odds, no fake scarcity timers, no threats of losing progress.
- Analytics events named `object_action` (`level_completed`, `shop_opened`), no personal data in parameters, sent in batches.
- All strings in resources with placeholders. Never build sentences by concatenation. Fonts cover every target language.
- Game logic is deterministic and testable without the engine: fixed step, injected time and random seed.

## 7. Before release

QA matrix:
- A low-end Android (2 to 3 GB RAM), a mid-range one, a flagship; the oldest supported iPhone.
- Cold start, process death, background and return during gameplay and during a purchase, rotation, split screen.
- No network, bad network, network change mid-session.
- The longest language, font scale 200 %, dark theme, reduce motion.
- 30 minutes of continuous play: frame time, temperature, memory does not grow.
- Purchases in sandbox: success, cancel, pending, restore.

Release gate:
- Crash-free users at least 99.5 % on the closed track before widening the rollout.
- Release build checked after code shrinking, not only debug.
- Staged rollout, crash and ANR monitoring.
- Publishing to a store is irreversible: an agent never does it without an explicit human command.

## Report format

Measure first, optimize second. Every optimization comes with before and after numbers from a release build on a real target device. Report as Done / Not verified / Needed from you.
