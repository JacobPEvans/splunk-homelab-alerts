import configparser
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = "agent_evals_daily_report"
ALERTS = ("HomelabAlert - model evaluation silent", "HomelabAlert - model evaluation below its range")


def _conf(path):
    parser = configparser.RawConfigParser(strict=False, delimiters=("=",), comment_prefixes=("#",))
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
                self.assertTrue(self.searches[name]["cron_schedule"].endswith(" * * 1-6"))

    def test_the_report_leaves_its_delivery_to_the_deployment(self):
        report = self.searches[REPORT]
        self.assertEqual((report["action.zammad"], report["action.webhook"]), ("0", "0"))
        self.assertEqual(report["alert.severity"], "1")
        self.assertNotIn("urldecode", report["search"])
        self.assertTrue(report["search"].endswith("| table message, lines, severity, topic, tags"))

    def test_no_data_at_all_counts_as_silent(self):
        self.assertIn("stats count AS rows | where rows=0", self.scores)
        self.assertIn("coalesce(last_run, 0)<now()-20*3600", self.scores)
        self.assertIn("where silent=1", self.searches[ALERTS[0]]["search"])

    def test_the_weekly_run_is_no_day_of_its_own(self):
        self.assertIn(" NOT mode=weekly ", self.scores.split("|")[0])

    def test_a_drop_is_more_than_one_case_below_the_lowest_day(self):
        rule = self.searches[ALERTS[1]]["search"].split("where silent=0 AND ")[1].split("|")[0].strip()
        rule = rule.replace("AND", "and").replace("OR", "or")
        for passed, fires in ((3, False), (2, True)):
            with self.subTest(f"14 cases, 4 to {passed}"):
                day = {"days": 8, "lowest": 100 * 4 / 14, "today": 100 * passed / 14, "one_case": 100 / 14, "unsafe": 0}
                self.assertEqual(eval(rule, day), fires)

    def test_a_drop_is_never_reported_as_recovered(self):
        recovered = _conf("default/macros.conf")["homelab_recovered_alerts(1)"]["definition"]
        self.assertIn(f'savedsearch_name!="{ALERTS[1]}"', recovered.split("|")[0])


if __name__ == "__main__":
    unittest.main()
