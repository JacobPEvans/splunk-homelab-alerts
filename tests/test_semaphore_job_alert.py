"""One ticket per failing Semaphore job, and the closing message finds that ticket by its title."""

import configparser
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RULE = "HomelabAlert - Semaphore job keeps failing"
REPORT = "homelab_alert_recovered_jobs"


def read(name):
    conf = configparser.RawConfigParser(default_section="default", delimiters=("=",))
    conf.read_string((ROOT / "default" / name).read_text())
    return conf


class SemaphoreJobAlertTest(unittest.TestCase):
    def setUp(self):
        self.saved = read("savedsearches.conf")
        self.rule = self.saved[RULE]
        self.report = self.saved[REPORT]

    def test_the_closing_message_names_the_ticket_of_the_job(self):
        # The hub titles an alert "<name of the alert> - <ticket_for>" and a recovery "<savedsearch_name>".
        self.assertRegex(self.rule["search"], r"\beval ticket_for=job\b")
        self.assertIn(f'savedsearch_name="{RULE} - ".job', self.report["search"])
        self.assertIn('area="automation"', self.report["search"])
        self.assertIn("table savedsearch_name, area,", self.report["search"])
        self.assertEqual(self.report["alert.severity"], "1")

    def test_limit_notices_are_info_but_stuck_and_repeated_failures_alert(self):
        for job, severity in (
            ("job cut by its limit", "1"),
            ("jobs close to their limit", "1"),
            ("job runs over 10 minutes", "3"),
            ("job runs too long", "5"),
            ("Semaphore job keeps failing", "3"),
            ("launchd job keeps failing", "3"),
        ):
            with self.subTest(job=job):
                self.assertEqual(self.saved[f"HomelabAlert - {job}"]["alert.severity"], severity)

    def test_both_judge_the_same_runs(self):
        for stanza in (self.rule, self.report):
            self.assertTrue(stanza["search"].startswith("`homelab_semaphore_job_runs`"))
            self.assertEqual(stanza["dispatch.earliest_time"], "-30d")
            self.assertEqual(stanza["disabled"], "0")

    def test_a_new_row_of_failures_is_not_held_back(self):
        self.assertEqual(self.rule["alert.suppress.fields"], "job,last_good")
        self.assertRegex(self.rule["search"], r"last_good=coalesce\(")

    def test_a_job_that_fails_again_keeps_its_ticket(self):
        before_where, where = self.report["search"].split("| where ", 1)
        self.assertIn("eventstats max(eval(if(failed=3, ended, null()))) AS failing BY job", before_where)
        self.assertIn("ended>failing", where)

    def test_the_general_recovered_reports_leave_this_alert_out(self):
        # They know only the alert as a whole, not the single job.
        definition = read("macros.conf")["homelab_recovered_alerts(1)"]["definition"]
        self.assertIn(f'savedsearch_name!="{RULE}"', definition)

    def test_the_job_name_is_read_with_and_without_quotes(self):
        definition = read("macros.conf")["homelab_semaphore_job_runs"]["definition"]
        pattern = re.search(r'rex "(task_name=.+)" \\?\n', definition).group(1)
        job = re.compile(pattern.replace(r"\"", '"').replace("(?<", "(?P<"))
        for line in ('task_id=7 task_name="apps-sync" status=error', "task_id=7 task_name=apps-sync status=error"):
            self.assertEqual(job.search(line).group("job"), "apps-sync")


if __name__ == "__main__":
    unittest.main()
