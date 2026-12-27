import unittest

from test_agent_evals_report import _conf


class HardwareAlertsTest(unittest.TestCase):
    def test_a_quoted_alert_does_not_count_and_a_standing_fault_repeats_only_when_it_changes(self):
        saved = _conf("default/savedsearches.conf")
        for name in ("hardware_smart_failure", "hardware_zfs_fault"):
            self.assertIn("index=hardware `hardware_emitter` (", saved[name]["search"])
        self.assertEqual(saved["hardware_smart_failure"]["alert.suppress.fields"], "failing_set")


if __name__ == "__main__":
    unittest.main()
