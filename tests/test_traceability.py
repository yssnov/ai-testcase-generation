"""Check the documentation links between requirements, components and planned tests."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_rows(path, header, columns):
    """Read simple Markdown tables with the specified header prefix."""
    rows = {}
    inside = False
    for number, line in enumerate((ROOT / path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|"):
            inside = False
            continue
        if line.startswith(header):
            inside = True
            continue
        if not inside or line.startswith("|---"):
            continue
        fields = [value.strip() for value in line.strip("|").split("|")]
        if len(fields) != columns or not all(fields):
            raise ValueError(f"{path}:{number} expected {columns} non-empty fields")
        key = fields[0]
        if key in rows:
            raise ValueError(f"{path}:{number} duplicate ID {key}")
        rows[key] = fields
    if not rows:
        raise ValueError(f"{path} missing table starting with {header}")
    return rows


class TraceabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.requirements = read_rows(
            "docs/06-requirements-specification.md", "| ID | Requirement |", 6
        )
        cls.components = read_rows("docs/07-architecture.md", "| # | Component |", 5)
        cls.matrix = read_rows("tests/traceability.md", "| Requirement | Planned component |", 5)

    def test_dip40_inventory(self):
        for key, row in self.requirements.items():
            with self.subTest(requirement=key):
                self.assertRegex(key, r"^(FR|NFR-[A-Z]+)-[0-9]{2}$")
                self.assertIn(row[2], {"M", "S", "C"})
        self.assertEqual(sum(k.startswith("FR-") for k in self.requirements), 14)
        self.assertEqual(sum(k.startswith("NFR-") for k in self.requirements), 23)
        self.assertEqual(sum(r[2] == "M" for r in self.requirements.values()), 27)

    def test_one_check_per_requirement(self):
        self.assertSetEqual(set(self.requirements), set(self.matrix))
        for key, row in self.matrix.items():
            with self.subTest(requirement=key):
                self.assertEqual(row[2], f"T-{key}")

    def test_planned_components(self):
        for key, row in self.matrix.items():
            for part in row[1].split("·"):
                label = part.strip()
                if label in {"CI", "Configuration", "Operations", "Services"}:
                    continue
                with self.subTest(requirement=key, component=label):
                    self.assertRegex(label, r"^[0-9]+\s+\S")
                    self.assertIn(label.split()[0], self.components)


if __name__ == "__main__":
    unittest.main()
