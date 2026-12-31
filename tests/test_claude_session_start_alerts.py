import re
import unittest

from test_agent_evals_report import _conf


LIMIT = "HomelabAlert - Claude session start over the limit"
GOAL = "HomelabAlert - Claude session start over the goal"


class ClaudeSessionStartAlertsTest(unittest.TestCase):
    def test_each_average_fires_at_most_one_alert(self):
        saved = _conf("default/savedsearches.conf")
        where = re.compile(r"\| where (tokens.+?) \\?\s*\|")
        conditions = {name: where.search(saved[name]["search"])[1].replace("AND", "and") for name in (LIMIT, GOAL)}
        for tokens, expected in ((50000, []), (50001, [GOAL]), (85000, [GOAL]), (85001, [LIMIT])):
            with self.subTest(tokens=tokens):
                firing = [name for name, rule in conditions.items() if eval(rule, {"tokens": tokens})]
                self.assertEqual(firing, expected)

    def test_the_limit_reminds_every_four_hours_and_the_goal_once_a_day(self):
        saved = _conf("default/savedsearches.conf")
        self.assertEqual(saved[LIMIT]["cron_schedule"], "41 */4 * * *")
        self.assertEqual(saved[GOAL]["cron_schedule"], "47 13 * * *")
        self.assertNotIn("alert.suppress", saved[LIMIT])


if __name__ == "__main__":
    unittest.main()
