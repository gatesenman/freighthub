"""CSRF origin_ok must reject non-http(s) origins even when netloc matches Host."""
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "freight-hub"))
from app.server import origin_ok  # noqa: E402


class _Req:
    def __init__(self, origin, host):
        self.headers = {}
        if origin is not None:
            self.headers["origin"] = origin
        if host is not None:
            self.headers["host"] = host
        self.client = None


class OriginSchemeTests(unittest.TestCase):
    def test_file_origin_with_matching_host_is_rejected(self):
        self.assertFalse(origin_ok(_Req("file://localhost", "localhost"), [], False))

    def test_ftp_origin_with_matching_host_is_rejected(self):
        self.assertFalse(origin_ok(_Req("ftp://localhost:8765", "localhost:8765"), [], False))

    def test_javascript_origin_is_rejected(self):
        self.assertFalse(origin_ok(_Req("javascript:alert(1)", "localhost"), [], False))

    def test_same_origin_http_still_allowed(self):
        self.assertTrue(origin_ok(_Req("http://localhost:8765", "localhost:8765"), [], False))

    def test_missing_origin_still_allowed_for_non_browser(self):
        self.assertTrue(origin_ok(_Req(None, "localhost:8765"), [], False))


if __name__ == "__main__":
    unittest.main()
