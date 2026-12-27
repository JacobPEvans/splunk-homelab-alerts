import unittest

from test_agent_evals_report import _conf

FIRST, SECOND, TOOL = (f"HomelabAlert - {name}" for name in (
    "agent check failed in Slack", "agent check still failing", "agent tool mostly fails"))


class AgentAbilityAlertsTest(unittest.TestCase):
    def setUp(self):
        self.searches = _conf("default/savedsearches.conf")

    def test_the_first_miss_is_info_and_repeated_misses_alert_on_the_same_key(self):
        for name, rule, severity in ((FIRST, "where missed=1 ", "1"), (SECOND, "where missed>=2 ", "3")):
            with self.subTest(name):
                alert = self.searches[name]
                self.assertTrue(alert["search"].startswith("`agent_slack_checks`"))
                self.assertIn(rule, alert["search"])
                self.assertEqual(alert["alert.severity"], severity)
                self.assertIn('","ai",', alert["search"])
                self.assertEqual(alert["action.zammad.param.correlation_key"],
                                 f"{FIRST} - $result.agent$ - $result.case$")

    def test_a_check_that_was_announced_and_has_no_result_is_missed(self):
        checks = _conf("default/macros.conf")["agent_slack_checks"]["definition"]
        self.assertIn('sourcetype="agent_eval:expected"', checks)
        self.assertIn("good=if(results>0 AND passed=results AND results>=wanted", checks)

    def test_a_tool_needs_20_calls_and_half_of_them_failed(self):
        self.assertIn("where calls>=20 AND failed/calls>=0.5", self.searches[TOOL]["search"])


if __name__ == "__main__":
    unittest.main()
