"""Repository checks: manifests, skill frontmatter, house style, no private data."""
import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEXT_FILES = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".yml", ".py", ".html"}
              and ".git" not in p.parts]
# Em and en dashes, Unicode arrows, emoji: the house style forbids them in skills and docs.
STYLE = re.compile("[%s%s%s-%s%s-%s%s-%s]" % tuple(chr(c) for c in (0x2013, 0x2014, 0x2190, 0x21FF, 0x27F0, 0x27FF, 0x1F300, 0x1FAFF)))
PRIVATE = re.compile(r"/Users/|pub-\d{10,}|@gmail\.com|ca-app-pub-|BEGIN (RSA|EC|OPENSSH) PRIVATE|key\.properties\b(?!`)")


class RepoTest(unittest.TestCase):
    def test_manifests_parse_and_agree(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertEqual(plugin["version"], market["plugins"][0]["version"])

    def test_skills_frontmatter(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(skills), 6)
        for path in skills:
            text = path.read_text(encoding="utf-8")
            m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
            self.assertIsNotNone(m, path)
            self.assertEqual(m.group(1), path.parent.name, path)
            self.assertLessEqual(len(m.group(2)), 1024, path)
            self.assertLess(len(text.splitlines()), 500, path)

    def test_house_style(self):
        for path in TEXT_FILES:
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                self.assertIsNone(STYLE.search(line), f"{path.relative_to(ROOT)}:{n}: {line.strip()[:80]}")

    def test_no_private_data(self):
        for path in TEXT_FILES:
            if path.name == "test_repo.py":
                continue
            m = PRIVATE.search(path.read_text(encoding="utf-8"))
            self.assertIsNone(m, f"{path.relative_to(ROOT)}: {m and m.group(0)}")


if __name__ == "__main__":
    unittest.main()
