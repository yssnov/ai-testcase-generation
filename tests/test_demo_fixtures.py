"""Consistency checks for the walkthrough fixtures, independent of any model."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class DemoFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prototype = read("docs/08-ux-prototype.md")
        example = cls.prototype.split("## 8.3 ", 1)[1].split("## 8.4 ", 1)[0]
        blocks = re.findall(r"^```json\n(.*?)^```", example, re.MULTILINE | re.DOTALL)
        cls.request, response = map(json.loads, blocks)
        cls.cases = response["cases"]

    def test_only_first_requirement_selected(self):
        lines = read("tests/demo-requirements.txt").splitlines()
        self.assertEqual(len(lines), 2)
        first, second = (line.split(": ", 1) for line in lines)
        self.assertEqual(first[0], "REQ-012")
        self.assertEqual(second[0], "REQ-013")
        self.assertIn("fast", second[1])
        self.assertEqual(self.request["requirements"], [{"id": first[0], "text": first[1]}])

    def test_generation_limit(self):
        screen = read("prototype/wireframes/w2-generate.html")
        match = re.search(r"Max cases per requirement:\s*\[\s*(\d+)", screen)
        self.assertIsNotNone(match, "Missing W2 generation limit")
        self.assertEqual(int(match[1]), self.request["max_cases_per_requirement"])
        self.assertEqual(self.request["max_cases_per_requirement"], 6)
        self.assertLessEqual(len(self.cases), self.request["max_cases_per_requirement"])

    def test_review_and_export_examples(self):
        self.assertEqual(len(self.cases), 2, "D4 needs two controlled drafts")
        for case in self.cases:
            self.assertEqual(case["requirement_ids"], ["REQ-012"])
            self.assertIn(case["technique"], self.request["techniques"])
            self.assertTrue(case["steps"])
            for step in case["steps"]:
                self.assertTrue(step["action"].strip())
                self.assertTrue(step["expected"].strip())
        accepted, rejected = self.cases
        gherkin = self.prototype.split("```gherkin", 1)[1].split("```", 1)[0]
        self.assertIn("Scenario: " + accepted["title"] + " (reviewed)", gherkin)
        self.assertNotIn(rejected["title"], gherkin)
        self.assertNotIn("REQ-013", gherkin)

    def test_walkthrough_references(self):
        plan = read("tests/demo-acceptance.md")
        ids = set(re.findall(r"^\| (FR-\d+) \|", read("tests/traceability.md"), re.MULTILINE))
        rows = re.findall(r"^\| (D\d+) \| FR-([\d/]+) \|", plan, re.MULTILINE)
        self.assertEqual([step for step, _ in rows], [f"D{i}" for i in range(1, 8)])
        for step, numbers in rows:
            for number in numbers.split("/"):
                self.assertIn(f"FR-{number}", ids, step)


if __name__ == "__main__":
    unittest.main()
