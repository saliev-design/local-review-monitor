import json
import unittest
from unittest.mock import patch, mock_open
import social_monitor as monitor

class ReviewMonitorTests(unittest.TestCase):
    def test_review(self):
        self.assertTrue(monitor.looks_like_review_change("+Отличный сервис, понравилось!"))
    def test_interface(self):
        self.assertFalse(monitor.looks_like_review_change("+Настройки меню фильтр"))
    def test_skip(self):
        self.assertTrue(monitor.should_skip_draft("SKIP"))
        self.assertFalse(monitor.should_skip_draft("Спасибо за отзыв!"))
    def test_no_send_dry_run(self):
        with patch.object(monitor.subprocess, "run") as run:
            monitor.send_telegram("draft", {}, True)
            run.assert_not_called()
    def test_recipient_required(self):
        with patch.dict(monitor.os.environ, {}, clear=True), patch.object(monitor.subprocess, "run") as run:
            with self.assertRaises(ValueError):
                monitor.send_telegram("draft", {}, False)
            run.assert_not_called()
    def test_valid_config(self):
        config = {"targets":[{"platform":"Example","organization":"Example","cdp":"http://127.0.0.1:9222","url":"https://example.invalid/reviews"}]}
        with patch.object(monitor.Path, "read_text", return_value=json.dumps(config)):
            result = monitor.load_config()
            self.assertEqual(result["poll_seconds"], 3600)
    def test_invalid_config(self):
        with patch.object(monitor.Path, "read_text", return_value='{"targets":[]}'):
            with self.assertRaises(ValueError):
                monitor.load_config()
if __name__ == "__main__":
    unittest.main()
