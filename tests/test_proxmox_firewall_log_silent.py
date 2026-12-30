import re
import unittest
from pathlib import Path

from test_homebox_backup_alerts import stanza


ROOT = Path(__file__).resolve().parents[1]
ALERT = "HomelabAlert - firewall log silent"


class ProxmoxFirewallLogSilentTest(unittest.TestCase):
    def test_alert_reports_only_live_nodes_without_a_recent_policy_line(self):
        saved = (ROOT / "default/savedsearches.conf").read_text()
        body = stanza(saved, ALERT)

        self.assertIn("index=os_proxmox", body)
        self.assertIn("TERM(pvescheduler)", body)
        self.assertIn("TERM(pvedaemon)", body)
        self.assertIn("TERM(pveproxy)", body)
        self.assertIn("TERM(pvestatd)", body)
        self.assertIn("TERM(pve-firewall)", body)
        self.assertIn("earliest=-1h latest=now BY host", body)
        self.assertIn("dispatch.earliest_time = -24h", body)
        self.assertIn('relative_time(now(), "-65m")', body)
        self.assertIn('relative_time(now(), "-5m")', body)
        self.assertIn("cron_schedule = */15 * * * *", body)
        self.assertIn("disabled = 0", body)
        self.assertIn("alert.severity = 3", body)
        self.assertIn("alert.suppress = 1", body)
        self.assertIn("alert.suppress.fields = host", body)
        self.assertIn("action.zammad.param.correlation_key = $name$ - $result.host$", body)
        self.assertIn("homelab_s2(\"firewall log silent\",\"alert\",\"proxmox\"", body)

        service_pattern = re.search(r'\| rex field=_raw "([^"]+)"', body).group(1)
        policy_pattern = re.search(r'match\(_raw, "([^"]+)"\)', body).group(1)
        service = re.compile(service_pattern.replace("(?<", "(?P<"))
        policy = re.compile(policy_pattern)

        def has_row(events):
            hypervisor = any(age <= 24 * 60 and service.search(raw) for age, raw in events)
            alive = any(age <= 60 for age, _ in events)
            firewall = any(5 <= age <= 65 and policy.search(raw) for age, raw in events)
            return hypervisor and alive and not firewall

        scenarios = (
            (
                "alive with policy lines",
                [
                    (30, "<132>Dec 30 04:52:08 test-node pvedaemon[1234]: task"),
                    (20, "<132>Dec 30 04:52:08 test-node pve-firewall: 101 policy DROP"),
                ],
                False,
            ),
            (
                "alive with service lines only",
                [
                    (20, "<132>Dec 30 04:52:08 test-node pve-firewall[1234]: firewall update time"),
                    (15, "<132>Dec 30 04:52:08 test-node pvestatd[1234]: status"),
                ],
                True,
            ),
            (
                "silent node",
                [(90, "<132>Dec 30 04:52:08 test-node pvescheduler[1234]: run")],
                False,
            ),
        )
        for name, events, expected in scenarios:
            with self.subTest(name=name):
                self.assertEqual(has_row(events), expected)


if __name__ == "__main__":
    unittest.main()
