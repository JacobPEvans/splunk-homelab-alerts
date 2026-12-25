import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STANZA = "HomelabAlert - web proxy refused an address"


class WebProxyAddressAlertTest(unittest.TestCase):
    def test_only_a_refused_target_given_as_an_address_is_read(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        body = text.split(f"[{STANZA}]\n", 1)[1].split("\n[", 1)[0]
        pattern = re.search(r'^\s*\| rex "(.+)" \\$', body, re.MULTILINE).group(1)
        # Splunk names a capture group `(?<name>...)`; Python needs `(?P<name>...)`.
        refused = re.compile(re.sub(r"\(\?<(\w+)>", r"(?P<\1>", pattern))

        for rest, asked in (
            ("TCP_DENIED/403 3900 GET http://192.0.2.7/admin - HIER_NONE/- text/html", "192.0.2.7"),
            ("TCP_DENIED/403 3900 CONNECT 192.0.2.7:443 - HIER_NONE/- text/html", "192.0.2.7"),
            ("TCP_DENIED/403 3900 CONNECT [2001:db8::7]:443 - HIER_NONE/- text/html", "[2001:db8::7]"),
            ("TCP_DENIED/403 3900 CONNECT page.example:443 - HIER_NONE/- text/html", None),
            ("TCP_DENIED/403 3900 CONNECT 192.0.2.7.page.example:443 - HIER_NONE/- text/html", None),
            ("TCP_TUNNEL/200 3900 CONNECT 192.0.2.7:443 - HIER_DIRECT/192.0.2.7 -", None),
        ):
            with self.subTest(rest):
                found = refused.search(f"1798179251.122     33 198.51.100.4 {rest}")
                self.assertEqual(found and found.groupdict(), asked and {"client": "198.51.100.4", "asked": asked})


if __name__ == "__main__":
    unittest.main()
