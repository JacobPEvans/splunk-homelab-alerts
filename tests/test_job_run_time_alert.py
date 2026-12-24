import csv
import re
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


class JobCutAlertTest(unittest.TestCase):
    def test_each_system_s_line_gives_the_job_the_run_and_the_limit(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        body = text.split("[HomelabAlert - job cut by its limit]\n", 1)[1].split("\n[", 1)[0]
        rexes = [rex.replace('\\"', '"').replace("?<", "?P<") for rex in re.findall(r'\| rex "(.+)" \\', body)]
        lines = {
            'msg="Task started" context=task_pool task_id=7 task_name="apps-demo @ develop"': {"run": "7", "job": "apps-demo"},
            'msg="Task status updated" status=error task_id=7': {"run": "7", "phase": "error"},
            'msg="launch job failed" error="exit status 124" task_id=7 task_status=starting': {"run": "7", "phase": "starting"},
            "Updating last status for workspace demo-live to running (job 9 is": {"run": "9", "job": "demo-live"},
            "Closing Job 9 as failed: The run did not finish within 1 hours and was closed.": {"run": "9", "limit": "1 hours"},
        }
        for line, expected in lines.items():
            with self.subTest(line=line):
                found = {}
                for rex in rexes:
                    match = re.search(rex, line)
                    found.update(match.groupdict() if match else {})
                self.assertEqual(found, expected)


if __name__ == "__main__":
    unittest.main()
