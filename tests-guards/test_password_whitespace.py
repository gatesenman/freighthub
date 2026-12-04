"""New login passwords must not be whitespace-only or untrimmed."""
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "freight-hub"))
from app.server import check_new_password, MIN_PASSWORD  # noqa: E402


class PasswordWhitespaceTests(unittest.TestCase):
    def test_whitespace_only_is_rejected(self):
        pw = " " * MIN_PASSWORD
        err = check_new_password(pw)
        self.assertIsNotNone(err)
        self.assertTrue(isinstance(err, str) and len(err) > 0)

    def test_leading_trailing_spaces_rejected(self):
        err = check_new_password("  pass12  ")
        self.assertIsNotNone(err)

    def test_normal_eight_char_password_still_ok(self):
        self.assertIsNone(check_new_password("password"))


if __name__ == "__main__":
    unittest.main()
