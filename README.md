<p align="center">
  <img src="assets/social-preview.png" alt="Craftrix Game Kit" width="720">
</p>

<p align="center">
  <b>How a small studio ships mobile games with AI agents.</b><br>
  Skills for Claude Code, Codex, Cursor and Gemini CLI: game logic before code, screen checks, fair ads, retention, Google Play release.
</p>

<p align="center">
  <a href="README.ru.md">Русский</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

AI agents write game code fast. They also ship games nobody understands, screens with text cut in half, interstitials right after a loss, and store listings that get rejected. These skills are the written standards of [Dasta Creative](https://play.google.com/store/apps/developer?id=Dasta+Creative), a studio from Uzbekistan with 20 published games and apps, turned into instructions an agent follows and scripts it runs.

## Before and after

| Without the kit | With the kit |
|---|---|
| Agent starts with art and effects | `docs/LOGIC.md` with five answers first, empty hands test, master test |
| "Objects look random" | One metre scale, a ruler shot, colliders that match the picture |
| Text cut off in Russian, buttons 40 dp | Spacing and type tables, every screen x language x 3 sizes, before and after sheet |
| Interstitial after a loss, 40 s apart | `ad_policy_check.py` replays a QA ad log and fails the build |
| "Best Free Puzzle!!!" title, rejected | `check_listing.py` catches length, promo words, emoji, stuffing |
| Corrupt save crashes launch forever | Atomic write, backup slot, `.bad` copy and clean start |

## Install

**Claude Code** (plugin):

```
/plugin marketplace add Feruzbek1619/craftrix-game-kit
/plugin install craftrix-game-kit@craftrix-game-kit
```

**Any other agent:** clone the repo and point the agent to [`AGENTS.md`](AGENTS.md), or copy the folders from `skills/` into your agent's skills directory.

## What is inside

| Skill | Use it when |
|---|---|
| [`game-logic-first`](skills/game-logic-first/SKILL.md) | Before coding a mechanic or showing a build. Five answers, sizes in metres, physics that matches the picture. |
| [`mobile-screen-check`](skills/mobile-screen-check/SKILL.md) | Before any build is shown. Spacing, seven type sizes, element sizes, capture every screen. |
| [`fair-monetization`](skills/fair-monetization/SKILL.md) | Adding ads or purchases. Placement defaults, kids rules, the ad log checker. |
| [`retention-loop`](skills/retention-loop/SKILL.md) | Writing the design doc. Four return reasons, the thing players hold on to, honest Pro pricing. |
| [`play-store-release`](skills/play-store-release/SKILL.md) | The game is finished. Requirements, 11-step release order, graphics sizes, listing checker. |
| [`mobile-game-engineering`](skills/mobile-game-engineering/SKILL.md) | Writing gameplay or UI code. 5 ms logic budget, lifecycle, crash-proof saves, QA matrix. |

Every skill also links its section of [`studio-rules.md`](skills/game-logic-first/references/studio-rules.md): 45 corrections a studio owner had to repeat while shipping real games (references first, content volume, sound, ads on approval day, store filing), each with how often it came up.

## Scripts

Python 3.11+, standard library only.

```bash
# Ad config and QA ad log against fair-ad floors (profiles: levels, app, kids)
python3 skills/fair-monetization/scripts/ad_policy_check.py ads.json --log qa_ads.jsonl

# Google Play listing texts before pasting them into the console
python3 skills/play-store-release/scripts/check_listing.py store/LISTING.md
```

Try them on the files in [`examples/`](examples/):

```
$ python3 skills/fair-monetization/scripts/ad_policy_check.py examples/ads.json --log examples/qa_ads.jsonl
ERROR [inter-after-loss] event 8 (t=790s): interstitial shown after a loss
FAIL: 1 error(s), 0 warning(s)

$ python3 skills/play-store-release/scripts/check_listing.py examples/LISTING.md
ERROR en-US [promo] title has ranking or promo words: best, free
ERROR en-US [special] title repeats special characters
WARN en-US [title-format] title uses a colon; the studio format is 'Name - benefit'
WARN en-US [repeat-short] full description starts by repeating the short description
WARN en-US [keyword-stuffing] 'arrows' appears 11 times in the full description
FAIL: 2 locale(s), 2 error(s), 3 warning(s)
```

## Rules the kit is built on

- **Logic before art.** While level 1 is not interesting, nothing gets polished.
- **Never tap your own ads.** Test ads on every team device, in three layers.
- **The human presses "publish".** Agents prepare everything; review submission, passwords and payments stay with a person.
- **"Works" only after running it.** Reports are Done / Not verified / Needed from you.

## Roadmap

- [ ] Unity and Flutter snippets: test-ad guard, atomic save, ad log writer
- [ ] App Store release skill
- [ ] Level difficulty curves and playtest checklist
- [ ] Translations of the skills into Russian and Uzbek

Have a rule that worked in your shipped game? Open a [rule proposal](https://github.com/Feruzbek1619/craftrix-game-kit/issues/new?template=rule.yml) with the evidence.

## Author

**Feruzbek Otaqulov**, product designer and founder of Dasta Creative.
[GitHub](https://github.com/Feruzbek1619) · [Telegram](https://t.me/ustozferuz) · [LinkedIn](https://www.linkedin.com/in/feruzbek-otaqulov-a77213224/) · [Games on Google Play](https://play.google.com/store/apps/developer?id=Dasta+Creative)

Also by the author: [Tilmoch](https://github.com/Feruzbek1619/tilmoch), localization skills for Central Asian languages.

MIT License.
