import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME = "HomelabAlert - job runs too long"
LIMITS = "homelab_job_time_limits.csv"


class JobRunTimeAlertTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        text = (ROOT / "default/savedsearches.conf").read_text()
        cls.body = text.split(f"[{NAME}]\n", 1)[1].split("\n[", 1)[0]

    def test_one_critical_post_per_job_name_and_day(self):
        for setting in (
            "alert.severity = 5",
            "alert.suppress.period = 24h",
            "alert.suppress.fields = system,job",
            "| dedup system job",
            "disabled = 0",
        ):
            self.assertIn(setting, self.body)

    def test_every_own_limit_is_above_the_general_one_and_has_a_task(self):
        self.assertIn(f"lookup {LIMITS} system job OUTPUT limit_minutes", self.body)
        with (ROOT / "lookups" / LIMITS).open() as lines:
            rows = list(csv.DictReader(lines))
        self.assertTrue(rows)
        self.assertEqual(len(rows), len({(row["system"], row["job"]) for row in rows}))
        for row in rows:
            with self.subTest(job=row["job"]):
                self.assertIn(f'"{row["system"]}"', self.body)
                self.assertGreater(int(row["limit_minutes"]), 30)
                self.assertGreater(int(row["task"]), 0)


if __name__ == "__main__":
    unittest.main()
