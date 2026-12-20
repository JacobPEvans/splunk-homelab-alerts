import configparser
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEARCH_NAMES = ("app_container_error_spike", "iac_run_failed")


def parse_conf(path):
    parser = configparser.ConfigParser(
        interpolation=None,
        strict=True,
        default_section="__splunk_default__",
    )
    parser.optionxform = str
    parser.read_string(path.read_text())
    return parser


class IacAndContainerAlertsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved = parse_conf(ROOT / "default/savedsearches.conf")
        cls.macros = parse_conf(ROOT / "default/macros.conf")

    def test_both_searches_parse_and_inherit_the_zammad_action(self):
        defaults = self.saved["default"]
        self.assertEqual(defaults["action.zammad"], "1")

        for name in SEARCH_NAMES:
            with self.subTest(search=name):
                self.assertIn(name, self.saved.sections())
                stanza = self.saved[name]
                self.assertTrue(stanza["search"].strip())
                self.assertEqual(stanza.get("action.zammad", defaults["action.zammad"]), "1")
                self.assertNotEqual(stanza.get("action.zammad"), "0")
                self.assertEqual(stanza["action.zammad.param.priority"], "2 normal")

    def test_container_error_search_uses_the_shared_threshold_and_entity_fields(self):
        body = self.saved["app_container_error_spike"]["search"]
        threshold = self.macros["homelab_container_error_spike_threshold"]

        self.assertEqual(threshold["definition"], "20")
        self.assertIn("index=os sourcetype=syslog CONTAINER_NAME=*", body)
        self.assertIn("parsed_level", body)
        self.assertIn("tonumber(PRIORITY)", body)
        self.assertIn("`homelab_container_error_spike_threshold`", body)
        self.assertIn("stats count AS count by host, container", body)
        self.assertIn("table host, container, count", body)

    def test_both_searches_use_alert_five_minute_per_result_alerts(self):
        for name in SEARCH_NAMES:
            with self.subTest(search=name):
                stanza = self.saved[name]
                self.assertEqual(stanza["dispatch.earliest_time"], "-15m")
                self.assertEqual(stanza["cron_schedule"], "*/5 * * * *")
                self.assertEqual(stanza["disabled"], "0")
                self.assertEqual(stanza["alert.severity"], "4")
                self.assertIn(f'`homelab_s2("{name}","alert",', stanza["search"])
                self.assertEqual(stanza["alert.suppress"], "1")
                self.assertEqual(stanza["alert.suppress.period"], "24h")
                self.assertEqual(stanza["alert.digest_mode"], "0")

        self.assertEqual(
            self.saved["app_container_error_spike"]["alert.suppress.fields"],
            "host,container",
        )
        self.assertEqual(
            self.saved["iac_run_failed"]["alert.suppress.fields"],
            "source,template_workspace,job_id",
        )

    def test_iac_search_normalizes_failed_sources_and_suppresses_by_job(self):
        stanza = self.saved["iac_run_failed"]
        body = stanza["search"]

        self.assertIn('sourcetype="ansible:converge:run" status=failed', body)
        self.assertIn('sourcetype="ansible:converge" status=failed', body)
        self.assertIn('"Updating last status for workspace"', body)
        self.assertIn("JobExecutionProcessException", body)
        self.assertIn("template_workspace", body)
        self.assertIn("job_id", body)
        self.assertIn("table source, template_workspace, job_id, status, hosts, count", body)
        self.assertEqual(stanza["alert.suppress.fields"], "source,template_workspace,job_id")


if __name__ == "__main__":
    unittest.main()
