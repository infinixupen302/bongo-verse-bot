import hmac
import json
import logging
from contextlib import asynccontextmanager

from fastapi import (
    FastAPI,
    Request,
    HTTPException,
    status,
)
from telegram import Update

from .config import (
    TELEGRAM_WEBHOOK_URL,
    TELEGRAM_WEBHOOK_SECRET,
    SET_WEBHOOK,
)
from .bot import build_application
from .payments import verify_webhook_signature
from .services.subscription import process_payment_link_paid

logger = logging.getLogger(__name__)

# Initialize Telegram application
telegram_application = build_application()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage lifecycle of the FastAPI application and Telegram bot:
    - Initialize and start Telegram bot engine.
    - Conditionally register webhook (Render production only).
    - Gracefully terminate on shutdown.
    """
    logger.info("Initializing Telegram application...")
    await telegram_application.initialize()
    await telegram_application.start()

    if SET_WEBHOOK:
        webhook_kwargs = {"url": TELEGRAM_WEBHOOK_URL}
        if TELEGRAM_WEBHOOK_SECRET:
            webhook_kwargs["secret_token"] = TELEGRAM_WEBHOOK_SECRET

        await telegram_application.bot.set_webhook(**webhook_kwargs)
        logger.info(f"✅ Telegram webhook registered: {TELEGRAM_WEBHOOK_URL}")
    else:
        logger.info("ℹ️ Local/Development mode: skipping Telegram set_webhook registration.")

    try:
        yield
    finally:
        logger.info("Shutting down Telegram application...")
        await telegram_application.stop()
        await telegram_application.shutdown()


app = FastAPI(
    title="Bongo Verse Premium Webhook Service",
    lifespan=lifespan,
)


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/", status_code=status.HTTP_200_OK)
async def health_check():
    """Health check endpoint for Render and monitoring."""
    return {
        "status": "ok",
        "service": "Bongo Verse Premium Webhook Server",
    }


# =========================================================
# TELEGRAM WEBHOOK ENDPOINT
# =========================================================

@app.post("/telegram/webhook")
async def telegram_webhook(request: Request):
    """Receive and process incoming Telegram Bot API updates."""
    if TELEGRAM_WEBHOOK_SECRET:
        secret_header = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
        if not hmac.compare_digest(secret_header, TELEGRAM_WEBHOOK_SECRET):
            logger.warning("Rejected Telegram webhook request with invalid secret token.")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid Telegram secret token",
            )

    try:
        data = await request.json()
        update = Update.de_json(data, telegram_application.bot)
        if update:
            await telegram_application.process_update(update)
        return {"status": "ok"}
    except Exception as e:
        logger.error(f"Error handling Telegram webhook update: {e}")
        # Return 200 OK to prevent Telegram retry spam on malformed updates
        return {"status": "error_logged"}


# =========================================================
# RAZORPAY WEBHOOK ENDPOINT
# =========================================================

@app.post("/webhook/razorpay")
async def razorpay_webhook(request: Request):
    """
    Receive, verify, and idempotently process Razorpay webhooks.
    Only processes payment_link.paid events.
    """
    body = await request.body()
    signature = request.headers.get("X-Razorpay-Signature", "")

    if not signature:
        logger.warning("Razorpay webhook received without signature.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing Razorpay signature",
        )

    # 1. Verify HMAC Signature
    if not verify_webhook_signature(body, signature):
        logger.warning("Invalid Razorpay webhook signature received.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid signature",
        )

    # 2. Parse JSON payload
    try:
        data = json.loads(body.decode("utf-8"))
    except Exception as e:
        logger.error(f"Failed to decode Razorpay webhook JSON: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON payload",
        )

    event = data.get("event")
    logger.info(f"Verified Razorpay event received: {event}")

    # 3. Filter event type
    if event != "payment_link.paid":
        return {
            "status": "ignored",
            "event": event,
        }

    payload = data.get("payload", {})
    payment_link_entity = payload.get("payment_link", {}).get("entity", {})
    payment_entity = payload.get("payment", {}).get("entity", {})

    if not payment_link_entity or not payment_entity:
        logger.error("Incomplete entity data in Razorpay webhook payload.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incomplete payment entities in payload",
        )

    # 4. Delegate to Idempotent Subscription Service
    try:
        result = await process_payment_link_paid(
            payment_link_entity=payment_link_entity,
            payment_entity=payment_entity,
            bot=telegram_application.bot,
        )
        return result
    except Exception as e:
        logger.error(f"Error in payment processing pipeline: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Payment processing error",
        )
