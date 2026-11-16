import asyncio
import logging
from datetime import datetime, timezone, timedelta
from typing import Dict, Any, Optional
from telegram import Bot

from ..config import (
    PREMIUM_CHANNEL_ID,
    get_plan_by_id,
    get_plan_by_name_or_desc,
)
from ..sheets import (
    get_payment,
    update_payment,
    activate_subscription,
    find_expired_user,
    update_expired_user,
    find_member,
)

logger = logging.getLogger(__name__)

# Per-payment-link lock registry to synchronize concurrent duplicate requests for the same payment
_payment_locks: Dict[str, asyncio.Lock] = {}
_locks_meta_lock = asyncio.Lock()


async def get_payment_lock(payment_link_id: str) -> asyncio.Lock:
    """Retrieve or create an asyncio.Lock specific to a payment_link_id."""
    async with _locks_meta_lock:
        if payment_link_id not in _payment_locks:
            _payment_locks[payment_link_id] = asyncio.Lock()
        return _payment_locks[payment_link_id]


async def clean_payment_lock(payment_link_id: str):
    """Clean up memory lock once processing completes."""
    async with _locks_meta_lock:
        _payment_locks.pop(payment_link_id, None)


async def process_payment_link_paid(
    payment_link_entity: Dict[str, Any],
    payment_entity: Dict[str, Any],
    bot: Bot,
) -> Dict[str, Any]:
    """
    Idempotent payment processing pipeline:
    1. Synchronize by payment_link_id (per-payment lock).
    2. Check persistent state in Google Sheets.
    3. Unban user if previously in Expired list.
    4. Activate subscription in Sheet1 (skips if already activated).
    5. Generate or reuse member_limit=1 single-use invite link.
    6. Deliver invite link to Telegram user.
    7. Finalize status to 'Paid'.
    """
    payment_link_id = str(payment_link_entity.get("id", "")).strip()
    payment_id = str(payment_entity.get("id", "")).strip()

    if not payment_link_id:
        raise ValueError("Missing payment_link id in webhook payload")

    lock = await get_payment_lock(payment_link_id)

    async with lock:
        try:
            # ---------------------------------------------------------
            # 1. CHECK EXISTING RECORD IN GOOGLE SHEETS
            # ---------------------------------------------------------
            payment_record = get_payment(payment_link_id)

            if not payment_record:
                logger.warning(f"Payment Link ID {payment_link_id} not found in Payments sheet.")
                return {"status": "payment_record_not_found"}

            current_status = str(payment_record.get("Status", "")).strip().lower()
            existing_invite = str(payment_record.get("Invite Link", "")).strip()

            logger.info(f"Processing payment {payment_link_id} | Status: {current_status}")

            # Idempotency: If already finalized, do nothing
            if current_status == "paid":
                logger.info(f"Payment {payment_link_id} is already marked Paid. Returning early.")
                return {"status": "already_processed"}

            # Mark as Processing if starting from Created
            if current_status == "created":
                update_payment(
                    payment_link_id=payment_link_id,
                    payment_id=payment_id,
                    status="Processing",
                )
                current_status = "processing"

            # ---------------------------------------------------------
            # 2. RESOLVE PLAN & TELEGRAM USER ID
            # ---------------------------------------------------------
            reference_id = payment_link_entity.get("reference_id", "")
            description = payment_link_entity.get("description", "")

            # Reference ID format: tg_{tg_id}_{plan_id}_{timestamp}
            parts = reference_id.split("_")
            tg_id: Optional[int] = None
            plan = None

            if len(parts) >= 3 and parts[0] == "tg":
                try:
                    tg_id = int(parts[1])
                except ValueError:
                    tg_id = None
                plan = get_plan_by_id(parts[2])

            if not plan:
                plan = get_plan_by_name_or_desc(description)

            if not plan:
                raise ValueError(f"Unable to resolve plan from description: {description} or reference: {reference_id}")

            if tg_id is None:
                # Fallback to sheet record TG ID
                raw_tg_id = payment_record.get("TG ID")
                if raw_tg_id:
                    tg_id = int(str(raw_tg_id).strip())

            if not tg_id:
                raise ValueError(f"Unable to resolve Telegram user ID for payment {payment_link_id}")

            # ---------------------------------------------------------
            # 3. FETCH TELEGRAM PROFILE
            # ---------------------------------------------------------
            try:
                chat = await bot.get_chat(chat_id=tg_id)
                first_name = chat.first_name or ""
                last_name = chat.last_name or ""
                full_name = f"{first_name} {last_name}".strip() or "User"
                username = f"@{chat.username}" if chat.username else "N/A"
            except Exception as e:
                logger.error(f"Failed to fetch Telegram chat for {tg_id}: {e}")
                # Fallback to defaults to prevent complete block
                full_name = "User"
                username = "N/A"

            # ---------------------------------------------------------
            # 4. RESOLVE PAYMENT DATE (IST)
            # ---------------------------------------------------------
            created_at = payment_entity.get("created_at")
            ist = timezone(timedelta(hours=5, minutes=30))
            if created_at:
                payment_dt = datetime.fromtimestamp(created_at, tz=ist)
            else:
                payment_dt = datetime.now(tz=ist)

            payment_date_str = payment_dt.strftime("%m/%d/%Y")

            # ---------------------------------------------------------
            # 5. HANDLE EXPIRED SUBSCRIBER UNBAN & RENEWAL
            # ---------------------------------------------------------
            expired_user = find_expired_user(tg_id)
            if expired_user:
                try:
                    await bot.unban_chat_member(
                        chat_id=int(PREMIUM_CHANNEL_ID),
                        user_id=tg_id,
                        only_if_banned=True,
                    )
                    logger.info(f"Unbanned expired subscriber {tg_id} from channel.")
                    update_expired_user(tg_id=tg_id, status="Renewed")
                except Exception as e:
                    logger.warning(f"Could not unban user {tg_id} (may not be banned): {e}")

            # ---------------------------------------------------------
            # 6. ACTIVATE / EXTEND SUBSCRIPTION IN SHEET1
            # ---------------------------------------------------------
            if current_status not in ("activated", "invitecreated"):
                activation_result = activate_subscription(
                    tg_id=tg_id,
                    plan_days=plan["days"],
                    payment_date=payment_date_str,
                    name=full_name,
                    username=username,
                )
                logger.info(f"Subscription activated for {tg_id}: {activation_result}")

                update_payment(
                    payment_link_id=payment_link_id,
                    payment_id=payment_id,
                    status="Activated",
                )
                current_status = "activated"
            else:
                logger.info(f"Payment {payment_link_id} already reached status '{current_status}'. Skipping activation.")

            # ---------------------------------------------------------
            # 7. GENERATE OR REUSE SINGLE-USE INVITE LINK
            # ---------------------------------------------------------
            invite_link = existing_invite

            if not invite_link:
                try:
                    invite = await bot.create_chat_invite_link(
                        chat_id=int(PREMIUM_CHANNEL_ID),
                        member_limit=1,
                        name=f"BV Premium - {tg_id}",
                    )
                    invite_link = invite.invite_link
                    logger.info(f"Created single-use invite link for {tg_id}")

                    # Persist invite link immediately before attempting message delivery
                    update_payment(
                        payment_link_id=payment_link_id,
                        status="InviteCreated",
                        invite_link=invite_link,
                    )
                    current_status = "invitecreated"
                except Exception as e:
                    logger.error(f"Failed to create Telegram invite link: {e}")
                    raise RuntimeError(f"Invite link generation failed: {e}")
            else:
                logger.info(f"Reusing existing saved invite link for {payment_link_id}")

            # ---------------------------------------------------------
            # 8. DELIVER CONFIRMATION MESSAGE TO USER
            # ---------------------------------------------------------
            member_record = find_member(tg_id)
            end_date_display = member_record.get("End Date", "Active") if member_record else "Active"

            message_text = (
                "🎉 *Payment Successful!*\n\n"
                f"💎 *Plan:* {plan['name']}\n"
                f"📅 *Valid until:* {end_date_display}\n\n"
                "🔐 *Bongo Verse Premium Access Link:*\n"
                f"{invite_link}\n\n"
                "⚠️ _This link can only be used once by your account._"
            )

            try:
                await bot.send_message(
                    chat_id=tg_id,
                    text=message_text,
                    parse_mode="Markdown",
                )
                logger.info(f"Sent confirmation and invite link to user {tg_id}")
            except Exception as e:
                logger.error(f"Failed to send confirmation message to user {tg_id}: {e}")
                # The invite link is already saved in Sheets, so a webhook retry will not duplicate it
                raise RuntimeError(f"Message delivery failed: {e}")

            # ---------------------------------------------------------
            # 9. FINALIZE STATUS TO 'Paid'
            # ---------------------------------------------------------
            update_payment(
                payment_link_id=payment_link_id,
                payment_id=payment_id,
                status="Paid",
                invite_link=invite_link,
            )

            logger.info(f"Payment {payment_link_id} finalized as Paid.")
            return {
                "status": "success",
                "payment_link_id": payment_link_id,
                "tg_id": tg_id,
            }

        finally:
            await clean_payment_lock(payment_link_id)
