import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ("homelab_alert_recovered", "homelab_alert_recovered_critical")
MACRO = "homelab_recovered_alerts(1)"
SPAN_SECONDS = {"m": 60, "h": 3600, "d": 86400}


def stanza(text, name):
    start = text.index(f"[{name}]\n")
    end = text.find("\n[", start + 1)
    return text[start:] if end == -1 else text[start:end]


def setting(body, key):
    return re.search(rf"(?m)^{re.escape(key)} = (.+)$", body).group(1)


def span_seconds(value):
    match = re.fullmatch(r"-?(\d+)([mhd])", value.strip())
    if match is None:
        raise AssertionError(f"unsupported time span: {value!r}")
    return int(match.group(1)) * SPAN_SECONDS[match.group(2)]


def cron_minutes(field):
    minutes = set()
    for part in field.split(","):
        span, _, step = part.partition("/")
        step = int(step) if step else 1
        if span == "*":
            first, last = 0, 59
        elif "-" in span:
            first, last = (int(bound) for bound in span.split("-"))
        else:
            first = last = int(span)
        minutes.update(range(first, last + 1, step))
    return minutes


class RecoveredAlertsReportTest(unittest.TestCase):
    def setUp(self):
        self.saved = (ROOT / "default/savedsearches.conf").read_text()
        self.macros = (ROOT / "default/macros.conf").read_text()
        self.bodies = {name: stanza(self.saved, name) for name in REPORTS}

    def test_reports_are_enabled_per_result(self):
        for body in self.bodies.values():
            self.assertIn("\ndisabled = 0\n", body)
            self.assertIn("\nalert.digest_mode = 0\n", body)

    def test_one_message_per_alert_and_firing_suppressed_for_the_whole_window(self):
        for body in self.bodies.values():
            self.assertIn("\nalert.suppress = 1\n", body)
            self.assertIn("\nalert.suppress.fields = savedsearch_name,fired_at\n", body)
            self.assertGreaterEqual(
                span_seconds(setting(body, "alert.suppress.period")),
                span_seconds(setting(body, "dispatch.earliest_time")),
            )

    def test_each_report_reads_one_topic_on_its_own_off_the_hour_cadence(self):
        schedules = []
        for name, body in self.bodies.items():
            call = re.fullmatch(
                r"`homelab_recovered_alerts\((\w+)\)`", setting(body, "search")
            )
            self.assertIsNotNone(call, "search must be one call of the macro")
            topic = "critical" if name.endswith("_critical") else "alert"
            self.assertEqual(call.group(1), topic)
            self.assertEqual(setting(body, "alert.severity"), "1")

            minutes = cron_minutes(setting(body, "cron_schedule").split()[0])
            self.assertFalse(minutes & {0, 15, 30, 45})
            schedules.append(minutes)
        self.assertNotEqual(schedules[0], schedules[1])

    def test_recovery_keeps_the_topic_with_or_without_area_tags(self):
        body = stanza(self.macros, MACRO)
        path = re.search(r'rex field=action\.webhook\.param\.url "[^"]+/([^"]+)"', body).group(1)
        pattern = re.compile(path.replace("(?<", "(?P<"))
        for value, topic, area in (
            ("keystone?priority=high", "keystone", None),
            ("alert?priority=high", "alert", None),
            ("$result.severity$?tpl=yes&tags=$result.hub_tags$", "$result.severity$", None),
            ("critical", "critical", None),
            ("critical?tpl=yes&tags=storage", "critical", "storage"),
            ("alert?tpl=yes&tags=storage,firing", "alert", "storage"),
            ("$result.severity$?tpl=yes&tags=automation,firing", "$result.severity$", "automation"),
        ):
            with self.subTest(path=value):
                self.assertEqual(pattern.match(value).groupdict(), {"topic": topic, "area": area})
        self.assertIn("area=coalesce(rule_area,area,", body)
        self.assertIn("topic=coalesce(level,topic)", body)
        self.assertIn("table app, savedsearch_name, topic, area]", body)
        self.assertIn("table savedsearch_name, area, last_fired, last_check, proof, fired_at", body)
        self.assertIn(
            'where topic="$topic$" OR ("$topic$"="alert" AND (topic="info" OR topic="observability" OR topic="keystone" OR like(topic,"%result.severity%")))',
            body,
        )

    def test_the_macro_never_reads_its_own_reports(self):
        body = stanza(self.macros, MACRO)

        self.assertIn('savedsearch_name!="homelab_alert_recovered*"', body)

    def test_a_run_is_healthy_only_when_it_read_events_and_returned_none(self):
        body = stanza(self.macros, MACRO)

        self.assertIn("tonumber(result_count)=0 AND tonumber(event_count)>0", body)
        self.assertIn("info!=granted", body)
        self.assertIn('info="completed"', body)
        self.assertIn("disabled=0 is_scheduled=1", body)
        self.assertIn("now()-checked_at<=checked_at-third_at+600", body)

    def test_a_quiet_day_never_closes_an_alert_about_missing_data(self):
        body = stanza(self.macros, MACRO)

        self.assertIn("hits_without_events=0 AND stays_open=0", body)
        pattern = re.search(r'match\(savedsearch_name,"([^"]+)"\)', body).group(1)
        about_silence = re.compile(
            r"(?i)silence|no (successful|matching)|reported offline"
        )
        names = []
        for name in re.findall(r"(?m)^\[([^\]]+)\]", self.saved):
            found = re.search(r"(?m)^description = (.+)$", stanza(self.saved, name))
            if found and about_silence.search(found.group(1)):
                names.append(name)
        self.assertIn("HomelabAlert - nightly backup silent", names)
        for name in names:
            self.assertRegex(name, pattern)

    def test_a_silence_that_is_only_new_for_a_day_is_never_called_recovered(self):
        body = stanza(self.macros, MACRO)

        names = [
            name
            for name in re.findall(r"(?m)^\[([^\]]+)\]", self.saved)
            if "`homelab_new_silence(" in stanza(self.saved, name)
        ]
        self.assertTrue(names)
        for name in names:
            self.assertIn(f'savedsearch_name!="{name}"', body)

    def test_a_quiet_day_never_closes_an_event_a_person_has_to_look_at(self):
        body = stanza(self.macros, MACRO)

        pattern = re.search(r'match\(savedsearch_name,"([^"]+)"\)', body).group(1)
        for name in (
            "openbao_privileged_use",
            "openbao_window_rbac_write",
            "unifi_ips_threat",
            "mac_kernel_panic_jetsam_arrival",
        ):
            self.assertRegex(name, pattern)

    def test_a_quiet_day_needs_24_hours_without_a_failed_run(self):
        body = stanza(self.macros, MACRO)

        self.assertIn(
            '_time>=relative_time(now(),"-24h") AND (info!="completed" OR '
            'coalesce(fully_completed_search,"true")!="true"))) AS failed_runs',
            body,
        )
        self.assertIn("quiet_runs=3 AND failed_runs=0", body)

    def test_the_proof_says_no_hit_for_24_hours(self):
        body = stanza(self.macros, MACRO)

        self.assertIn(
            'fired_at<relative_time(now(),"-24h"),"no hit for 24 hours")', body
        )
        self.assertIn("last_check, proof, fired_at", body)

    def test_the_macro_definition_is_one_line(self):
        body = stanza(self.macros, MACRO)

        definitions = [
            line for line in body.splitlines() if line.startswith("definition = ")
        ]
        self.assertEqual(len(definitions), 1)
        self.assertFalse(definitions[0].endswith("\\"))

    def test_no_other_stanza_borrows_the_recovered_prefix(self):
        names = re.findall(r"(?m)^\[([^\]]+)\]", self.saved)

        self.assertEqual(
            sorted(n for n in names if n.startswith("homelab_alert_recovered")),
            sorted((*REPORTS, "homelab_alert_recovered_jobs")),
        )


if __name__ == "__main__":
    unittest.main()
