import importlib.util
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("lst", ROOT / "skills/play-store-release/scripts/check_listing.py")
lst = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lst
spec.loader.exec_module(lst)

GOOD_FULL = ("Clear the board one arrow at a time. Every chapter adds a new rule.\n"
             "Why you will like it:\n- short rounds\n- no timer\n- plays offline")
GOOD = {"title": "Arrow Blocks 3D - Tap Out", "short": "Tap the arrows in the right order and clear the board.",
        "full": GOOD_FULL}


def codes(findings):
    return {f.code for f in findings}


class ListingTest(unittest.TestCase):
    def test_good_listing_passes(self):
        self.assertEqual(lst.check_locale("en-US", GOOD), [])

    def test_lengths(self):
        bad = dict(GOOD, title="A" * 31, short="b " * 41, full="c" * 4001)
        self.assertIn("length", codes(lst.check_locale("en-US", bad)))
        self.assertEqual(sum(f.code == "length" for f in lst.check_locale("en-US", bad)), 3)

    def test_empty(self):
        self.assertIn("empty", codes(lst.check_locale("en-US", dict(GOOD, short=""))))

    def test_promo_words_in_title(self):
        for title in ("Best Puzzle - Tap Out", "Tap Out #1 Puzzle", "Tap Out - Free Game"):
            found = lst.check_locale("en-US", dict(GOOD, title=title))
            self.assertIn(("ERROR", "promo"), {(f.level, f.code) for f in found}, title)

    def test_promo_words_russian_and_uzbek(self):
        self.assertIn("promo", codes(lst.check_locale("ru-RU", dict(GOOD, title="Лучший пазл - Стрелки"))))
        self.assertIn("promo", codes(lst.check_locale("uz-UZ", dict(GOOD, title="Bepul oʻyin - Strelkalar"))))

    def test_promo_words_kazakh(self):
        for title in ("Ең үздік ойын", "Тегін ойын", "Топ 10", "50% жеңілдік", "Жаппай сатылым"):
            self.assertIn("promo", codes(lst.check_locale("kk-KZ", dict(GOOD, title=title))), title)
        self.assertNotIn("promo", codes(lst.check_locale("kk-KZ", dict(GOOD, title="Топ құру"))))

    def test_promo_words_kyrgyz(self):
        for title in ("Эң мыкты оюн", "Акысыз оюн", "Бекер оюн", "Топ-10", "Арзандатуу", "Акция"):
            self.assertIn("promo", codes(lst.check_locale("ky-KG", dict(GOOD, title=title))), title)
        self.assertNotIn("promo", codes(lst.check_locale("ky-KG", dict(GOOD, title="Топ ойноо"))))

    def test_promo_words_tajik(self):
        for title in ("Беҳтарин бозӣ", "Бозии ройгон", "Топ-10", "Тахфиф", "Аксия"):
            self.assertIn("promo", codes(lst.check_locale("tg-TJ", dict(GOOD, title=title))), title)

    def test_promo_word_inside_another_word_is_fine(self):
        self.assertNotIn("promo", codes(lst.check_locale("en-US", dict(GOOD, title="Stopwatch Freedom - Run"))))

    def test_emoji_caps_colon_special(self):
        found = codes(lst.check_locale("en-US", dict(GOOD, title="ARROWS: Tap!!! \U0001F525")))
        self.assertTrue({"emoji", "caps", "title-format", "special"} <= found)

    def test_repeat_short_and_stuffing(self):
        full = GOOD["short"] + " " + " ".join(["puzzle arrows"] * 10)
        found = codes(lst.check_locale("en-US", dict(GOOD, full=full)))
        self.assertTrue({"repeat-short", "keyword-stuffing"} <= found)

    def test_markdown_and_json_parse(self):
        md = ("# en-US\n## Title\n" + GOOD["title"] + "\n## Short description\n" + GOOD["short"] +
              "\n## Full description\n" + GOOD_FULL + "\n# ru-RU\n## Title\nСтрелки - Пазл\n")
        parsed = lst.parse_markdown(md)
        self.assertEqual(parsed["en-US"], GOOD)
        self.assertEqual(parsed["ru-RU"]["title"], "Стрелки - Пазл")
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "listing.json"
            p.write_text(json.dumps({"en-US": GOOD}), encoding="utf-8")
            self.assertEqual(lst.main([str(p)]), 0)
            p.write_text(json.dumps({"en-US": dict(GOOD, title="Best Arrows")}), encoding="utf-8")
            self.assertEqual(lst.main([str(p)]), 1)


if __name__ == "__main__":
    unittest.main()
