import hmac
import hashlib
import razorpay
from typing import Dict, Any

from .config import (
    RAZORPAY_KEY_ID,
    RAZORPAY_KEY_SECRET,
    RAZORPAY_WEBHOOK_SECRET,
)

# Initialize Razorpay Client
client = razorpay.Client(
    auth=(
        RAZORPAY_KEY_ID,
        RAZORPAY_KEY_SECRET,
    )
)


def create_payment_link(
    amount: int | float,
    description: str,
    reference_id: str,
) -> Dict[str, Any]:
    """
    Create a Razorpay Payment Link.
    Amount is passed in INR (converted to paise).
    """
    data = {
        "amount": int(round(amount * 100)),
        "currency": "INR",
        "description": description,
        "reference_id": reference_id,
        "expire_by": None,
        "notify": {
            "sms": False,
            "email": False,
        },
        "reminder_enable": False,
    }

    return client.payment_link.create(data)


def verify_webhook_signature(body: bytes, signature: str) -> bool:
    """
    Verify the Razorpay webhook signature against the raw request body.
    Uses constant-time comparison to prevent timing attacks.
    """
    if not signature or not RAZORPAY_WEBHOOK_SECRET:
        return False

    expected_signature = hmac.new(
        RAZORPAY_WEBHOOK_SECRET.encode("utf-8"),
        body,
        hashlib.sha256,
    ).hexdigest()

    return hmac.compare_digest(signature, expected_signature)
