import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME = "HomelabAlert - hermes model route down"


class HermesWatchdogAlertTest(unittest.TestCase):
    def test_one_watchdog_line_alerts_once_a_day_per_host(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        body = text.split(f"[{NAME}]\n", 1)[1].split("\n[", 1)[0]
        for setting in (
            'index=hermes source=hermes-brain-watchdog ("brain unreachable" OR "brain UNSTABLE")',
            "BY host",
            "alert.suppress.period = 24h",
            "alert.suppress.fields = host",
            "quantity = 0",
            "disabled = 0",
        ):
            self.assertIn(setting, body)


if __name__ == "__main__":
    unittest.main()
