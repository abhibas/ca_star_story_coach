"""Tests for retries and timeouts, against the fake provider (no real model, no key).

Run from the project folder:
    .venv/bin/python -m unittest discover -s tests -v
"""

import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "evals"))

import fake_provider  # noqa: E402
from coach import llm  # noqa: E402

MESSAGES = [{"role": "system", "content": "x"}, {"role": "user", "content": "hi"}]


class RetryTests(unittest.TestCase):
    def run_mode(self, mode, hang_seconds=3):
        """Return (reply or LLMError, requests the fake provider saw)."""
        server, url = fake_provider.make_server(mode, hang_seconds=hang_seconds)
        env = {"LLM_API_KEY": "fake-key", "LLM_MODEL": "fake-model", "LLM_BASE_URL": url}
        try:
            with mock.patch.dict(os.environ, env), \
                    mock.patch.object(llm, "RETRY_WAITS", (0, 0)), \
                    mock.patch.object(llm, "TIMEOUT_SECONDS", 1):
                try:
                    outcome = llm.ask_model(MESSAGES)
                except llm.LLMError as error:
                    outcome = error
        finally:
            server.shutdown()
        return outcome, server.requests_seen

    def test_fails_once_then_recovers(self):
        outcome, seen = self.run_mode("fail_once_503")
        self.assertIsInstance(outcome, dict)
        self.assertEqual((seen, outcome["attempts"]), (2, 2))

    def test_always_503_gives_friendly_message_after_three_attempts(self):
        outcome, seen = self.run_mode("always_503")
        self.assertIsInstance(outcome, llm.LLMError)
        self.assertEqual(seen, 3)
        self.assertIn("trouble", str(outcome))
        self.assertNotIn("setup_check", str(outcome))

    def test_rate_limit_is_retried(self):
        outcome, seen = self.run_mode("rate_429")
        self.assertEqual(seen, 3)
        self.assertIn("rate limit", str(outcome))

    def test_wrong_key_is_not_retried(self):
        outcome, seen = self.run_mode("bad_key_401")
        self.assertEqual(seen, 1)
        self.assertIn("401", str(outcome))

    def test_empty_reply_is_not_retried(self):
        outcome, seen = self.run_mode("empty")
        self.assertEqual(seen, 1)
        self.assertIn("empty", str(outcome))

    def test_hang_times_out_and_gives_up(self):
        outcome, seen = self.run_mode("hang")
        self.assertEqual(seen, 3)
        self.assertIn("too long", str(outcome))


if __name__ == "__main__":
    unittest.main()
