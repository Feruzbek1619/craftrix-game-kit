# Contributing

Thank you for helping. The kit is useful only if its rules are true in real games, so every change needs evidence.

## Good first contributions

- **A rule from your shipped game.** A threshold, a checklist item, a trap you hit. Open a [rule proposal](https://github.com/Feruzbek1619/craftrix-game-kit/issues/new?template=rule.yml) with the evidence, or send a pull request that edits the skill.
- **A store rejection you fixed.** Add it to "Traps" in `play-store-release` with the rejection text (remove your app's name if you prefer).
- **A translation** of a skill into Russian or Uzbek, as `SKILL.ru.md` or `SKILL.uz.md` next to the original.
- **A check for a script.** New ad log rule, new listing rule, with a test.

No git needed for text changes: open the file on GitHub, press the pencil icon, edit, then **Propose changes**.

## Rules

- One logical change per pull request.
- Evidence for every rule or number: shipped game, store rejection, official policy link, or before and after measurements.
- House style: no em or en dashes, no Unicode arrows, no emoji. Plain short sentences.
- No private data: local paths, account IDs, ad unit IDs, emails, keys.
- Scripts: Python standard library only, Python 3.11+, with tests.

## Check before sending

```bash
python3 -m unittest discover -s tests
```

CI runs the same tests on Python 3.11 and 3.13.
