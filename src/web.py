import asyncio
import hashlib
import hmac
import json
import os

from contextlib import asynccontextmanager

from telegram import Update
from datetime import datetime, timezone, timedelta

from fastapi import (
    FastAPI,
    Request,
    HTTPException,
)

from .config import (
    RAZORPAY_WEBHOOK_SECRET,
    BOT_TOKEN,
    PREMIUM_CHANNEL_ID,
)

from .sheets import (
    update_payment,
    activate_subscription,
    get_payment,
    find_expired_user,
    update_expired_user,
)

from .bot import build_application


TELEGRAM_WEBHOOK_URL = os.getenv(
    "TELEGRAM_WEBHOOK_URL",
    "https://bongo-verse-bot.onrender.com/telegram/webhook",
)

TELEGRAM_WEBHOOK_SECRET = os.getenv(
    "TELEGRAM_WEBHOOK_SECRET",
    "",
)


telegram_application = build_application()


@asynccontextmanager
async def lifespan(app: FastAPI):

    await telegram_application.initialize()
    await telegram_application.start()

    webhook_kwargs = {
        "url": TELEGRAM_WEBHOOK_URL,
    }

    if TELEGRAM_WEBHOOK_SECRET:
        webhook_kwargs["secret_token"] = TELEGRAM_WEBHOOK_SECRET

    await telegram_application.bot.set_webhook(**webhook_kwargs)

    print("✅ Telegram webhook set:", TELEGRAM_WEBHOOK_URL)

    try:
        yield
    finally:
        await telegram_application.stop()
        await telegram_application.shutdown()


app = FastAPI(lifespan=lifespan)


# =========================================================
# SUBSCRIPTION PLANS
# =========================================================

PLAN_DAYS = {
    "1 Month": 30,
    "3 Months": 90,
    "6 Months": 180,
    "1 Year": 365,
    "2 Years": 730,
}


# =========================================================
# TELEGRAM BOT
# =========================================================

telegram_bot = telegram_application.bot


# =========================================================
# HOME
# =========================================================

@app.get("/")
async def home():

    return {
        "status": "Bongo Verse webhook server is running"
    }


# =========================================================
# CREATE PREMIUM INVITE
# =========================================================

async def create_premium_invite():

    invite = await telegram_bot.create_chat_invite_link(
        chat_id=int(PREMIUM_CHANNEL_ID),
        member_limit=1,
        name="Bongo Verse Premium",
    )

    return invite.invite_link


# =========================================================
# TELEGRAM WEBHOOK
# =========================================================

@app.post("/telegram/webhook")
async def telegram_webhook(request: Request):

    if TELEGRAM_WEBHOOK_SECRET:
        received_secret = request.headers.get(
            "X-Telegram-Bot-Api-Secret-Token"
        )

        if not hmac.compare_digest(
            received_secret or "",
            TELEGRAM_WEBHOOK_SECRET,
        ):
            raise HTTPException(
                status_code=403,
                detail="Invalid Telegram webhook secret",
            )

    try:
        data = await request.json()
        update = Update.de_json(
            data,
            telegram_application.bot,
        )
        await telegram_application.process_update(update)

        return {"status": "ok"}

    except Exception as e:
        print("❌ Telegram webhook error:", e)
        raise HTTPException(
            status_code=500,
            detail="Telegram update processing failed",
        )


# =========================================================
# RAZORPAY WEBHOOK
# =========================================================


# Prevent concurrent processing of the same Razorpay webhook.
# A webhook retry waits until the first request has fully completed.
payment_processing_lock = asyncio.Lock()

@app.post("/webhook/razorpay")
async def razorpay_webhook(request: Request):

    async with payment_processing_lock:

        # =====================================================
        # 1. READ REQUEST
        # =====================================================

        body = await request.body()

        signature = request.headers.get(
            "X-Razorpay-Signature"
        )

        if not signature:

            raise HTTPException(
                status_code=400,
                detail="Missing Razorpay signature",
            )

        # =====================================================
        # 2. VERIFY SIGNATURE
        # =====================================================

        expected_signature = hmac.new(
            RAZORPAY_WEBHOOK_SECRET.encode(),
            body,
            hashlib.sha256,
        ).hexdigest()

        if not hmac.compare_digest(
            signature,
            expected_signature,
        ):

            raise HTTPException(
                status_code=400,
                detail="Invalid Razorpay signature",
            )

        # =====================================================
        # 3. PARSE JSON
        # =====================================================

        try:

            data = json.loads(
                body.decode("utf-8")
            )

        except json.JSONDecodeError:

            raise HTTPException(
                status_code=400,
                detail="Invalid JSON payload",
            )

        event = data.get("event")

        print(
            f"\n✅ Verified Razorpay event: {event}"
        )

        # =====================================================
        # 4. ONLY PROCESS PAYMENT_LINK.PAID
        # =====================================================

        if event != "payment_link.paid":

            print(
                f"ℹ️ Ignoring event: {event}"
            )

            return {
                "status": "ignored",
                "event": event,
            }

        payload = data.get(
            "payload",
            {},
        )

        # =====================================================
        # 5. GET PAYMENT INFORMATION
        # =====================================================

        payment_link = (
            payload
            .get(
                "payment_link",
                {},
            )
            .get(
                "entity",
                {},
            )
        )

        payment = (
            payload
            .get(
                "payment",
                {},
            )
            .get(
                "entity",
                {},
            )
        )

        payment_link_id = payment_link.get(
            "id"
        )

        payment_id = payment.get(
            "id"
        )

        if not payment_link_id or not payment_id:

            raise HTTPException(
                status_code=400,
                detail="Missing payment information",
            )

        print(
            "Payment Link ID:",
            payment_link_id,
        )

        print(
            "Payment ID:",
            payment_id,
        )

        # =====================================================
        # 6. GET EXISTING PAYMENT STATE
        # =====================================================

        existing_payment = get_payment(
            payment_link_id
        )

        if not existing_payment:

            print(
                "⚠️ Payment Link ID not found "
                "in Payments sheet."
            )

            return {
                "status": "payment_record_not_found"
            }

        status = str(
            existing_payment.get(
                "Status",
                "",
            )
        ).strip().lower()

        invite_link = str(
            existing_payment.get(
                "Invite Link",
                "",
            )
        ).strip()

        print(
            "Current payment status:",
            status,
        )

        # =====================================================
        # 7. FULLY COMPLETED PAYMENT
        # =====================================================

        if status == "paid":

            print(
                "ℹ️ Payment already fully processed."
            )

            return {
                "status": "already_processed"
            }

        # =====================================================
        # 8. UPDATE PAYMENT ID
        # =====================================================

        update_payment(
            payment_link_id=payment_link_id,
            payment_id=payment_id,
        )

        # =====================================================
        # 9. DETERMINE PLAN
        # =====================================================

        description = payment_link.get(
            "description",
            "",
        )

        plan_name = None
        plan_days = None

        for plan, days in PLAN_DAYS.items():

            if plan in description:

                plan_name = plan
                plan_days = days

                break

        if plan_days is None:

            print(
                "❌ Could not determine "
                "subscription plan."
            )

            raise HTTPException(
                status_code=400,
                detail="Unknown subscription plan",
            )

        print(
            "Plan:",
            plan_name,
        )

        # =====================================================
        # 10. GET TELEGRAM ID
        # =====================================================

        reference_id = payment_link.get(
            "reference_id",
            "",
        )

        reference_parts = reference_id.split(
            "_"
        )

        if len(reference_parts) < 2:

            raise HTTPException(
                status_code=400,
                detail="Invalid reference ID",
            )

        tg_id = reference_parts[1]

        print(
            "Telegram ID:",
            tg_id,
        )

        # =====================================================
        # 11. GET TELEGRAM PROFILE
        # =====================================================

        try:

            chat = await telegram_bot.get_chat(
                chat_id=int(tg_id)
            )

        except Exception as e:

            print(
                "❌ Failed to get Telegram profile:",
                e,
            )

            raise HTTPException(
                status_code=500,
                detail="Failed to get Telegram profile",
            )

        name = chat.first_name or ""

        if chat.last_name:

            name = (
                f"{name} {chat.last_name}"
            ).strip()

        username = (
            f"@{chat.username}"
            if chat.username
            else "N/A"
        )

        print(
            "Telegram Name:",
            name,
        )

        print(
            "Telegram Username:",
            username,
        )

        # =====================================================
        # 12. PAYMENT DATE
        # =====================================================

        created_at = payment.get(
            "created_at"
        )

        if not created_at:

            raise HTTPException(
                status_code=400,
                detail="Missing payment creation time",
            )

        ist = timezone(
            timedelta(
                hours=5,
                minutes=30,
            )
        )

        payment_dt = datetime.fromtimestamp(
            created_at,
            tz=ist,
        )

        payment_date = payment_dt.strftime(
            "%m/%d/%Y"
        )

        print(
            "Payment Date:",
            payment_date,
        )

        # =====================================================
        # 13. CHECK WHETHER THIS IS A RENEWAL
        # =====================================================

        expired_user = None

        try:

            expired_user = find_expired_user(
                tg_id
            )

        except Exception as e:

            print(
                "⚠️ Could not check Expired sheet:",
                e,
            )

        is_renewal = expired_user is not None

        if is_renewal:

            print(
                "🔄 Renewal detected for:",
                tg_id,
            )

        else:

            print(
                "🆕 New/active subscriber:",
                tg_id,
            )

        # =====================================================
        # 14. UNBAN PREVIOUSLY EXPIRED USER
        # =====================================================

        # IMPORTANT:
        #
        # Cleanup bans expired users and leaves them banned.
        #
        # If they later renew, they MUST be unbanned before
        # they can use the new invite link.
        #
        # This step only runs for users found in Expired sheet.

        if is_renewal:

            try:

                await telegram_bot.unban_chat_member(
                    chat_id=int(PREMIUM_CHANNEL_ID),
                    user_id=int(tg_id),
                    only_if_banned=True,
                )

                print(
                    "✅ Previously expired user unbanned:",
                    tg_id,
                )

                # Update old Expired record.
                #
                # The user will now receive a new subscription
                # in Sheet1.

                update_expired_user(
                    tg_id=tg_id,
                    status="Renewed",
                )

            except Exception as e:

                print(
                    "❌ Failed to unban renewal user:",
                    e,
                )

                raise HTTPException(
                    status_code=500,
                    detail="Failed to unban renewal user",
                )

        # =====================================================
        # 15. ACTIVATE SUBSCRIPTION
        # =====================================================

        # IMPORTANT:
        #
        # If status is already Activated or InviteCreated,
        # DO NOT activate again.
        #
        # This prevents Razorpay webhook retries from adding
        # another subscription period.

        if status not in [
            "activated",
            "invitecreated",
        ]:

            try:

                result = activate_subscription(
                    tg_id=tg_id,
                    plan_days=plan_days,
                    payment_date=payment_date,
                    name=name,
                    username=username,
                )

                print(
                    "✅ Subscription activated:",
                    result,
                )

                update_payment(
                    payment_link_id=payment_link_id,
                    status="Activated",
                )

                status = "activated"

            except Exception as e:

                print(
                    "❌ Subscription activation failed:",
                    e,
                )

                raise HTTPException(
                    status_code=500,
                    detail="Subscription activation failed",
                )

        else:

            print(
                "ℹ️ Subscription already activated. "
                "Skipping activation."
            )

            result = {
                "end_date": "Already activated"
            }

        # =====================================================
        # 16. CREATE INVITE ONLY IF NECESSARY
        # =====================================================

        if not invite_link:

            try:

                invite_link = (
                    await create_premium_invite()
                )

                print(
                    "✅ Premium invite created."
                )

                update_payment(
                    payment_link_id=payment_link_id,
                    status="InviteCreated",
                    invite_link=invite_link,
                )

                status = "invitecreated"

            except Exception as e:

                print(
                    "❌ Failed to create invite:",
                    e,
                )

                # Payment remains Activated.
                #
                # On Razorpay retry:
                # subscription activation will be skipped
                # and invite creation will be attempted again.

                raise HTTPException(
                    status_code=500,
                    detail="Failed to create premium invite",
                )

        else:

            print(
                "ℹ️ Invite already exists. "
                "Skipping invite creation."
            )

        # =====================================================
        # 17. SEND TELEGRAM MESSAGE
        # =====================================================

        # If previous processing already reached this point,
        # the invite is available and we can safely send it.

        try:

            # Get current member to obtain actual
            # subscription end date.

            from .sheets import find_member

            member = find_member(tg_id)

            if member:

                end_date = str(
                    member.get(
                        "End Date",
                        "",
                    )
                )

            else:

                end_date = "Active"

            await telegram_bot.send_message(
                chat_id=int(tg_id),
                text=(
                    "🎉 *Payment Successful!*\n\n"
                    f"💎 Plan: {plan_name}\n"
                    f"📅 Valid until: {end_date}\n\n"
                    "🔐 *Bongo Verse Premium "
                    "Access Link:*\n"
                    f"{invite_link}\n\n"
                    "⚠️ This link can be used "
                    "only once."
                ),
                parse_mode="Markdown",
            )

            print(
                "✅ Premium invite sent "
                "to user."
            )

        except Exception as e:

            print(
                "❌ Failed to send Telegram "
                f"message: {e}"
            )

            # Invite is already stored.
            #
            # A retry will NOT create another
            # subscription or another invite.

            raise HTTPException(
                status_code=500,
                detail="Failed to send Telegram message",
            )

        # =====================================================
        # 18. MARK PAYMENT AS FULLY PAID
        # =====================================================

        final_update = update_payment(
            payment_link_id=payment_link_id,
            payment_id=payment_id,
            status="Paid",
            invite_link=invite_link,
        )

        if not final_update:

            print(
                "⚠️ Subscription and invite completed, "
                "but payment status could not be "
                "updated to Paid."
            )

            raise HTTPException(
                status_code=500,
                detail="Failed to finalize payment record",
            )

        print(
            "✅ Payment marked as Paid."
        )

        # =====================================================
        # 19. COMPLETE
        # =====================================================

        print(
            "🎉 Payment processing completed "
            "successfully."
        )

        return {
            "status": "success"
        }
