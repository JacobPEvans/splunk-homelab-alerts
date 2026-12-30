import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STANZA = "HomelabAlert - router reached from outside"
CEF = "Jan 01 00:00:00 gw CEF:0|Ubiquiti|UniFi Network|11.1.65|"


class RouterReachedFromOutsideAlertTest(unittest.TestCase):
    def test_vpn_devices_and_outside_administrators_are_named_and_inside_ones_left_out(self):
        text = (ROOT / "default/savedsearches.conf").read_text()
        body = text.split(f"[{STANZA}]\n", 1)[1].split("\n[", 1)[0]
        # Splunk names a capture group `(?<name>...)`; Python needs `(?P<name>...)`.
        fields = re.compile(re.sub(r"\(\?<(\w+)>", r"(?P<\1>", re.search(r'\| rex "(.+)" \\$', body, re.MULTILINE).group(1)))
        private = re.compile(re.search(r'match\(src, "(.+?)"\)', body).group(1))

        vpn = "522|Teleport Client Connected|1|UNIFIhost=gw UNIFIwanId=WAN1 suser=Example Phone UNIFIclientIp=192.0.2.1"
        login = "544|Network Accessed|4|UNIFIaccessMethod=iOS UNIFIadmin=Example Admin src={} UNIFIutcTime=x"
        for event, who, outside in (
            (vpn, "Example Phone", True),
            (login.format("2001:db8::7"), "Example Admin", True),
            (login.format("203.0.113.7"), "Example Admin", True),
            (login.format("172.32.x.x"), "Example Admin", True),
            (login.format("172.31.x.x"), "Example Admin", False),
            (login.format("192.168.x.x"), "Example Admin", False),
            (login.format("10.x.x.x"), "Example Admin", False),
        ):
            with self.subTest(event):
                found = fields.search(CEF + event)
                self.assertEqual(found["device"] or found["admin"], who)
                self.assertEqual(found["src"] is None or not private.search(found["src"]), outside)


if __name__ == "__main__":
    unittest.main()
