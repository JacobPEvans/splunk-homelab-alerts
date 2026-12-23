import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STANZA = "HomelabAlert - launchd job keeps failing"


def stanza(text, name):
    start = text.index(f"[{name}]\n")
    end = text.find("\n[", start + 1)
    return text[start:] if end == -1 else text[start:end]


class LaunchdJobAlertTest(unittest.TestCase):
    def setUp(self):
        self.body = stanza((ROOT / "default/savedsearches.conf").read_text(), STANZA)

    def rex(self, field):
        # Splunk names a capture group `(?<name>...)`; Python needs `(?P<name>...)`.
        found = re.search(
            rf'^\s*\| rex field={field} "([^"]+)"\s*\\$',
            self.body,
            re.MULTILINE,
        )
        self.assertIsNotNone(found, f"no rex on {field}")
        return re.compile(found.group(1).replace("(?<", "(?P<"))

    def test_exit_status_is_read_only_from_a_leading_exit_message(self):
        code = self.rex("eventMessage")

        self.assertEqual(code.search("exited due to exit(1), ran for 836900ms").group("code"), "1")
        for message in (
            "xpcproxy exited due to exit(78)",
            "internal event: EXITED, code = 0",
        ):
            self.assertIsNone(code.search(message), message)

    def test_job_label_is_read_only_from_a_service_domain(self):
        job = self.rex("subsystem")

        for subsystem, expected in (
            ("gui/501/org.example.sync [4711]", "org.example.sync"),
            ("system/dev.example.logger [12]", "dev.example.logger"),
            ("user/202/example.runtime [9]", "example.runtime"),
        ):
            self.assertEqual(job.search(subsystem).group("job"), expected, subsystem)
        self.assertIsNone(job.search("pid/955/example.extension [23]"))

    def test_detector_is_promoted(self):
        self.assertIn("\ndisabled = 0\n", self.body)
        self.assertNotIn("\ndisabled = 1\n", self.body)

    def test_one_ticket_per_host_and_job(self):
        self.assertIn("alert.suppress.fields = host,job", self.body)

        keys = [
            line
            for line in self.body.splitlines()
            if line.startswith("action.zammad.param.correlation_key")
        ]
        self.assertEqual(len(keys), 1)
        self.assertIn("$result.host$", keys[0])
        self.assertIn("$result.job$", keys[0])


if __name__ == "__main__":
    unittest.main()
