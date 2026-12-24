import configparser
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _conf(path):
    parser = configparser.RawConfigParser(strict=False, delimiters=("=",), comment_prefixes=("#",))
    parser.optionxform = str
    parser.read_string(re.sub(r"\\\n\s*", " ", (ROOT / path).read_text()))
    return parser


class NamedReviewsTest(unittest.TestCase):
    def test_each_review_is_a_report_that_only_runs_by_name(self):
        searches = _conf("default/savedsearches.conf")
        macros = {re.sub(r"\(\d+\)$", "", name) for name in _conf("default/macros.conf").sections()}
        reviews = [name for name in searches.sections() if name.startswith("homelab_review_")]
        self.assertEqual(len(reviews), 4)
        for name in reviews:
            with self.subTest(name):
                review = searches[name]
                self.assertEqual(
                    (review["enableSched"], review["disabled"], review["action.zammad"]), ("0", "0", "0")
                )
                self.assertIn("dispatch.earliest_time", review)
                used = set(re.findall(r"`(\w+)", review["search"]))
                self.assertLessEqual(used, macros)


if __name__ == "__main__":
    unittest.main()
