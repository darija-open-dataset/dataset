import csv
import unittest
from pathlib import Path

from update_dashboard import calculate_stats


class DashboardTests(unittest.TestCase):
    def test_dashboard_counts_every_ongoing_file(self):
        # Check the published inputs independently, including whitespace-only
        # English cells (e.g. 44.csv) and translated text with quoted commas.
        expected = {}
        for path in Path("ongoing").glob("*.csv"):
            with path.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.DictReader(stream))
            translated = sum(bool(row["eng"].strip()) for row in rows)
            expected[path.name] = (len(rows), translated)

        self.assertTrue(expected, "Run from the repository root")
        stats, total_rows, total_translated = calculate_stats()
        actual = {s["file"]: (s["total_rows"], s["translated"]) for s in stats}
        self.assertCountEqual([s["file"] for s in stats], expected.keys())
        self.assertEqual(actual, expected)
        self.assertEqual(total_rows, sum(n for n, _ in expected.values()))
        self.assertEqual(total_translated, sum(n for _, n in expected.values()))
