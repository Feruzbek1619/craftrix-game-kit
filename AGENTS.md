# AGENTS.md

Instructions for AI coding agents (Claude Code, Codex, Cursor, Gemini CLI and others) working **on** this repository or **using** its skills.

## Using the kit in a game project

- Skills are in `skills/<name>/SKILL.md`. Read the one whose description matches the task.
- Before coding a new mechanic, follow `game-logic-first` and write `docs/LOGIC.md`.
- Before showing any build, follow `mobile-screen-check`.
- When ads change, run `skills/fair-monetization/scripts/ad_policy_check.py` on the ad config and on a QA ad log, and report the result.
- Before pasting store texts, run `skills/play-store-release/scripts/check_listing.py`.
- Never tap real ads, never enter passwords, never send an app for review or publish it without an explicit "yes" from the human in the conversation.
- Report as Done / Not verified / Needed from you. Say "works" only after running it.

## Working on this repository

- Scripts stay dependency-free (Python standard library, Python 3.11+).
- House style: no em or en dashes, no Unicode arrows, no emoji in skills and docs. The test checks it.
- No private data: no local paths, account IDs, ad unit IDs, emails or keys.
- After any change run:
  ```bash
  python3 -m unittest discover -s tests
  ```
- Every new rule or number needs evidence: a shipped game, a store rejection, an official policy page, or measured numbers.
- Respect [`SCOPE.md`](SCOPE.md). Add a line to `CHANGELOG.md` for user-visible changes.
