import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOSS = 'index=llm sourcetype=mlx:cluster "Distributed runtime is no longer serviceable"'


class MacClusterLinkAlertTest(unittest.TestCase):
    def setUp(self):
        self.saved = (ROOT / "default/savedsearches.conf").read_text()

    def stanza(self, name):
        start = self.saved.index(f"[HomelabAlert - {name}]\n")
        return self.saved[start : self.saved.index("\n[", start + 1)]

    def test_one_loss_is_an_ordinary_alert_and_three_in_a_day_are_critical(self):
        for name, severity, window in (
            ("Mac cluster link lost", "4", "-10m"),
            ("Mac cluster link lost repeatedly", "5", "-24h"),
        ):
            with self.subTest(name):
                body = self.stanza(name)
                self.assertIn(f"search = {LOSS}", body)
                self.assertIn(f"\nalert.severity = {severity}\n", body)
                self.assertIn(f"\ndispatch.earliest_time = {window}\n", body)
        repeated = self.stanza("Mac cluster link lost repeatedly")
        self.assertIn("bin _time span=1m \\\n    | stats dc(_time) AS losses BY host \\\n    | where losses>=3", repeated)

    def test_both_alerts_are_reported_as_over(self):
        macros = (ROOT / "default/macros.conf").read_text()
        never_over = re.search(r'match\(savedsearch_name,"\(\?i\)([^"]+)"\)', macros).group(1)
        for name in ("Mac cluster link lost", "Mac cluster link lost repeatedly"):
            self.assertIsNone(re.search(never_over, name, re.IGNORECASE))


if __name__ == "__main__":
    unittest.main()
