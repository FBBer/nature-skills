"""Check the local resources a model can actually reach from each pilot task."""

import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "skills"
REQUESTS = json.loads((HERE / "requests.json").read_text(encoding="utf-8"))


class SkillPortabilityTests(unittest.TestCase):
    def test_requests_select_the_installed_name(self):
        self.assertTrue(REQUESTS)
        self.assertEqual(len(REQUESTS), len({case["id"] for case in REQUESTS}))
        for case in REQUESTS:
            with self.subTest(task=case["id"]):
                self.assertTrue(case["prompt"].strip())
                entry = SKILLS / case["directory"] / "SKILL.md"
                header = entry.read_text(encoding="utf-8").split("---", 2)[1]
                self.assertIn("name: " + case["skill"], header.splitlines())

    def test_entry_links_resolve_in_the_pilot(self):
        # The portable bundle includes the selected skills and their shared library.
        included = {case["directory"] for case in REQUESTS} | {"nature-shared"}
        for folder in sorted(included):
            entry = SKILLS / folder / "SKILL.md"
            text = entry.read_text(encoding="utf-8")
            for link in re.findall(r"\]\((<[^>]+>|[^\s)]+)", text):
                target = urlsplit(link.strip("<>"))
                if target.scheme or target.netloc or not target.path:
                    continue
                with self.subTest(skill=folder, link=link):
                    path = (entry.parent / unquote(target.path)).resolve()
                    self.assertIn(path.relative_to(SKILLS).parts[0], included)
                    self.assertTrue(path.is_file(), path)


if __name__ == "__main__":
    unittest.main()
