import re
import unittest

from test_agent_evals_report import REPORT, ROOT, _conf


SILENT = {"hermes_cron_delivered_run_rate", "llm_token_usage_by_tier",
          "homelab_review_new_log_errors", "homelab_review_refused_logins",
          "homelab_review_firewall_drops", "homelab_review_index_volume"}


class DeliveryTest(unittest.TestCase):
    def test_only_silent_reports_override_the_installation_webhook(self):
        saved = _conf("default/savedsearches.conf")
        overrides = {n: saved[n]["action.webhook"] for n in saved.sections() if "action.webhook" in saved[n]}
        self.assertEqual(overrides, dict.fromkeys(SILENT | {"default"}, "0"))
        for name in saved.sections():
            with self.subTest(name=name):
                rule = saved[name]
                self.assertNotIn("action.webhook.param.url", rule)
                report = name in SILENT or name == REPORT or name.startswith("homelab_alert_recovered")
                default = None if report else saved["default"]["action.zammad"]
                self.assertEqual(rule.get("action.zammad", default), "0")

    def test_delivery_uses_the_search_level_and_area(self):
        saved = _conf("default/savedsearches.conf")
        recovered = _conf("default/macros.conf")["homelab_recovered_alerts(1)"]["definition"]
        extract, extract_topic = (r.replace("(?<", "(?P<") for r in re.findall(r'rex field=search "(.*?)" \|', recovered))
        self.assertTrue(recovered.endswith('`homelab_alert_topic("info","resolved")`'))
        for name in set(saved.sections()) - {"default"}:
            with self.subTest(name=name):
                level = {"5": "critical", "3": "alert", "1": "info"}[saved[name]["alert.severity"]]
                search = saved[name]["search"]
                # Kept as a ticket, posted to the info channel.
                if level == "alert" and re.search(r'`homelab_(s2\("[^"]+",|alert_topic\()"observability",', search):
                    level = "observability"
                if name in SILENT or saved[name].get("enableSched") == "0":
                    continue
                if name == REPORT or name == "homelab_alert_recovered_jobs":
                    state = "firing" if name == REPORT else "resolved"
                    self.assertTrue(search.endswith(f'`homelab_alert_topic("{level}","{state}")`'))
                elif name == "saved_search_failing":
                    self.assertNotIn("`", search)
                    self.assertIn('severity="alert", hub_tags="observability,firing"', search)
                elif search.endswith(f'`homelab_alert_topic("{level}","firing")`'):
                    self.assertEqual(re.search(extract_topic, search)["level"], level)
                elif name.startswith("homelab_alert_recovered"):
                    self.assertRegex(search, r'^`homelab_recovered_alerts\((alert|critical)\)`$')
                else:
                    check = re.escape(name.removeprefix("HomelabAlert - "))
                    call = rf'\| `homelab_s2\("{check}","{level}","(\w+)","[^"]+",[^,]+\)`$'
                    area = re.search(call, search)[1]
                    self.assertEqual(re.search(extract, search).groups(), (level, area))

    def test_every_summary_names_a_field_and_no_search_builds_a_link(self):
        saved = _conf("default/savedsearches.conf")
        for name in set(saved.sections()) - {"default"}:
            with self.subTest(name=name):
                search = saved[name]["search"]
                self.assertNotRegex(search, r"https?://|results_link")
                for value in re.findall(r'\bsummary=((?:[^,|"]|"[^"]*")*)', search):
                    self.assertRegex(re.sub(r'"[^"]*"', "", value), r"[a-z_]{3,}")

    def test_webhook_allowlist_is_closed_by_default(self):
        webhook = _conf("default/alert_actions.conf")["webhook"]
        self.assertEqual(webhook["enable_allowlist"], "true")
        self.assertEqual(webhook["allowlist.ntfy"], "(?!)")
        self.assertIn("[alert_actions/webhook]\nexport = system", (ROOT / "metadata/default.meta").read_text())
