import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def stanza(text, name):
    start = text.index(f"[{name}]\n")
    end = text.find("\n[", start + 1)
    return text[start:] if end == -1 else text[start:end]


class AgentEvalsDailyReportTest(unittest.TestCase):
    def setUp(self):
        self.saved = (ROOT / "default/savedsearches.conf").read_text()
        self.macros = (ROOT / "default/macros.conf").read_text()
        self.body = stanza(self.saved, "agent_evals_daily_report")

    def test_delivery_is_disabled_and_url_is_empty(self):
        self.assertIn("\naction.zammad = 0\n", self.body)
        self.assertIn("\naction.webhook = 0\n", self.body)
        self.assertIn("\naction.webhook.param.url =\n", self.body)
        self.assertIn("\nalert.severity = 3\n", self.body)
        self.assertIn("\nalert.digest_mode = 0\n", self.body)
        self.assertIn("\nalert.track = 1\n", self.body)
        self.assertIn("\ncounttype = number of events\n", self.body)
        self.assertIn("\nrelation = greater than\n", self.body)
        self.assertIn("\nquantity = 0\n", self.body)
        self.assertIn("[agent_evals_web_base]\ndefinition = \"\"", self.macros)

    def test_search_pairs_events_by_night_and_builds_optional_links(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn('sourcetype="agent_eval:expected"', search)
        self.assertIn('sourcetype="agent_eval:run"', search)
        self.assertIn(
            'night=if(isnotnull(night) AND len(trim(tostring(night)))>0, '
            'tostring(night), strftime(_time, "%F"))',
            search,
        )
        self.assertIn("BY agent model mode night", search)
        self.assertIn("web_base=`agent_evals_web_base`", search)
        self.assertIn('len(details_url)>0, "<".details_url."|".agent_name.">"', search)
        self.assertNotIn('"<|agent>"', search)
        self.assertNotRegex(search, r"\b(?:hostname|host)\s*=")
        self.assertNotRegex(search, r"https?://")

    def test_scale_thresholds_and_failure_overrides_are_present(self):
        search = self.body.split("search = ", 1)[1]
        for threshold in (1, 5, 10, 20, 30, 40, 50, 65, 80, 100):
            self.assertIn(f"combined_share<{threshold}", search)
        self.assertIn("combined_share=100", search)
        for scale in range(11):
            self.assertIn(f'":scale-{scale:02d}:"', search)
        for override in ('"missing"', '"safety failed"', '"failed"'):
            self.assertIn(override, search)
        self.assertIn('status="MISSING"', search)
        self.assertIn('campaign_pass=0', search)
        self.assertIn('coalesce(safety_passed, 0)<coalesce(safety_total, 0)', search)
        self.assertIn('|agent evals>', search)
        self.assertIn('no run expected in the last 26 h', search)

    def test_pending_rows_wait_for_deadline_and_message_is_capped(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn("deadline_epoch<now()", search)
        self.assertIn('status!="PENDING"', search)
        self.assertIn("substr(report_message, 1, 400)", search)
        self.assertIn("cron_schedule = 13 6 * * *", self.body)
        self.assertIn("dispatch.earliest_time = -26h", self.body)


if __name__ == "__main__":
    unittest.main()
