---
name: play-store-release
description: Ship a mobile game to Google Play without rejections - current platform requirements, the release order from signed AAB to review, store graphics sizes, listing text rules, a listing checker script, and the traps that caused real rejections. Use when a game is finished and needs an AAB, a store page, Data safety and content rating forms, or submission for review.
---

# Google Play release

**Studio rules.** Also follow section "Store release" of [`studio-rules.md`](../game-logic-first/references/studio-rules.md): corrections from shipping real games, with how often each came up.

## 1. What an agent may do, and where it stops

An agent may build, test, prepare graphics and texts, and fill drafts. **Stop and hand over to the human for:**
- passwords, sign-in, captchas, payment profiles, legal declarations;
- **sending the app for review and publishing**: only after an explicit "yes" in the conversation;
- pushing to branches that deploy servers or websites.

Never open signing keys, keystore passwords or `.env` files: the build reads them itself. Never print secrets in chat. Do not upload a new build while the previous one is still in review.

## 2. Requirements (check the linked pages, they change yearly)

- **Target API level** of the current year for new apps and updates (API 36 in late 2026).
- **Play Billing Library** at a supported major version (8+ in late 2026).
- **16 KB memory pages** support for native code; third-party native plugins usually block it. Check in App bundle explorer.
- Portrait games: declare `android.hardware.screen.portrait` as `required=false`, or the game is hidden from some devices.
- **New personal developer accounts:** a closed test with 12 testers for 14 days in a row before production.
- **Data safety** is required for every track except internal. Include what your ad SDK collects (IP, interactions, diagnostics, device IDs) and purchases. A privacy policy URL that mentions ads and purchases.
- **Audience and rating:** the IARC questionnaire and target audience. Choosing child ages turns on Families rules (see `fair-monetization`).
- **Pre-launch report** arrives after uploading to a test track. Read it every time; fix small tap targets and contrast.

## 3. Release order

1. **No white screen at launch:** a loading screen with the background colour and logo from the first frame. Check on a real Android build.
2. **Version:** version name, version code +1 for every AAB, iOS build number. Android package = iOS bundle ID.
3. **Originality:** every image, model, sound and font has a line in `CREDITS.md`. No foreign names, logos or frames.
4. **Upload key and signed AAB.** Check free disk space before building (at least 10 GB). Test ads stay on until the release decision.
5. **Test APK on an emulator and a weak device:** cold start, consent dialog, test ads of every format, purchases in test mode.
6. **Ad network:** app and ad units created, IDs in the build and in your remote config. Wrong app ID = white screen on the consent dialog.
7. **Remote config / backend:** the app entry, ad settings with real unit IDs, economy, products.
8. **Landing page:** game page, images, privacy policy, a store button ("coming soon" until live). `app-ads.txt` on the developer website.
9. **Play Console:** app, listing texts, icon, feature graphic, screenshots, category, contacts, policy, audience, rating, ads declaration, purchases, Data safety.
10. **Send for review:** only on the human's yes. After release: link the store in the ad network, turn products on.
11. **Release folder:** AAB, test APK, icon, feature graphic, screenshots per language, listing texts, ad unit IDs.

## 4. Store graphics

- **Icon 512x512:** one large face or object, saturated gradient, thick dark rim, no text, readable at 48 px.
- **Feature graphic 1024x500:** logo and title in the centre, about 15 % margin on each side (edges get cropped).
- **Screenshots 1080x1920, 6 to 8, per language:** real gameplay frames, a 2-line caption on top, one font family.
- **Video** (optional): 15 to 30 s of real gameplay.

## 5. Listing texts

- **Title at most 30 characters.** Studio format "Name - benefit" with a hyphen, not a colon: "Arrow Blocks 3D - Tap Out".
- **Short description at most 80**, the benefit in plain words. **Full description at most 4000**: the strongest lines first, a short "why you will like it" list, no keyword stuffing, do not repeat the short description.
- Google Play metadata policy: no ranking or promo words in the title ("best", "top", "#1", "free", "sale"), no emoji, no repeated special characters, no ALL CAPS unless it is the brand.
- Public IDs and the name are final before the first upload: the package name can never change.
- Store listing experiments: one element at a time (icon, first screenshot, feature graphic), at least a week each.

Check the texts before pasting them into the console:

```bash
python3 scripts/check_listing.py store/LISTING.md
python3 scripts/check_listing.py store/listing.json --strict   # warnings fail too
```

The path is relative to this skill's folder. Python 3.11+, no dependencies. Exit code 1 means errors. Formats are documented at the top of the script.

## 6. Traps that caused real rejections

- Vulkan hung the menu on cheap phones, and the store rejected the game as "does not open". Test on a weak emulator with software rendering.
- A wrong ad network app ID gave a white screen on the consent dialog.
- The "not available on all devices: screen.portrait" warning: fix the manifest feature.
- Product prices default to the account's local currency: switch to USD when creating products, check the decimal separator.
- AAB upload through browser automation fails above about 10 MB: upload by hand or split and reassemble with a checksum.

## Sources

- Target API: https://developer.android.com/google/play/requirements/target-sdk
- Billing Library deprecation: https://developer.android.com/google/play/billing/deprecation-faq
- 16 KB page size: https://android-developers.googleblog.com/2025/05/prepare-play-apps-for-devices-with-16kb-page-size.html
- 12 testers for 14 days: https://support.google.com/googleplay/android-developer/answer/14151465
- Data safety: https://support.google.com/googleplay/android-developer/answer/10787469
- AdMob data disclosure: https://developers.google.com/admob/android/privacy/play-data-disclosure
- Pre-launch report: https://support.google.com/googleplay/android-developer/answer/9842757
- Listing metadata and graphics: https://support.google.com/googleplay/android-developer/answer/13393723 , https://support.google.com/googleplay/android-developer/answer/1078870
- Store listing experiments: https://support.google.com/googleplay/android-developer/answer/6227309
