"""Row checks must coerce numeric strings and normalize currency codes."""
import importlib.util
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location(
    "fh_web_rowcheck", ROOT / "freight-hub-web" / "app" / "rowcheck.py"
)
rowcheck = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(rowcheck)


def R(ch, total, cur="CNY", remark=""):
    return {"channel": ch, "total": total, "currency": cur, "remark": remark}


class RowcheckStringTotalTests(unittest.TestCase):
    def test_string_low_total_is_excluded_at_normal_weight(self):
        why = rowcheck.excluded_reason(R("某渠道", "8.5"), 1.0)
        self.assertTrue(why)
        self.assertIn("低于", why)

    def test_string_normal_total_is_counted_in_lowest(self):
        rows = rowcheck.mark([R("a", "143.0"), R("b", 150.0)], 1.0)
        self.assertEqual(rowcheck.lowest(rows), 143.0)

    def test_currency_with_surrounding_space_is_cny(self):
        why = rowcheck.excluded_reason(R("DHL", 143.0, cur="cny "), 1.0)
        self.assertEqual(why, "")


if __name__ == "__main__":
    unittest.main()
