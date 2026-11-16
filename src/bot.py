import time
import logging
from datetime import datetime
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from .config import (
    BOT_TOKEN,
    ADMIN_ID,
    PREMIUM_CHANNEL_ID,
    PLANS,
    get_plan_by_id,
)
from .sheets import (
    get_all_members,
    add_payment,
    add_expired_user,
    update_expired_user,
    delete_member,
)
from .payments import create_payment_link

logger = logging.getLogger(__name__)


# ============================================================
# /START COMMAND
# ============================================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command. Welcomes the user and offers plan view."""
    user = update.effective_user
    user_name = user.first_name if user and user.first_name else "Friend"

    text = (
        f"Hello {user_name}! 👋\n\n"
        "Welcome to *Bongo Verse Premium*.\n\n"
        "Get instant access to live TV streams, movies, and premium content.\n\n"
        "Click the button below to view our subscription plans."
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "💎 View Plans",
                callback_data="plans"
            )
        ]
    ]

    if update.message:
        await update.message.reply_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown",
        )


# ============================================================
# /HELP COMMAND
# ============================================================

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command. Displays user help and admin commands if authorized."""
    user_id = update.effective_user.id if update.effective_user else 0

    text = (
        "📚 *Bongo Verse Premium Help*\n\n"
        "• /start — Start the bot & welcome menu\n"
        "• /buy — Browse premium subscription plans\n"
        "• /help — View this help guide\n"
    )

    if user_id == ADMIN_ID:
        text += (
            "\n👑 *Admin Commands:*\n"
            "• /cleanup — Check and remove expired subscribers\n"
        )

    if update.message:
        await update.message.reply_text(text, parse_mode="Markdown")


# ============================================================
# /BUY COMMAND & SHOW PLANS
# ============================================================

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /buy command. Displays subscription plans."""
    await show_plans(update)


async def show_plans(update: Update):
    """Render the list of available subscription plans with pricing."""
    text = (
        "💎 *Bongo Verse Premium Plans*\n\n"
        "Select a subscription plan to get instant access:\n\n"
        "🟢 *1 Month* — ₹59\n"
        "🟢 *3 Months* — ₹159\n"
        "🟢 *6 Months* — ₹309\n"
        "🟢 *1 Year* — ₹599\n"
        "🟢 *2 Years* — ₹999\n\n"
        "Select your preferred plan below:"
    )

    keyboard = [
        [
            InlineKeyboardButton(
                f"{p['name']} • ₹{p['amount']}",
                callback_data=f"plan_{p['id']}"
            )
        ]
        for p in PLANS.values()
    ]

    markup = InlineKeyboardMarkup(keyboard)

    if update.callback_query:
        await update.callback_query.edit_message_text(
            text,
            reply_markup=markup,
            parse_mode="Markdown",
        )
    elif update.message:
        await update.message.reply_text(
            text,
            reply_markup=markup,
            parse_mode="Markdown",
        )


# ============================================================
# PLAN SELECTION CALLBACK
# ============================================================

async def plan_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle selection of a specific plan."""
    query = update.callback_query
    if not query:
        return

    await query.answer()

    plan_id = query.data.replace("plan_", "") if query.data else ""
    plan = get_plan_by_id(plan_id)

    if not plan:
        await query.edit_message_text("❌ Selected plan is no longer available.")
        return

    text = (
        f"💎 *{plan['name']} Premium*\n\n"
        f"💰 *Price:* ₹{plan['amount']}\n"
        f"⏳ *Duration:* {plan['days']} days\n\n"
        "Click the button below to generate your secure Razorpay payment link."
    )

    keyboard = [
        [
            InlineKeyboardButton(
                f"💳 Pay ₹{plan['amount']}",
                callback_data=f"pay_{plan_id}"
            )
        ],
        [
            InlineKeyboardButton(
                "⬅️ Back to Plans",
                callback_data="plans"
            )
        ]
    ]

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown",
    )


# ============================================================
# CREATE PAYMENT LINK CALLBACK
# ============================================================

async def pay_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Generate Razorpay Payment Link, persist payment record, and present URL."""
    query = update.callback_query
    if not query or not update.effective_user:
        return

    await query.answer()

    plan_id = query.data.replace("pay_", "") if query.data else ""
    plan = get_plan_by_id(plan_id)

    if not plan:
        await query.edit_message_text("❌ Invalid plan selected.")
        return

    user = update.effective_user
    tg_id = user.id
    timestamp = int(time.time())
    reference_id = f"tg_{tg_id}_{plan_id}_{timestamp}"
    description = plan["description"]

    try:
        payment_link = create_payment_link(
            amount=plan["amount"],
            description=description,
            reference_id=reference_id,
        )
    except Exception as e:
        logger.error(f"Error creating Razorpay payment link for {tg_id}: {e}")
        await query.edit_message_text(
            "❌ Unable to generate payment link at this moment.\n\n"
            "Please try again in a few moments."
        )
        return

    payment_link_id = payment_link.get("id")
    short_url = payment_link.get("short_url")

    if not payment_link_id or not short_url:
        await query.edit_message_text("❌ Payment link generation failed. Please try again.")
        return

    # Record creation in Payments sheet
    payment_date = datetime.now().strftime("%m/%d/%Y")
    try:
        add_payment(
            tg_id=tg_id,
            payment_link_id=payment_link_id,
            plan=plan["name"],
            amount=plan["amount"],
            payment_date=payment_date,
            status="Created",
        )
    except Exception as e:
        logger.error(f"Failed to record payment in Google Sheets: {e}")

    text = (
        f"💳 *{plan['name']} Premium Subscription*\n\n"
        f"💵 *Amount:* ₹{plan['amount']}\n"
        f"📅 *Duration:* {plan['days']} days\n\n"
        "Click *Pay Now* below to complete payment via UPI, Card, or NetBanking.\n\n"
        "✅ Your access link will be delivered here automatically as soon as payment is confirmed."
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "💳 Pay Now",
                url=short_url
            )
        ],
        [
            InlineKeyboardButton(
                "⬅️ Back to Plans",
                callback_data="plans"
            )
        ]
    ]

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown",
    )


# ============================================================
# BACK TO PLANS CALLBACK
# ============================================================

async def back_to_plans(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Return to plan listing."""
    if update.callback_query:
        await update.callback_query.answer()
    await show_plans(update)


# ============================================================
# /CLEANUP ADMIN COMMAND
# ============================================================

async def cleanup(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Administrative maintenance: Scan Sheet1 for expired subscribers,
    check channel status, remove them from channel, log in Expired sheet,
    and remove from Sheet1.
    """
    user_id = update.effective_user.id if update.effective_user else 0

    if user_id != ADMIN_ID:
        if update.message:
            await update.message.reply_text("❌ You are not authorized to use this command.")
        return

    if not update.message:
        return

    await update.message.reply_text("🔍 Checking for expired subscriptions...")

    try:
        members = get_all_members()
    except Exception as e:
        logger.error(f"Failed to load members for cleanup: {e}")
        await update.message.reply_text("❌ Failed to read members from Google Sheets.")
        return

    today = datetime.now().strftime("%m/%d/%Y")

    expired_count = 0
    removed_count = 0
    already_absent_count = 0
    failed_count = 0
    removed_users = []

    for member in members:
        raw_id = member.get("ID")
        if not raw_id:
            continue

        try:
            tg_id = int(str(raw_id).strip())
        except (ValueError, TypeError):
            continue

        days_left_raw = str(member.get("Days Left", "")).strip()

        # Preserve lifetime subscribers
        if days_left_raw in ("∞", "inf", "Infinity") or str(member.get("End Date", "")).strip() == "Lifetime":
            continue

        try:
            days_left = float(days_left_raw)
        except (ValueError, TypeError):
            continue

        if days_left > 0:
            continue

        expired_count += 1
        name = str(member.get("Name", "User")).strip()
        username = str(member.get("Username", "N/A")).strip()
        expired_date = str(member.get("End Date", "")).strip()

        # Record in Expired sheet
        try:
            add_expired_user(
                tg_id=tg_id,
                name=name,
                username=username,
                expired_date=expired_date,
            )
        except Exception as e:
            logger.error(f"Error adding expired record for {tg_id}: {e}")

        # Check Telegram channel membership status
        try:
            chat_member = await context.bot.get_chat_member(
                chat_id=int(PREMIUM_CHANNEL_ID),
                user_id=tg_id,
            )
            channel_status = chat_member.status
        except Exception as e:
            logger.warning(f"Could not verify channel membership for {tg_id}: {e}")
            channel_status = "unknown"

        if channel_status in ("member", "administrator", "creator"):
            try:
                await context.bot.ban_chat_member(
                    chat_id=int(PREMIUM_CHANNEL_ID),
                    user_id=tg_id,
                )
                update_expired_user(
                    tg_id=tg_id,
                    removed_date=today,
                    status="Removed",
                )
                delete_member(tg_id)
                removed_count += 1
                removed_users.append({
                    "id": tg_id,
                    "name": name,
                    "username": username,
                    "expired_date": expired_date,
                    "status": "Banned & Removed",
                })
            except Exception as e:
                logger.error(f"Failed to remove subscriber {tg_id}: {e}")
                failed_count += 1
        else:
            try:
                update_expired_user(
                    tg_id=tg_id,
                    removed_date=today,
                    status="Already Absent",
                )
                delete_member(tg_id)
                already_absent_count += 1
                removed_users.append({
                    "id": tg_id,
                    "name": name,
                    "username": username,
                    "expired_date": expired_date,
                    "status": "Already Absent",
                })
            except Exception as e:
                logger.error(f"Failed to process absent subscriber {tg_id}: {e}")
                failed_count += 1

    report = (
        "🧹 *Cleanup Completed*\n\n"
        f"• Expired Found: {expired_count}\n"
        f"• Banned & Removed: {removed_count}\n"
        f"• Already Absent: {already_absent_count}\n"
        f"• Failed: {failed_count}\n"
    )

    if removed_users:
        report += "\n━━━━━━━━━━━━━━━━━━\n*Processed Subscribers*\n━━━━━━━━━━━━━━━━━━\n\n"
        for u in removed_users[:20]:  # Cap output to avoid Telegram character limit
            report += f"• `{u['id']}` | {u['name']} ({u['username']}) | Exp: {u['expired_date']} | {u['status']}\n"
        if len(removed_users) > 20:
            report += f"\n_... and {len(removed_users) - 20} more._"

    await update.message.reply_text(report, parse_mode="Markdown")


# ============================================================
# APPLICATION BUILDER
# ============================================================

def build_application() -> Application:
    """Build and configure the Telegram Application instance."""
    application = (
        Application.builder()
        .token(BOT_TOKEN)
        .build()
    )

    # Command Handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("buy", buy))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("cleanup", cleanup))

    # Callback Query Handlers
    application.add_handler(CallbackQueryHandler(plan_selected, pattern=r"^plan_"))
    application.add_handler(CallbackQueryHandler(pay_now, pattern=r"^pay_"))
    application.add_handler(CallbackQueryHandler(back_to_plans, pattern=r"^plans$"))

    return application


# ============================================================
# LOCAL DEVELOPMENT ENTRY POINT (POLLING)
# ============================================================

def main():
    """Start the bot in standalone polling mode for local debugging."""
    logging.basicConfig(level=logging.INFO)
    logger.info("Starting Bongo Verse Premium Bot in local polling mode...")
    app = build_application()
    app.run_polling()


if __name__ == "__main__":
    main()
