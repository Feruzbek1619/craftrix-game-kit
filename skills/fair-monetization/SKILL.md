---
name: fair-monetization
description: Ads and in-app purchases for mobile games that earn without getting the account banned or players annoyed - ad placement and frequency defaults, a purchase catalog, kids (Families) rules, offline behaviour, and a script that checks an ad config or a QA ad log. Use when adding AdMob or other ads, choosing where ads show, pricing purchases, or asking "how do we earn more".
---

# Fair monetization

Choose the most profitable option **inside the rules**: store policies, privacy law, no fake traffic. A ban costs more than any revenue. Do not promise revenue until it is measured.

**Studio rules.** Also follow section "Monetization" of [`studio-rules.md`](../game-logic-first/references/studio-rules.md): corrections from shipping real games, with how often each came up.

## 1. The red line

- **Never tap your own ads.** Not once, not "to test". Ad networks ban accounts for invalid clicks, and a repeat ban is usually permanent. Do not create a second ad account to get around a ban.
- Real ads never appear on a team device. Three layers, in every new game and every update:
  1. Debug builds always request test ads.
  2. Team phones are registered as test devices.
  3. A remote "test ads" flag stays on until the release decision, and during closed testing.
- Tell every tester: "do not touch the ads". A build flag that forces test ads exists only in test builds, never in release.
- Banner never next to buttons (accidental taps) and never over content. Interstitial never at launch, never on exit, never in the middle of an action.

## 2. Formats and placement (defaults for a 16+ level game)

| Format | Where | Default rule |
|---|---|---|
| **Rewarded** (main revenue, least annoying) | x2 coins on the win screen; continue after a loss; free booster; coins on the home screen | Only when the player chooses. About 15 per day. Continue for an ad once per attempt. |
| **Interstitial** | After the win screen, on the "Next" button | From level 5 (4 to 6 by game), every 2 wins, at least 90 s apart. Not in the first 10 minutes after install, not within 120 s after a rewarded ad, not after a loss, never for buyers of "remove ads". |
| **Banner** | A free strip under the booster panel during a level, hidden in menus | From level 3 to 5, only online, never covers the field or buttons, hidden after purchase. |
| **App open** | On return to the game | From level 3, at most once per 4 minutes. |

- Tune with A/B tests of about 2 weeks. If frequency went up and D1 retention fell without revenue growth, roll back.
- In puzzles where players usually win, show the interstitial **before** the rewarded offer at the end of a level, not after.
- Measure ad pressure by **ad time per session**, not only by impressions.

**Casual apps and party games** (no levels): a single "Pro forever" product, interstitial only between rounds after "Next", never on the first day, at least 120 s apart, a replay of the same round does not count.

## 3. Purchases

Product IDs: `com.<studio>.<game>.<item>`, identical in Google Play and the App Store. One source of truth in code and in the store.

| Product | Type | Reference USD | Behaviour |
|---|---|---|---|
| `remove_ads` | one-time, non-consumable | 2.99 | Removes banner, interstitial, app open. **Rewarded stays.** Restorable. |
| `starter` | one-time | 1.99 | Coins and boosters once. |
| `coins_s / coins_m / coins_l` | consumable | 0.99 / 4.99 / 9.99 | Granted once per order, idempotent. |
| `unlock` | one-time | varies | Characters or worlds forever. |
| `vip` | subscription | 2.99 to 4.99 / month | Only when there is a real daily loop. |

- A part never costs more than the whole. Currency bundles are multiples of item prices.
- **Restore purchases** in the shop and in settings.
- A parent gate before every purchase in games kids may play.
- Server-side receipt check. Purchase states: pending, success, failed, cancelled, restored.
- Regional pricing: Central Asia often converts better at 1.99 than at 4.99. Check the store's default currency when creating products.
- Show the paywall when the player hits a limit and in settings. Never at launch and never instead of a celebration.

### Offline

The game is fully playable offline: coins buy boosters, no "internet required" dialogs, ad buttons hidden offline, rewarded is never mandatory. Analytics events queue and send later.

## 4. Audience: 16+ or kids

- **General 16+** (most puzzles): normal ads, personalization only after consent (UMP), advertising ID kept. Simpler and more profitable.
- **Kids or mixed (Google Play Families):** no personalization, child-directed treatment, ad content rating G, remove the advertising ID, only Families-certified ad SDKs, no interstitial at launch, no app open ads, parent gate on purchases and external links, no subscriptions, no paid user acquisition. Interstitial from level 15, every 3 wins, at least 180 s apart. If the art looks childish, the store may treat the game as a kids game: decide the audience before choosing the art style.

## 5. Check it with the script

```bash
python3 scripts/ad_policy_check.py ads.json                  # check an ad config against the profile floors
python3 scripts/ad_policy_check.py ads.json --log qa_ads.jsonl  # replay a QA session log
```

The path is relative to this skill's folder. Python 3.11+, no dependencies. Exit code 1 means violations. Profiles: `levels` (default), `app`, `kids`. Config and log formats are documented at the top of the script.

The log replay catches what reviews miss: an interstitial right after a loss, two ads 40 s apart, an ad after "remove ads" was bought, an ad before the first-session grace period ended.

## 6. After launch

- Retention reference (all genres, 2025): D1 median about 22 %, top quarter above 30 %; D7 about 4 %; D30 about 0.7 %. Puzzles run higher: D1 about 28 to 32 %, D7 about 9 to 12 %.
- ARPDAU reference: ads only about $0.03 to $0.08; hybrid with purchases about $0.15 to $0.50 (rough, one source).
- Early ARPU in puzzles is misleading. Watch the LTV of later cohorts.

## Sources

- AdMob invalid activity: https://support.google.com/admob/answer/2753860
- AdMob banner and interstitial placement: https://support.google.com/admob/answer/6201362 , https://support.google.com/admob/answer/6275345
- Google Play Families policy: https://support.google.com/googleplay/android-developer/answer/9893335
- Retention benchmarks: https://gamedevreports.substack.com/p/gameanalytics-mobile-and-pc-game
- ARPDAU benchmarks: https://blog.playio.co/arpdau-benchmarks-mobile-games
