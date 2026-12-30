import re
import unittest
from pathlib import Path


SAVED = (Path(__file__).resolve().parents[1] / "default/savedsearches.conf").read_text()


class RestartLoopAlertTest(unittest.TestCase):
    def test_the_unit_and_its_counter_come_from_the_systemd_message(self):
        body = SAVED.split("[HomelabAlert - service restarts in a loop]\n", 1)[1].split("\n[", 1)[0]
        pattern = re.search(r'rex "(.+)" \\', body)[1].replace("(?<", "(?P<")

        found = re.search(pattern, "systemd[1]: example@1.service: Scheduled restart job, restart counter is at 42.")

        self.assertEqual(found.groupdict(), {"unit": "example@1.service", "counter": "42"})


if __name__ == "__main__":
    unittest.main()
