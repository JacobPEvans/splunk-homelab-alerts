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
        self.readme = (ROOT / "README.md").read_text()
        self.body = stanza(self.saved, "agent_evals_daily_report")

    def test_report_is_informational_and_delivery_is_disabled(self):
        self.assertIn("\ndisabled = 0\n", self.body)
        self.assertIn("\nis_visible = 1\n", self.body)
        self.assertIn("\ncron_schedule = 13 6 * * *\n", self.body)
        self.assertIn("\naction.zammad = 0\n", self.body)
        self.assertIn("\naction.webhook = 0\n", self.body)
        self.assertIn("\naction.webhook.param.url =\n", self.body)
        self.assertIn("\nalert.digest_mode = 0\n", self.body)
        self.assertIn("\ncounttype = number of events\n", self.body)
        self.assertIn("\nrelation = greater than\n", self.body)
        self.assertIn("\nquantity = 0\n", self.body)
        self.assertIn("\nalert.track = 1\n", self.body)
        self.assertNotRegex(self.body, r"(?m)^alert\.severity\s*=")
        self.assertIn('[agent_evals_web_base]\ndefinition = ""', self.macros)

    def test_search_pairs_events_by_night_and_builds_optional_links(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn('sourcetype="agent_eval:expected"', search)
        self.assertIn('sourcetype="agent_eval:run"', search)
        self.assertIn(
            'night=if(isnotnull(night) AND len(trim(tostring(night)))>0, '
            'tostring(night), strftime(_time, "%F"))',
            search,
        )
        self.assertIn(
            'latest(eval(if(sourcetype="agent_eval:run", _time, null()))) AS latest_run_time',
            search,
        )
        self.assertIn("BY agent model mode night", search)
        self.assertIn('in26=if(_time>=relative_time(now(), "-26h"), 1, 0)', search)
        self.assertIn("expected_in_26", search)
        self.assertIn(
            'count(eval(if(sourcetype="agent_eval:run" AND lower(tostring(campaign_pass))="false", 1, null()))) AS failed_runs',
            search,
        )
        self.assertIn("run_events>0 AND failed_runs>0, \"FAIL\"", search)
        self.assertIn("run_events>0 AND failed_runs=0, \"PASS\"", search)
        self.assertNotIn("latest(eval(if(sourcetype=\"agent_eval:run\", campaign_pass", search)
        self.assertIn("failed_runs=0", search)
        self.assertIn("web_base=`agent_evals_web_base`", search)
        self.assertIn('len(details_url)>0, "<".details_url."|".agent_link_name.">"', search)
        self.assertNotIn('"<|agent>"', search)
        self.assertNotRegex(search, r"\b(?:hostname|host)\s*=")
        self.assertNotRegex(search, r"https?://")

    def test_details_link_escapes_query_and_link_text(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn(
            r'filter_agent=replace(replace(tostring(agent), "\\\\", "\\\\\\\\"), "\"", "\\\\\"")',
            search,
        )
        self.assertIn('filter_model=replace(replace(tostring(model)', search)
        self.assertIn('filter_night=replace(replace(tostring(night)', search)
        self.assertIn('filter_mode=replace(replace(tostring(mode)', search)
        self.assertIn('mode=\\"".filter_mode."\\"', search)
        self.assertIn('urlescape("search ".search_filter)', search)
        self.assertNotIn('replace(search_filter, " ", "%20")', search)
        self.assertIn('agent_link_name=replace(agent_name, "[|>]", "")', search)
        self.assertIn('"<".details_url."|".agent_link_name.">"', search)

    def test_night_fallback_and_link_bounds_are_utc_explicit(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn("strftime() uses the search owner's timezone", self.body)
        self.assertIn('strftime(_time, "%F")', search)
        self.assertIn('strptime(night." 00:00:00 +0000", "%F %T %z")', search)
        self.assertIn("Configure the search owner with a UTC timezone", self.readme)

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
        self.assertIn('failed_runs>0', search)
        self.assertIn('coalesce(safety_passed, 0)<coalesce(safety_total, 0)', search)
        self.assertIn('|agent evals>', search)
        self.assertIn('no run expected in the last 26 h', search)

    def test_pending_rows_wait_for_deadline_and_message_is_capped(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn("deadline_epoch<now()", search)
        self.assertIn('status!="PENDING"', search)
        self.assertIn("substr(report_message, 1, 400)", search)
        self.assertIn("cron_schedule = 13 6 * * *", self.body)
        self.assertIn("dispatch.earliest_time = -48h", self.body)

    def test_report_includes_only_the_24_hours_after_settlement(self):
        search = self.body.split("search = ", 1)[1]
        self.assertIn(
            "settle_time=if(run_events>0, latest_run_time, tonumber(deadline_epoch))",
            search,
        )
        self.assertIn(
            'settle_time>=relative_time(now(), "-24h") AND settle_time<now()',
            search,
        )
        self.assertRegex(self.body, r"(?m)^dispatch\.earliest_time = -48h$")


if __name__ == "__main__":
    unittest.main()
