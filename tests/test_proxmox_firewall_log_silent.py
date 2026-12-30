import unittest
from pathlib import Path

from test_homebox_backup_alerts import stanza


ROOT = Path(__file__).resolve().parents[1]


class ProxmoxFirewallLogSilentTest(unittest.TestCase):
    def test_policy_lines_are_counted_by_their_own_term(self):
        body = stanza((ROOT / "default/savedsearches.conf").read_text(), "HomelabAlert - firewall log silent")

        # "pve-firewall: ... policy" is the firewall log, "pve-firewall[pid]:" the service.
        # The colon belongs to the indexed term, so TERM(pve-firewall) never finds a policy line.
        self.assertIn("AS firewall WHERE index=os_proxmox TERM(pve-firewall:) TERM(policy)", body)
        self.assertIn("where node>0 AND alive>0 AND coalesce(firewall, 0)=0", body)


if __name__ == "__main__":
    unittest.main()
