# Studio rules from real shipping

Corrections a studio owner had to give agents again and again while shipping a series of mobile games. Each rule says how often it came up ("Seen") across about 5000 messages and 160 working sessions. The more often it was said, the less an agent should need to be told.

Where a rule here and the skill text disagree, the stricter one wins.

## Game logic first (`game-logic-first`)

### References before the first build

- Before building a game, play 3 to 5 top games of the same kind (store, browser playables, gameplay videos). Write down what they do for levels, transitions, rewards and polish, and reach that level before showing a build. *Seen: 31, the most repeated correction of all.*
- When the owner names a reference game, copy its structure and flow exactly (menu, level select, transition between levels, reward screen with stars), then add the studio's own characters and twist. Never invent a flat style when the references are 3D or richly animated. *Seen: 12.*
- Build a new game inside the shell of a finished studio game (palette, lighting, menu, level select) instead of a new shell. When porting an older version, carry over its style and logic first. *Seen: 6.*
- Never rework a working base template: do not remove or rename its buttons or change their logic unless asked. *Seen: 4.*
- Finish two games completely before starting the next two. Many half-made games are worth less than two shipped ones. *Seen: 6.*

### Play and content

- Variety of special pieces and boosters (for example area, freeze, explode). Three kinds are too few and the game gets boring. *Seen: 3.*
- The first level shows a hint with a finger pointer. The test: if the owner cannot tell how to play in 5 seconds, it fails. *Seen: 4.*
- Characters visibly do what the scene says: the flag is in the hand, legs are visible, poses are checked in motion, frame by frame. *Seen: 4.*
- Objects are easy to recognise and the background never competes with them: no busy backgrounds, no decor flying in front of play objects. *Seen: 4.*
- A build that feels raw gets effects before it is shown: appear animations, particles, idle motion. Compare it side by side with a video of a top game first. *Seen: 11.*
- Question and task packs have 300 or more items, written as a native speaker would say them, split by theme, with a choice of round length (20, 30, unlimited). *Seen: 8.*
- Categories respect the player: content meant for one age, gender or relationship status is a separate pool the player chooses, never mixed in. *Seen: 3.*
- Hidden-role party games: rules text for every role in every language, one elimination does not end the game, roles are revealed at the end. *Seen: 3.*

## Screens (`mobile-screen-check`)

- Do not hand-draw icons, fonts, effects or sounds when a licence-clean library or the studio's own asset base has them. *Seen: 8.*
- Icons only where they help, from one set, none cropped. When the owner points at a wrong icon, remove it in every game at once, not in one. *Seen: 7.*
- Screen and card transitions look modern; never ship the framework's default transition. Take one from an animation library or a top-app reference. *Seen: 5.*
- Short, professional UI copy. Long category and card names look amateur on a phone: shorten the words first, shrink the font last. *Seen: 6.*
- Cards and tiles in one grid have the same size and the same image size. *Seen: 3.*
- Agents miss design errors. Every review names interface details (buttons, spacing, fonts, cropped items), not only logic, and the layout check runs on all games after each batch of changes. *Seen: 9.*

## Engineering (`mobile-game-engineering`)

- When the reference is a real 3D game, build it in an engine editor with ready assets and as little custom code as possible. A 2D version is fine when 3D would freeze the device. *Seen: 6.*
- Static backgrounds are generated 2D images, not real-time 3D: they look richer and weigh less. Real-time 3D needs real materials, gloss and floor, as in the references. *Seen: 10.*
- Sound: calm, pleasant effects and real music tracks; no harsh synth placeholders or scary tones; licence-clean sources only. Fewer, better sounds beat a large pack. Review every screen with the sound on. *Seen: 9.*
- New levels, questions and sounds arrive through an admin panel or remote config, never through a new build. Leave empty slots for art the owner uploads, and re-check the card, image and cover links after upload. *Seen: 25.*
- One folder, one repository path, one session, one admin entry and one server folder per game. Never mix assets, names or icons between games. *Seen: 8.*
- Players' personal data stays on servers in the country where the law requires it; other projects never point at that server. *Seen: 4.*
- Before an APK, show the build in a simulator; then give the owner an APK of every finished game for a real phone. Test Android even when iOS looked fine. Hand-play chosen levels (the first, a middle one, the last of each world), not only the launch. *Seen: 25.*
- Use the cheapest capable agent for repetitive checks (tapping every button, play-throughs) and the strongest one for design and logic. The report says which agent did which check. *Seen: 15.*

## Retention (`retention-loop`)

- Content volume at launch: 20 to 30 levels per world; a new world changes background and objects; every update adds levels and difficulty; more characters and backgrounds over time. "Too few levels" is a repeated complaint. *Seen: 12.*
- The level select shows locked levels as visibly locked, never hidden, and every completed level can be replayed. A level opens only after the previous one is done. *Seen: 3.*

## Monetization (`fair-monetization`)

- The first store submission is ads only: no purchase code, no paid features. Purchases come in a later update, so billing review never blocks the first release. Never mention a paid version that is not connected. *Seen: 5.*
- The free version shows what the paid option gives (limited swaps or hints visible), so players see its value before the shop. *Seen: 2.*
- General, adult and kids versions are separate apps with their own theme, not one app with a switch. *Seen: 5.*
- Ads do not show after approval: run a fixed checklist before guessing. Ad account active, app linked to the store listing, test flag off in the config, child-directed flag, app approved in the ad network, fill rate. *Seen: 5.*
- On approval day: link the ad network app, switch to real ads, enable the store button on the landing page. Then audit all published games for working real ads in one pass. *Seen: 30.*

## Store release (`play-store-release`)

- Reuse the exact filing recipe (listing structure, assets, declarations, order of steps) of the game the store approved fastest. *Seen: 4.*
- Before release, check the build shows this game's own name, icon, package data and content, never leftovers from a template or another game, and that the newest icon is in the bundle. *Seen: 5.*
- Every game has a privacy-policy button in the app and a privacy page per product on the studio domain. A utility app is filed as an app, not a game. *Seen: 4.*
- Screenshots and feature graphics for every shipped language and both platforms, in real phone frames, after studying the screenshot layout of the top-downloaded games. *Seen: 14.*
- The title uses words people really search for in the target market; write the subtitle too. *Seen: 4.*
- Read the store console every day. After a rejection such as "the game does not open", reproduce it on the cheapest phone, fix and resubmit. *Seen: 8.*
- Each game has its own landing page entry with screenshots, texts and a store button that says "coming soon" until approval. *Seen: 12.*
- A short teaser of real gameplay for every game as soon as the build is ready, in several variants for paid tests; paid promotion starts with the best one or two games only. *Seen: 6.*
- The loading screen is themed and part of the brand, never a plain spinner. *Seen: 2.*
- Check the commercial-use licence of every free character, animation or model and list it in the credits. *Seen: 2.*
