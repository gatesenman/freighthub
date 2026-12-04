"""Quick-quote parser should accept fullwidth Latin country codes after NFKC."""
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "freight-hub"))
from app import quick  # noqa: E402


class QuickFullwidthTests(unittest.TestCase):
    def test_fullwidth_us_code_with_ascii_weight(self):
        p = quick.parse_quick_text("ＵＳ 2kg")
        self.assertEqual(p["country"], "US")
        self.assertEqual(p["weight"], 2.0)

    def test_fullwidth_usa_alias_and_weight(self):
        p = quick.parse_quick_text("ＵＳＡ 1.5")
        self.assertEqual(p["country"], "US")
        self.assertEqual(p["weight"], 1.5)

    def test_resolve_country_fullwidth_code(self):
        hit = quick.resolve_country("ｕｓ")
        # ascii already works; fullwidth should too
        hit2 = quick.resolve_country("ＵＳ")
        self.assertIsNotNone(hit2)
        self.assertEqual(hit2[0], "US")
        self.assertEqual(hit[0], "US")


if __name__ == "__main__":
    unittest.main()
