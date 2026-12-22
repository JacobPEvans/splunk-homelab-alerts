import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _macro_definition(name):
    text = (ROOT / "default" / "macros.conf").read_text()
    stanza = re.search(r"^\[" + re.escape(name) + r"\]\n(.*?)(?=^\[|\Z)", text, re.S | re.M).group(1)
    definition = re.search(r"^definition\s*=\s*(.*?)(?=^\w+\s*=|\Z)", stanza, re.S | re.M).group(1)
    return definition.replace("\\\n", " ")


class S2MacroKeepsResultFields(unittest.TestCase):
    def test_hub_fields_macro_never_drops_fields_actions_read(self):
        definition = _macro_definition("homelab_s2(5)")
        self.assertIn("eval ", definition)
        self.assertNotRegex(definition, r"\|\s*(fields|table)\b")

    def test_macro_quotes_every_argument(self):
        # Splunk removes the outer quotes of a macro argument, so an unquoted text breaks the search.
        definition = _macro_definition("homelab_s2(5)")
        self.assertNotRegex(definition, r"""(?<!["'])\$(check|tier|owner|action|subject)\$""")


if __name__ == "__main__":
    unittest.main()
