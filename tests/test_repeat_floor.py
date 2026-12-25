"""Every detector reports the same finding at most once a day."""

import configparser
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MINUTES = {"m": 1, "h": 60, "d": 1440}


class RepeatFloorTest(unittest.TestCase):
    def test_a_detector_repeats_a_finding_after_a_day_at_the_earliest(self):
        saved = configparser.RawConfigParser(default_section="default", delimiters=("=",))
        saved.read_string((ROOT / "default/savedsearches.conf").read_text())
        for name in saved.sections():
            stanza = saved[name]
            if stanza.get("alert.suppress") != "1":
                continue
            period = stanza["alert.suppress.period"]
            _, hour, *days = stanza["cron_schedule"].split()
            runs_once_a_day = hour.isdigit() and days == ["*", "*", "*"]
            with self.subTest(search=name):
                if runs_once_a_day and period.endswith("h"):
                    self.assertLess(int(period[:-1]), 24, "the start drifts, so 24 hours hides every other run")
                else:
                    self.assertGreaterEqual(int(period[:-1]) * MINUTES[period[-1]], 1440)


if __name__ == "__main__":
    unittest.main()
