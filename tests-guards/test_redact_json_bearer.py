"""redact() must hide JSON secrets, Bearer tokens, and env-style API keys."""
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "freight-hub"))
from app.redact import redact  # noqa: E402


class RedactJsonBearerTests(unittest.TestCase):
    def test_json_password_field_is_masked(self):
        leak = "plain_secret_value"
        out = redact(f'login failed body={{"password": "{leak}", "user": "ada"}}')
        self.assertNotIn(leak, out)
        self.assertIn("***", out)

    def test_authorization_bearer_token_is_masked(self):
        leak = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.payload.sig"
        out = redact(f"Authorization: Bearer {leak}")
        self.assertNotIn(leak, out)
        self.assertIn("Bearer", out)

    def test_env_style_api_key_is_masked(self):
        leak = "sk-live-not-a-real-key-value"
        out = redact(f"config OPENAI_API_KEY={leak} enabled=1")
        self.assertNotIn(leak, out)


if __name__ == "__main__":
    unittest.main()
