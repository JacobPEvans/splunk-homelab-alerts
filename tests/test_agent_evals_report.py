import configparser
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = "agent_evals_daily_report"
ALERTS = ("HomelabAlert - model evaluation silent", "HomelabAlert - model evaluation below its range")


def _conf(path):
    parser = configparser.RawConfigParser(strict=False, delimiters=("=",), comment_prefixes=("#",))
    parser.optionxform = str
    parser.read_string(re.sub(r"\\\n\s*", " ", (ROOT / path).read_text()))
    return parser


class AgentEvalsTest(unittest.TestCase):
    def setUp(self):
        self.searches = _conf("default/savedsearches.conf")
        self.scores = _conf("default/macros.conf")["agent_evals_scores"]["definition"]

    def test_report_and_alerts_read_the_same_scores_over_30_days(self):
        for name in (REPORT, *ALERTS):
            with self.subTest(name):
                self.assertTrue(self.searches[name]["search"].startswith("`agent_evals_scores`"))
                self.assertEqual(self.searches[name]["dispatch.earliest_time"], "-30d")
                self.assertEqual(self.searches[name]["disabled"], "0")

    def test_the_report_leaves_its_delivery_to_the_deployment(self):
        report = self.searches[REPORT]
        self.assertEqual((report["action.zammad"], report["action.webhook"]), ("0", "0"))
        self.assertTrue(report["search"].endswith("| table message"))

    def test_no_data_at_all_counts_as_silent(self):
        self.assertIn("stats count AS rows | where rows=0", self.scores)
        self.assertIn("coalesce(last_run, 0)<now()-26*3600", self.scores)
        self.assertIn("where silent=1", self.searches[ALERTS[0]]["search"])


if __name__ == "__main__":
    unittest.main()
