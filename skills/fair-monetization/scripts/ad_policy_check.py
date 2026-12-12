#!/usr/bin/env python3
"""Check a mobile game's ad config, and optionally a QA ad log, against fair-ad floors.

Config (JSON), every field optional:
{
  "profile": "levels" | "app" | "kids",
  "interstitial": {"enabled": true, "start_level": 5, "every_n_wins": 2,
                   "min_interval_s": 90, "grace_minutes": 10,
                   "after_rewarded_gap_s": 120, "after_loss": false, "at_launch": false},
  "rewarded": {"daily_cap": 15, "required": false},
  "banner": {"enabled": true, "covers_gameplay": false},
  "app_open": {"enabled": true, "start_level": 3, "min_interval_s": 240},
  "remove_ads_keeps_rewarded": true,
  "personalized": true
}

Log (JSON Lines), one event per line, "t" = seconds since install:
{"t": 0, "type": "launch"}
{"t": 95, "type": "level_win", "level": 5}
{"t": 97, "type": "interstitial"}
Event types: launch, level_win, level_loss, interstitial, rewarded, app_open, remove_ads_purchased.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass

PROFILES = {
    "levels": {"start_level": 4, "every_n_wins": 2, "min_interval_s": 90, "grace_minutes": 10,
               "after_rewarded_gap_s": 120, "app_open_interval_s": 240, "app_open_allowed": True,
               "rewarded_cap_max": 20},
    "app": {"start_level": 0, "every_n_wins": 1, "min_interval_s": 120, "grace_minutes": 24 * 60,
            "after_rewarded_gap_s": 120, "app_open_interval_s": 240, "app_open_allowed": True,
            "rewarded_cap_max": 20},
    "kids": {"start_level": 15, "every_n_wins": 3, "min_interval_s": 180, "grace_minutes": 10,
             "after_rewarded_gap_s": 120, "app_open_interval_s": 0, "app_open_allowed": False,
             "rewarded_cap_max": 20},
}

DEFAULTS = {
    "interstitial": {"enabled": True, "start_level": 5, "every_n_wins": 2, "min_interval_s": 90,
                     "grace_minutes": 10, "after_rewarded_gap_s": 120, "after_loss": False,
                     "at_launch": False},
    "rewarded": {"daily_cap": 15, "required": False},
    "banner": {"enabled": True, "covers_gameplay": False},
    "app_open": {"enabled": True, "start_level": 3, "min_interval_s": 240},
}

LAUNCH_WINDOW_S = 10


@dataclass
class Finding:
    level: str  # ERROR or WARN
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.level} [{self.code}] {self.message}"


def merged(config: dict) -> dict:
    out = {k: dict(v) for k, v in DEFAULTS.items()}
    for key, value in config.items():
        if isinstance(value, dict) and key in out:
            out[key].update(value)
        else:
            out[key] = value
    out.setdefault("profile", "levels")
    out.setdefault("remove_ads_keeps_rewarded", True)
    return out


def check_config(config: dict) -> list[Finding]:
    cfg = merged(config)
    profile = cfg["profile"]
    if profile not in PROFILES:
        return [Finding("ERROR", "profile", f"unknown profile '{profile}', use one of {sorted(PROFILES)}")]
    floor = PROFILES[profile]
    found: list[Finding] = []
    inter = cfg["interstitial"]

    def low(value, minimum, code, text):
        if value < minimum:
            found.append(Finding("ERROR", code, f"{text}: {value}, floor for '{profile}' is {minimum}"))

    if inter.get("enabled", True):
        low(inter["start_level"], floor["start_level"], "inter-start", "interstitial start level")
        low(inter["every_n_wins"], floor["every_n_wins"], "inter-frequency", "interstitial every N wins")
        low(inter["min_interval_s"], floor["min_interval_s"], "inter-interval", "interstitial min interval, s")
        low(inter["grace_minutes"], floor["grace_minutes"], "inter-grace", "minutes after install without interstitials")
        low(inter["after_rewarded_gap_s"], floor["after_rewarded_gap_s"], "inter-after-rewarded", "gap after a rewarded ad, s")
        if inter.get("after_loss"):
            found.append(Finding("ERROR", "inter-after-loss", "interstitial after a loss punishes the player twice"))
        if inter.get("at_launch"):
            found.append(Finding("ERROR", "inter-at-launch", "interstitial at launch breaks ad network placement policy"))

    rewarded = cfg["rewarded"]
    if rewarded.get("required"):
        found.append(Finding("ERROR", "rewarded-required", "rewarded ads must always be optional"))
    if rewarded.get("daily_cap", 0) > floor["rewarded_cap_max"]:
        found.append(Finding("WARN", "rewarded-cap", f"rewarded daily cap {rewarded['daily_cap']} is high, about 15 is the default"))

    if cfg["banner"].get("enabled", True) and cfg["banner"].get("covers_gameplay"):
        found.append(Finding("ERROR", "banner-covers", "banner must not cover the field or buttons"))

    app_open = cfg["app_open"]
    if app_open.get("enabled", True):
        if not floor["app_open_allowed"]:
            found.append(Finding("ERROR", "app-open-kids", "no app open ads in kids games"))
        else:
            low(app_open["min_interval_s"], floor["app_open_interval_s"], "app-open-interval", "app open min interval, s")

    if not cfg["remove_ads_keeps_rewarded"]:
        found.append(Finding("WARN", "remove-ads", "'remove ads' should keep optional rewarded ads, players use them for rewards"))
    if profile == "kids" and cfg.get("personalized", False):
        found.append(Finding("ERROR", "kids-personalized", "kids games must not use personalized ads"))
    return found


def check_log(config: dict, events: list[dict]) -> list[Finding]:
    cfg = merged(config)
    inter = cfg["interstitial"]
    app_open = cfg["app_open"]
    found: list[Finding] = []
    last_inter = last_rewarded = last_app_open = last_launch = None
    last_result = None
    level = 0
    wins_since_inter = 0
    bought = False

    for i, ev in enumerate(events, 1):
        t = float(ev.get("t", 0))
        kind = ev.get("type")
        where = f"event {i} (t={t:g}s)"
        if kind == "launch":
            last_launch = t
        elif kind == "level_win":
            level = int(ev.get("level", level + 1))
            last_result = "win"
            wins_since_inter += 1
        elif kind == "level_loss":
            level = int(ev.get("level", level))
            last_result = "loss"
        elif kind == "remove_ads_purchased":
            bought = True
        elif kind == "rewarded":
            last_rewarded = t
        elif kind == "interstitial":
            problems = []
            if bought:
                problems.append(("inter-after-purchase", "shown after 'remove ads' was bought"))
            if last_launch is not None and t - last_launch < LAUNCH_WINDOW_S:
                problems.append(("inter-at-launch", "shown right after launch"))
            if t < inter["grace_minutes"] * 60:
                problems.append(("inter-grace", f"shown before {inter['grace_minutes']} min after install"))
            if last_result == "loss":
                problems.append(("inter-after-loss", "shown after a loss"))
            if level < inter["start_level"]:
                problems.append(("inter-start", f"shown at level {level}, start level is {inter['start_level']}"))
            if wins_since_inter < inter["every_n_wins"]:
                problems.append(("inter-frequency", f"only {wins_since_inter} win(s) since the last one, rule is every {inter['every_n_wins']}"))
            if last_inter is not None and t - last_inter < inter["min_interval_s"]:
                problems.append(("inter-interval", f"{t - last_inter:g}s after the previous one, minimum {inter['min_interval_s']}s"))
            if last_rewarded is not None and t - last_rewarded < inter["after_rewarded_gap_s"]:
                problems.append(("inter-after-rewarded", f"{t - last_rewarded:g}s after a rewarded ad, minimum {inter['after_rewarded_gap_s']}s"))
            for code, text in problems:
                found.append(Finding("ERROR", code, f"{where}: interstitial {text}"))
            last_inter = t
            wins_since_inter = 0
        elif kind == "app_open":
            if bought:
                found.append(Finding("ERROR", "app-open-after-purchase", f"{where}: app open ad after 'remove ads' was bought"))
            if last_app_open is not None and t - last_app_open < app_open["min_interval_s"]:
                found.append(Finding("ERROR", "app-open-interval", f"{where}: app open {t - last_app_open:g}s after the previous one"))
            last_app_open = t
        else:
            found.append(Finding("WARN", "unknown-event", f"{where}: unknown event type '{kind}'"))
    return found


def load_log(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("config", help="ad config JSON")
    parser.add_argument("--log", help="QA ad event log, JSON Lines")
    args = parser.parse_args(argv)

    with open(args.config, encoding="utf-8") as fh:
        config = json.load(fh)
    findings = check_config(config)
    if args.log:
        findings += check_log(config, load_log(args.log))
    for f in findings:
        print(f)
    errors = sum(f.level == "ERROR" for f in findings)
    warns = len(findings) - errors
    print(f"{'OK' if not errors else 'FAIL'}: {errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
