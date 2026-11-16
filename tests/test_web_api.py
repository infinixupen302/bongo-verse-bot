import hmac
import hashlib
import json
import unittest
from unittest.mock import patch, AsyncMock
from fastapi.testclient import TestClient

from src.web import app
from src.config import RAZORPAY_WEBHOOK_SECRET, TELEGRAM_WEBHOOK_SECRET


class TestWebApi(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app, raise_server_exceptions=False)

    def test_health_check(self):
        """GET / returns 200 OK and health status."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data.get("status"), "ok")

    @patch("src.web.Update.de_json")
    def test_telegram_webhook_valid(self, mock_de_json):
        """POST /telegram/webhook accepts valid Telegram update payload."""
        mock_de_json.return_value = None  # Mock parsing

        headers = {}
        if TELEGRAM_WEBHOOK_SECRET:
            headers["X-Telegram-Bot-Api-Secret-Token"] = TELEGRAM_WEBHOOK_SECRET

        payload = {
            "update_id": 123456,
            "message": {
                "message_id": 1,
                "date": 1700000000,
                "chat": {"id": 123, "type": "private"},
                "text": "/start",
            },
        }

        response = self.client.post("/telegram/webhook", json=payload, headers=headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_telegram_webhook_invalid_secret(self):
        """POST /telegram/webhook rejects invalid secret token if configured."""
        if not TELEGRAM_WEBHOOK_SECRET:
            self.skipTest("TELEGRAM_WEBHOOK_SECRET is not configured")

        headers = {"X-Telegram-Bot-Api-Secret-Token": "wrong_secret"}
        response = self.client.post("/telegram/webhook", json={"update_id": 1}, headers=headers)
        self.assertEqual(response.status_code, 403)

    def test_razorpay_webhook_missing_signature(self):
        """POST /webhook/razorpay rejects payload when signature header is missing."""
        response = self.client.post("/webhook/razorpay", content=b"{}")
        self.assertEqual(response.status_code, 400)
        self.assertIn("Missing Razorpay signature", response.json().get("detail", ""))

    def test_razorpay_webhook_invalid_signature(self):
        """POST /webhook/razorpay rejects payload when signature is invalid."""
        headers = {"X-Razorpay-Signature": "invalid_sig_abc"}
        response = self.client.post("/webhook/razorpay", content=b'{"test": 1}', headers=headers)
        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid signature", response.json().get("detail", ""))

    def test_razorpay_webhook_ignore_unsupported_event(self):
        """POST /webhook/razorpay ignores non-payment_link.paid events."""
        body = json.dumps({"event": "order.paid"}).encode("utf-8")
        sig = hmac.new(RAZORPAY_WEBHOOK_SECRET.encode("utf-8"), body, hashlib.sha256).hexdigest()

        response = self.client.post("/webhook/razorpay", content=body, headers={"X-Razorpay-Signature": sig})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get("status"), "ignored")

    @patch("src.web.process_payment_link_paid", new_callable=AsyncMock)
    def test_razorpay_webhook_valid_paid_event(self, mock_process):
        """POST /webhook/razorpay verifies signature and delegates to payment service."""
        mock_process.return_value = {"status": "success", "payment_link_id": "plink_123"}

        payload = {
            "event": "payment_link.paid",
            "payload": {
                "payment_link": {"entity": {"id": "plink_123", "reference_id": "tg_123_1m_1"}},
                "payment": {"entity": {"id": "pay_123", "created_at": 1700000000}},
            },
        }
        body = json.dumps(payload).encode("utf-8")
        sig = hmac.new(RAZORPAY_WEBHOOK_SECRET.encode("utf-8"), body, hashlib.sha256).hexdigest()

        response = self.client.post("/webhook/razorpay", content=body, headers={"X-Razorpay-Signature": sig})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get("status"), "success")
        mock_process.assert_called_once()


if __name__ == "__main__":
    unittest.main()
