import unittest
import hmac
import hashlib
from datetime import datetime

from src.config import PLANS, get_plan_by_id, get_plan_by_name_or_desc, RAZORPAY_WEBHOOK_SECRET
from src.sheets import parse_date, _normalize_record
from src.payments import verify_webhook_signature


class TestUnits(unittest.TestCase):
    def test_plans_configuration(self):
        """Verify all 5 required plans are configured with exact prices and durations."""
        expected = {
            "1m": {"amount": 59, "days": 30},
            "3m": {"amount": 159, "days": 90},
            "6m": {"amount": 309, "days": 180},
            "1y": {"amount": 599, "days": 365},
            "2y": {"amount": 999, "days": 730},
        }
        for plan_id, vals in expected.items():
            self.assertIn(plan_id, PLANS)
            self.assertEqual(PLANS[plan_id]["amount"], vals["amount"])
            self.assertEqual(PLANS[plan_id]["days"], vals["days"])

        # Test lookup helpers
        self.assertEqual(get_plan_by_id("1m")["amount"], 59)
        self.assertEqual(get_plan_by_name_or_desc("Bongo Verse Premium - 3 Months")["id"], "3m")
        self.assertEqual(get_plan_by_name_or_desc("tg_123_6m_1700000000")["id"], "6m")

    def test_date_parsing(self):
        """Verify date parser handles multiple formats and rejects Lifetime."""
        self.assertIsNone(parse_date("Lifetime"))
        self.assertIsNone(parse_date("∞"))
        self.assertIsNone(parse_date(""))

        dt1 = parse_date("02/21/2025")
        self.assertIsNotNone(dt1)
        self.assertEqual(dt1.month, 2)
        self.assertEqual(dt1.day, 21)
        self.assertEqual(dt1.year, 2025)

        dt2 = parse_date("2026-11-16")
        self.assertIsNotNone(dt2)
        self.assertEqual(dt2.year, 2026)
        self.assertEqual(dt2.month, 11)
        self.assertEqual(dt2.day, 16)

    def test_header_normalization(self):
        """Verify trailing space bug fix: 'Username ' is normalized to 'Username'."""
        record = {
            "ID": "12345",
            "Username ": "@testuser",
            "Name": "Tester",
        }
        normalized = _normalize_record(record)
        self.assertEqual(normalized.get("Username"), "@testuser")
        self.assertEqual(normalized.get("Username "), "@testuser")
        self.assertEqual(normalized.get("Name"), "Tester")

    def test_razorpay_signature_verification(self):
        """Verify valid vs tampered Razorpay webhook signature."""
        body = b'{"event":"payment_link.paid"}'
        valid_sig = hmac.new(
            RAZORPAY_WEBHOOK_SECRET.encode("utf-8"),
            body,
            hashlib.sha256,
        ).hexdigest()

        self.assertTrue(verify_webhook_signature(body, valid_sig))
        self.assertFalse(verify_webhook_signature(body, "invalid_signature"))
        self.assertFalse(verify_webhook_signature(b'{"tampered": true}', valid_sig))
        self.assertFalse(verify_webhook_signature(body, ""))


if __name__ == "__main__":
    unittest.main()
