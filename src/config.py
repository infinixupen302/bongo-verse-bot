import os
from typing import Dict, Any
from dotenv import load_dotenv

# Load local .env if present
load_dotenv()

# =========================================================
# REQUIRED CREDENTIALS CHECK
# =========================================================

REQUIRED_VARS = [
    "BOT_TOKEN",
    "ADMIN_ID",
    "RAZORPAY_KEY_ID",
    "RAZORPAY_KEY_SECRET",
    "RAZORPAY_WEBHOOK_SECRET",
    "PREMIUM_CHANNEL_ID",
]

missing_vars = [var for var in REQUIRED_VARS if not os.getenv(var)]
if missing_vars:
    raise ValueError(f"Missing required environment variable(s): {', '.join(missing_vars)}")

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")

try:
    ADMIN_ID: int = int(os.getenv("ADMIN_ID", "0"))
except ValueError:
    raise ValueError("ADMIN_ID must be a valid integer")

RAZORPAY_KEY_ID: str = os.getenv("RAZORPAY_KEY_ID", "")
RAZORPAY_KEY_SECRET: str = os.getenv("RAZORPAY_KEY_SECRET", "")
RAZORPAY_WEBHOOK_SECRET: str = os.getenv("RAZORPAY_WEBHOOK_SECRET", "")
PREMIUM_CHANNEL_ID: str = os.getenv("PREMIUM_CHANNEL_ID", "")

# Google Sheets Configuration
SHEET_ID: str = os.getenv("SHEET_ID", "1SHkWYfQ3MTB2bHdjsbYFM9mF35v0UTYljvGXU4vRRxU")
SHEET_NAME: str = os.getenv("SHEET_NAME", "Sheet1")
PAYMENTS_SHEET_NAME: str = os.getenv("PAYMENTS_SHEET_NAME", "Payments")
EXPIRED_SHEET_NAME: str = os.getenv("EXPIRED_SHEET_NAME", "Expired")

# Credentials path: Render secret file vs local file
IS_RENDER: bool = bool(os.getenv("RENDER"))

if os.getenv("GOOGLE_CREDENTIALS"):
    GOOGLE_CREDENTIALS = os.getenv("GOOGLE_CREDENTIALS", "")
elif IS_RENDER and os.path.exists("/etc/secrets/google-service-account.json"):
    GOOGLE_CREDENTIALS = "/etc/secrets/google-service-account.json"
else:
    GOOGLE_CREDENTIALS = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "credentials",
        "google-service-account.json",
    )

# Telegram Webhook Configuration
TELEGRAM_WEBHOOK_URL: str = os.getenv(
    "TELEGRAM_WEBHOOK_URL",
    "https://bongo-verse-bot.onrender.com/telegram/webhook",
)
TELEGRAM_WEBHOOK_SECRET: str = os.getenv("TELEGRAM_WEBHOOK_SECRET", "")
SET_WEBHOOK: bool = os.getenv("SET_WEBHOOK", "").lower() in ("true", "1", "yes") or IS_RENDER

# =========================================================
# CENTRALIZED SUBSCRIPTION PLANS (SINGLE SOURCE OF TRUTH)
# =========================================================

PLANS: Dict[str, Dict[str, Any]] = {
    "1m": {
        "id": "1m",
        "name": "1 Month",
        "amount": 59,
        "days": 30,
        "description": "Bongo Verse Premium - 1 Month",
    },
    "3m": {
        "id": "3m",
        "name": "3 Months",
        "amount": 159,
        "days": 90,
        "description": "Bongo Verse Premium - 3 Months",
    },
    "6m": {
        "id": "6m",
        "name": "6 Months",
        "amount": 309,
        "days": 180,
        "description": "Bongo Verse Premium - 6 Months",
    },
    "1y": {
        "id": "1y",
        "name": "1 Year",
        "amount": 599,
        "days": 365,
        "description": "Bongo Verse Premium - 1 Year",
    },
    "2y": {
        "id": "2y",
        "name": "2 Years",
        "amount": 999,
        "days": 730,
        "description": "Bongo Verse Premium - 2 Years",
    },
}

def get_plan_by_id(plan_id: str) -> Dict[str, Any] | None:
    """Retrieve plan by key identifier (e.g. '1m', '3m')."""
    return PLANS.get(plan_id)

def get_plan_by_name_or_desc(text: str) -> Dict[str, Any] | None:
    """Retrieve plan by matching plan name or description text."""
    if not text:
        return None
    text_lower = text.lower()
    for plan in PLANS.values():
        if plan["name"].lower() in text_lower:
            return plan
        if plan["id"] in text_lower.split("_"):
            return plan
    return None
