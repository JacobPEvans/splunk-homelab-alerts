"""Every detector but one reports the same finding at most once a day."""

import configparser
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MINUTES = {"m": 1, "h": 60, "d": 1440}
# It reminds every 4 hours until somebody lowers the number.
REMINDER = "HomelabAlert - Claude session start over the limit"


class RepeatFloorTest(unittest.TestCase):
    def setUp(self):
        self.saved = configparser.RawConfigParser(default_section="default", delimiters=("=",))
        self.saved.read_string((ROOT / "default/savedsearches.conf").read_text())

    def test_detectors_running_more_than_once_a_day_suppress_repeats(self):
        self.saved["default"]["action.webhook"] = "1"
        for name in self.saved.sections():
            stanza = self.saved[name]
            if stanza.get("action.webhook") == "0" or stanza["enableSched"] == "0" or name == REMINDER:
                continue
            minute, hour, *_ = stanza["cron_schedule"].split()
            if not (minute.isdigit() and hour.isdigit()):
                with self.subTest(search=name):
                    self.assertEqual(stanza.get("alert.suppress"), "1")

    def test_a_detector_repeats_a_finding_after_a_day_at_the_earliest(self):
        for name in self.saved.sections():
            stanza = self.saved[name]
            # Each connection change is an event of its own, reported once.
            if stanza.get("alert.suppress") != "1" or name == "unifi_wan_transition":
                continue
            period = stanza["alert.suppress.period"]
            minute, hour, *days = stanza["cron_schedule"].split()
            runs_once_a_day = minute.isdigit() and hour.isdigit() and days == ["*", "*", "*"]
            with self.subTest(search=name):
                if runs_once_a_day and period.endswith("h"):
                    self.assertLess(int(period[:-1]), 24, "the start drifts, so 24 hours hides every other run")
                else:
                    self.assertGreaterEqual(int(period[:-1]) * MINUTES[period[-1]], 1440)

    def test_a_repeat_block_by_field_never_hides_another_result(self):
        # In digest mode Splunk sends only the first result and holds back the whole alert.
        for name in self.saved.sections():
            stanza = self.saved[name]
            if stanza.get("alert.suppress") == "1":
                with self.subTest(search=name):
                    self.assertEqual("alert.suppress.fields" in stanza, stanza.get("alert.digest_mode") == "0")
                    # The macro of the recovered reports sets their fields; test_recovered_alerts.py covers them.
                    if not stanza["search"].startswith("`homelab_recovered_alerts"):
                        for field in stanza.get("alert.suppress.fields", "").split(","):
                            self.assertIn(field, stanza["search"], "a field without a value holds back every result")


if __name__ == "__main__":
    unittest.main()
