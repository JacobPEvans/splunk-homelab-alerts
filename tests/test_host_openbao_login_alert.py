import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME = "HomelabAlert - host OpenBao login refused"


class HostOpenBaoLoginAlertTest(unittest.TestCase):
    def test_alerts_once_a_day_per_host_after_five_refusals_in_an_hour(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        body = text.split(f"[{NAME}]\n", 1)[1].split("\n[", 1)[0]
        for setting in (
            '`homelab_os_log_indexes` "invalid role or secret ID"',
            "by host",
            "where failed_logins>5",
            "dispatch.earliest_time = -60m",
            "alert.suppress.period = 24h",
            "alert.suppress.fields = host",
            "disabled = 0",
        ):
            self.assertIn(setting, body)


if __name__ == "__main__":
    unittest.main()
