import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME = "HomelabAlert - hermes tracker tools parked"


class HermesTrackerToolsAlertTest(unittest.TestCase):
    def test_a_server_parked_for_ten_minutes_alerts_once_a_day_per_host(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        body = text.split(f"[{NAME}]\n", 1)[1].split("\n[", 1)[0]
        for setting in (
            '("parking; will self-probe" OR "session healthy again after parking")',
            "latest(parked) AS parked, latest(_time) AS since BY host, server",
            'parked=1 AND since < relative_time(now(), "-10m")',
            "dispatch.earliest_time = -75m",
            "alert.severity = 5",
            "alert.suppress.period = 24h",
            "disabled = 0",
        ):
            self.assertIn(setting, body)


if __name__ == "__main__":
    unittest.main()
