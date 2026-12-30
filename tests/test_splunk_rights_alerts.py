import re
import unittest
from pathlib import Path


SAVED = (Path(__file__).resolve().parents[1] / "default/savedsearches.conf").read_text()


def stanza(name):
    return SAVED.split(f"[{name}]\n", 1)[1].split("\n[", 1)[0]


class SplunkRightsAlertsTest(unittest.TestCase):
    def test_only_a_search_that_names_an_audit_index_counts(self):
        body = stanza("HomelabAlert - audit index searched by another login")
        names_audit = re.compile(re.search(r'regex query="(.+)" \\', body)[1])

        for query in (
            "index=_audit user=x",
            "index = openbao_audit",
            'index="genai_audit"',
            "index=_configtracker",
            "index=_*",
            "index=*audit*",
            "index=openbao*",
            "where index IN (os, _audit)",
            "where index IN (*audit)",
        ):
            with self.subTest(query=query):
                self.assertRegex(query, names_audit)
        for query in ("index=*", "index=os _audit", "index=openbao", "index=_internal", "index=os | search index_audit=1"):
            with self.subTest(query=query):
                self.assertNotRegex(query, names_audit)

    def test_rights_are_compared_with_the_days_before(self):
        body = stanza("HomelabAlert - Splunk rights changed")

        self.assertIn("dispatch.earliest_time = -40d", body)
        self.assertIn('where first >= relative_time(now(), "-70m")', body)


if __name__ == "__main__":
    unittest.main()
