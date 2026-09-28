import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")
RAZORPAY_WEBHOOK_SECRET = os.getenv("RAZORPAY_WEBHOOK_SECRET")
SHEET_ID = "1SHkWYfQ3MTB2bHdjsbYFM9mF35v0UTYljvGXU4vRRxU"
SHEET_NAME = "Sheet1"
PAYMENTS_SHEET_NAME = "Payments"
GOOGLE_CREDENTIALS = (
    "/etc/secrets/google-service-account.json"
    if os.getenv("RENDER")
    else "credentials/google-service-account.json"
)
PREMIUM_CHANNEL_ID = os.getenv("PREMIUM_CHANNEL_ID")
EXPIRED_SHEET_NAME = "Expired"
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is missing from .env")

if not ADMIN_ID:
    raise ValueError("ADMIN_ID is missing from .env")

if not RAZORPAY_KEY_ID:
    raise ValueError("RAZORPAY_KEY_ID is missing from .env")

if not RAZORPAY_KEY_SECRET:
    raise ValueError("RAZORPAY_KEY_SECRET is missing from .env")
RAZORPAY_WEBHOOK_SECRET = os.getenv("RAZORPAY_WEBHOOK_SECRET")

if not RAZORPAY_WEBHOOK_SECRET:
    raise ValueError("RAZORPAY_WEBHOOK_SECRET is missing from .env")
if not PREMIUM_CHANNEL_ID:
    raise ValueError("PREMIUM_CHANNEL_ID is missing in .env")