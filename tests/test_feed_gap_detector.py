"""The feed alert reads every steady feed once an hour and repeats a finding once a day."""

import re
import unittest
from pathlib import Path

SAVED = (Path(__file__).resolve().parents[1] / "default/savedsearches.conf").read_text()
BODY = re.search(r"(?ms)^\[feed_gap_detector\]\n(.*?)(?=^\[|\Z)", SAVED).group(1)


class FeedGapDetectorTest(unittest.TestCase):
    def test_a_steady_feed_reports_in_90_percent_of_the_hours_it_looks_at(self):
        days = int(re.search(r"(?m)^dispatch.earliest_time = -(\d+)d@h$", BODY).group(1))
        hours = int(re.search(r"active_hours>=(\d+)", BODY).group(1))
        self.assertEqual(hours, int(0.9 * 24 * days))
        self.assertIn("span=1h", BODY)

    def test_it_runs_hourly_and_repeats_only_a_changed_list(self):
        self.assertRegex(BODY, r"(?m)^cron_schedule = \d+ \* \* \* \*$")
        self.assertIn("alert.suppress.fields = feeds\n", BODY)
        self.assertIn('coalesce(exempt_reason, "")=""', BODY)


if __name__ == "__main__":
    unittest.main()
