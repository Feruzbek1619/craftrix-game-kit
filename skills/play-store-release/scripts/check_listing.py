#!/usr/bin/env python3
"""Check Google Play listing texts before pasting them into Play Console.

Markdown format (one block per locale):

    # en-US
    ## Title
    Arrow Blocks 3D - Tap Out
    ## Short description
    Tap the arrows in the right order and clear the board.
    ## Full description
    ...

JSON format:

    {"en-US": {"title": "...", "short": "...", "full": "..."}, "ru-RU": {...}}
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass

LIMITS = {"title": 30, "short": 80, "full": 4000}
SECTION_NAMES = {"title": "title", "short description": "short", "full description": "full"}

# Store performance, ranking and promo words (Google Play metadata policy), per language.
PROMO_WORDS = {
    "en": ["best", "top", "#1", "no. 1", "number one", "free", "sale", "discount", "cheap", "hot", "new"],
    "ru": ["лучший", "лучшая", "лучшее", "топ", "№1", "бесплатно", "бесплатная", "бесплатный", "скидка", "распродажа"],
    "uz": ["eng yaxshi", "bepul", "chegirma", "top"],
    # Use explicit rankings: "топ" alone can mean a group in Kazakh or a ball in Kyrgyz.
    "kk": ["ең үздік", "ең жақсы", "тегін", "топ-10", "топ 10", "жеңілдік", "жаппай сатылым"],
    "ky": ["эң мыкты", "акысыз", "бекер", "топ-10", "топ 10", "арзандатуу", "акция"],
    "tg": ["беҳтарин", "ройгон", "топ-10", "топ 10", "тахфиф", "аксия"],
}
EMOJI = re.compile("[%s-%s%s-%s%s-%s%s]" % tuple(chr(c) for c in (0x1F300, 0x1FAFF, 0x2600, 0x27BF, 0x2B00, 0x2BFF, 0xFE0F)))
REPEATED_SPECIAL = re.compile(r"([!?*.$#~])\1{1,}")
WORD = re.compile(r"[^\W\d_]{4,}", re.UNICODE)
STOP = {"that", "this", "with", "your", "from", "have", "will", "they", "what", "when", "into", "more",
        "game", "games", "level", "levels", "play", "игра", "игры", "уровень", "уровни", "чтобы", "этот"}


@dataclass
class Finding:
    level: str
    locale: str
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.level} {self.locale} [{self.code}] {self.message}"


def parse_markdown(text: str) -> dict[str, dict[str, str]]:
    listings: dict[str, dict[str, str]] = {}
    locale = field = None
    buf: list[str] = []

    def flush():
        if locale and field:
            listings.setdefault(locale, {})[field] = "\n".join(buf).strip()

    for line in text.splitlines():
        if line.startswith("# "):
            flush()
            locale, field, buf = line[2:].strip(), None, []
        elif line.startswith("## "):
            flush()
            field, buf = SECTION_NAMES.get(line[3:].strip().lower()), []
        else:
            buf.append(line)
    flush()
    return listings


def load(path: str) -> dict[str, dict[str, str]]:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if path.endswith(".json"):
        return json.loads(text)
    return parse_markdown(text)


def promo_hits(text: str, locale: str) -> list[str]:
    lang = locale.split("-")[0].lower()
    words = list(dict.fromkeys(PROMO_WORDS["en"] + PROMO_WORDS.get(lang, [])))
    low = text.lower()
    hits = []
    for w in words:
        if w.startswith("#") or w.startswith("№"):
            if w in low:
                hits.append(w)
        elif re.search(rf"(?<![\w]){re.escape(w)}(?![\w])", low):
            hits.append(w)
    return hits


def check_locale(locale: str, data: dict[str, str]) -> list[Finding]:
    out: list[Finding] = []
    add = lambda lvl, code, msg: out.append(Finding(lvl, locale, code, msg))

    for field, limit in LIMITS.items():
        value = (data.get(field) or "").strip()
        if not value:
            add("ERROR", "empty", f"{field} is empty")
            continue
        if len(value) > limit:
            add("ERROR", "length", f"{field} is {len(value)} characters, limit {limit}")

    title = (data.get("title") or "").strip()
    short = (data.get("short") or "").strip()
    full = (data.get("full") or "").strip()

    for field, value, level in (("title", title, "ERROR"), ("short", short, "WARN")):
        hits = promo_hits(value, locale)
        if hits:
            add(level, "promo", f"{field} has ranking or promo words: {', '.join(hits)}")
        if EMOJI.search(value):
            add("ERROR", "emoji", f"{field} has emoji")
        if REPEATED_SPECIAL.search(value):
            add("ERROR", "special", f"{field} repeats special characters")

    caps = [w for w in re.findall(r"[^\W\d_]+", title) if len(w) > 4 and w.isupper()]
    if caps:
        add("WARN", "caps", f"title has ALL CAPS words: {', '.join(caps)} (allowed only for a brand)")
    if ":" in title:
        add("WARN", "title-format", "title uses a colon; the studio format is 'Name - benefit'")

    if short and full and full.lower().startswith(short.lower()[:40]):
        add("WARN", "repeat-short", "full description starts by repeating the short description")

    counts = Counter(w.lower() for w in WORD.findall(full))
    total = sum(counts.values())
    for word, n in counts.most_common(5):
        if word in STOP:
            continue
        if n > 6 and total and n / total > 0.03:
            add("WARN", "keyword-stuffing", f"'{word}' appears {n} times in the full description")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check Google Play listing texts.")
    parser.add_argument("path", help="LISTING.md or listing.json")
    parser.add_argument("--strict", action="store_true", help="warnings also fail")
    args = parser.parse_args(argv)

    listings = load(args.path)
    if not listings:
        print("ERROR no locales found (expected '# en-US' headings or a JSON object)")
        return 1
    findings = [f for loc, data in listings.items() for f in check_locale(loc, data)]
    for f in findings:
        print(f)
    errors = sum(f.level == "ERROR" for f in findings)
    warns = len(findings) - errors
    print(f"{'OK' if not errors else 'FAIL'}: {len(listings)} locale(s), {errors} error(s), {warns} warning(s)")
    return 1 if errors or (args.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
