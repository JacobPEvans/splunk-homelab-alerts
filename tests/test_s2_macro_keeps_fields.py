import re
import unittest

from test_agent_evals_report import _conf


class S2MacroKeepsResultFields(unittest.TestCase):
    def setUp(self):
        self.macros = _conf("default/macros.conf")
        self.hub = self.macros["homelab_s2(5)"]["definition"]
        self.route = self.macros["homelab_alert_topic(2)"]["definition"]

    def test_hub_fields_macro_never_drops_fields_actions_read(self):
        self.assertIn("eval ", self.hub)
        self.assertNotRegex(self.hub + self.route, r"\|\s*(fields|table)\b")
        self.assertIn('owner="homelab-ops"', self.hub)
        self.assertIn('tags=area.",firing"', self.hub)
        self.assertNotIn("tier", self.hub)

    def test_each_detector_passes_its_level_and_area_to_the_topic_macro(self):
        self.assertEqual(self.macros["homelab_s2(5)"]["args"], "check, level, area, action, subject")
        self.assertEqual(self.macros["homelab_alert_topic(2)"]["args"], "level, state")
        self.assertIn('area="$area$"', self.hub)
        self.assertTrue(self.hub.endswith('`homelab_alert_topic("$level$","firing")`'))
        self.assertIn('hub_tags=area.",$state$"', self.route)

    def test_info_and_observability_are_promoted_for_protected_names(self):
        self.assertIn('severity=if(in("$level$", "info", "observability") AND "$state$"="firing" AND match(', self.route)
        self.assertIn("mvappend(job, template_workspace, workspace, jobs, 'case', check)", self.route)
        protected = re.search(r'"(\(\?i\)[^"]+)"\), "alert", "\$level\$"\)', self.route).group(1)
        for job in (
            "nightly-backup", "restore", "rotation", "disk-health", "smartctl", "pool-full", "secret", "home-safety", "security"
        ):
            self.assertRegex(job, protected)
        for job in ("deploy", "smarthome-site", "smart-home-site"):
            self.assertNotRegex(job, protected)

        # The five latency searches measure speed; the secret store itself still answers.
        speed = {"openbao_request_latency_tail", "openbao_raft_commit_latency", "openbao_follower_heartbeat_lag",
                 "openbao_leader_io_wait", "openbao_voter_io_wait"}
        saved = _conf("default/savedsearches.conf")
        info = {n for n in saved.sections() if saved[n].get("alert.severity") == "1" and re.search(protected, n)}
        self.assertEqual(info, speed)

    def test_macro_quotes_every_argument(self):
        # Splunk removes the outer quotes of a macro argument, so an unquoted text breaks the search.
        self.assertNotRegex(self.hub, r"""(?<!["'])\$(check|level|area|action|subject)\$""")


if __name__ == "__main__":
    unittest.main()
