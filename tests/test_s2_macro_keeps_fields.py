import re
import unittest

from test_agent_evals_report import _conf


class S2MacroKeepsResultFields(unittest.TestCase):
    def setUp(self):
        macros = _conf("default/macros.conf")
        self.hub = macros["homelab_s2(5)"]["definition"]
        self.route = macros["homelab_alert_topic(1)"]["definition"]

    def test_hub_fields_macro_never_drops_fields_actions_read(self):
        self.assertIn("eval ", self.hub)
        self.assertNotRegex(self.hub + self.route, r"\|\s*(fields|table)\b")
        self.assertIn('owner="homelab-ops"', self.hub)
        self.assertIn('tags=area.",firing"', self.hub)
        self.assertNotIn("tier", self.hub)

    def test_topic_defaults_to_keystone(self):
        self.assertIn('`homelab_alert_topic("$level$")`', self.hub)
        self.assertTrue(self.route.endswith(
            'topic=case(severity="critical", "critical", severity="info", "status", true(), "keystone")'
        ))

    def test_only_info_is_promoted_for_protected_names(self):
        self.assertIn('severity=if("$level$"="info" AND match(', self.route)
        self.assertIn("mvappend(job, template_workspace, workspace, jobs, 'case', check)", self.route)
        protected = re.search(r'"(\(\?i\)[^"]+)"\), "alert", "\$level\$"\)', self.route).group(1)
        for job in (
            "nightly-backup", "restore", "rotation", "disk-health", "smartctl", "pool-full", "secret", "home-safety", "security"
        ):
            self.assertRegex(job, protected)
        for job in ("deploy", "smarthome-site", "smart-home-site"):
            self.assertNotRegex(job, protected)

    def test_macro_quotes_every_argument(self):
        # Splunk removes the outer quotes of a macro argument, so an unquoted text breaks the search.
        self.assertNotRegex(self.hub, r"""(?<!["'])\$(check|level|area|action|subject)\$""")


if __name__ == "__main__":
    unittest.main()
