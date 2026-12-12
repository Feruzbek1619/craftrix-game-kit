---
name: retention-loop
description: Design why players come back to a mobile game or casual app - four return reasons (now, tomorrow, this week, this month), a long path, one thing players hold on to, collections, sharing, and honest "Pro forever" pricing. Use when writing a game design doc, before the first APK, and when someone says "people play once and leave", "why would they come back", "D1 is low".
---

# Retention loop

Build the first day together with the answer to "why tomorrow?". A game that is fun once and has no reason to return is not finished.

**Studio rules.** Also follow section "Retention" of [`studio-rules.md`](../game-logic-first/references/studio-rules.md): corrections from shipping real games, with how often each came up.

## 1. Four return reasons, as a table in the design doc

| When | Reason to open the game | Example |
|---|---|---|
| **Now** | the next round is one tap away and slightly different | new board, new opponent, a near miss to beat |
| **Tomorrow** | something waits that did not exist today | a daily puzzle, a streak, a debt to pay back, a diary entry |
| **This week** | a goal that takes several sessions | a chapter, a weekly title, a collection row to complete |
| **This month** | a long goal with visible progress | 100 fights, 40 evenings, a house to build, a belt to earn |

No row in this table means no reason to return. Fill all four before coding the meta layer.

## 2. Rules

- **A long path:** chapters with a new rule each, not the same levels made harder.
- **One thing players hold on to:** a belt, a streak, a house, a diary. Visible on the home screen.
- **Collections and rewards** with silhouettes of the locked items, so the player sees what is missing.
- **Share as a picture:** a 1080x1920 image of the result, made for stories and messengers. Nothing to type, no account needed.
- **Two players on two phones:** a code passed through the share sheet works without a server.
- **Feeling on every touch:** motion, sound and vibration. The result is chosen fairly before the animation starts. 60 frames per second, and everything respects "reduce motion".
- **Content in hundreds** and in many languages from the start. Thin content kills retention faster than missing features.

## 3. Money that does not break retention

- **One product: "Pro forever"**, 2.99 to 4.99 USD; in lower-income regions 1.99 often converts better. No subscription unless there is a real daily loop. The price is a single constant in code, the release build shows the store price.
- **Try for free:** the first locked item in full, or Pro for 24 hours after the first moment of joy. By a button, no card required.
- **Two videos to unlock:** one button "Watch video, 1 of 2". The counter never expires, unlocked stays unlocked.
- Show Pro when the player hits a limit and in settings. Never at launch, never instead of a celebration.
- A full-screen ad only between rounds after "Next": never on the first day, never closer than 120 s, a replay does not count, never at launch, before the result or mid-game. See `fair-monetization` for floors and the ad log checker.

## 4. Settings every game has

Pro, language in one row, sound, vibration, reduce motion, restore purchases, erase data, licenses.

## 5. Measure

Retention D1, D7, D30, session length, sessions per day, share rate, how many players reach the "this week" goal. Compare with the reference numbers in `fair-monetization`. Change one thing at a time.

## Done

- [ ] Return reasons table with all four rows in the design doc.
- [ ] The thing players hold on to is on the home screen.
- [ ] Collection with locked silhouettes.
- [ ] Share picture 1080x1920 works offline.
- [ ] Pro appears only at a limit and in settings.
