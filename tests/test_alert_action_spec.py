import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class AlertActionSpecTest(unittest.TestCase):
    def test_spec_declares_every_shipped_param(self):
        def params(path):
            return set(re.findall(r"(?m)^(param\.\w+) =", (ROOT / path).read_text()))

        shipped = params("default/alert_actions.conf")
        self.assertTrue(shipped)
        self.assertEqual(shipped, params("README/alert_actions.conf.spec"))


if __name__ == "__main__":
    unittest.main()
