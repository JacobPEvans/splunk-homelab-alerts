import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class JobRunTimeAlertTest(unittest.TestCase):
    def test_ten_minutes_is_a_standard_alert_and_thirty_a_critical_one(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        for name, minutes, level in (("job runs over 10 minutes", 10, "alert"), ("job runs too long", 30, "critical")):
            with self.subTest(name=name):
                body = text.split(f"[HomelabAlert - {name}]\n", 1)[1].split("\n[", 1)[0]
                self.assertIn("search = `homelab_recent_job_runs`", body)
                self.assertRegex(body, rf"\| where minutes>{minutes}\b")
                self.assertIn(f'homelab_s2("{name}","{level}"', body)
                self.assertIn('| eval ticket_for=system.", ".job', body, "each job needs a ticket of its own")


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
