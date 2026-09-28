import time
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
)

from .sheets import (
    find_member,
    add_payment,
    get_all_members,
    add_expired_user,
    update_expired_user,
    delete_member,
)

from .payments import create_payment_link


# ============================================================
# PLANS
# ============================================================

PLANS = {
    "1m": {
        "name": "1 Month",
        "amount": 59,
        "days": 30,
    },
    "3m": {
        "name": "3 Months",
        "amount": 159,
        "days": 90,
    },
    "6m": {
        "name": "6 Months",
        "amount": 309,
        "days": 180,
    },
    "1y": {
        "name": "1 Year",
        "amount": 599,
        "days": 365,
    },
    "2y": {
        "name": "2 Years",
        "amount": 999,
        "days": 730,
    },
}


# ============================================================
# /START
# ============================================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.effective_user

    text = (
        f"Hello {user.first_name}! 👋\n\n"
        "Welcome to Bongo Verse Premium.\n\n"
        "Use the button below to view available subscription plans."
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "💎 View Plans",
                callback_data="plans"
            )
        ]
    ]

    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ============================================================
# /HELP
# ============================================================

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    text = (
        "📚 Bongo Verse Premium Help\n\n"
        "/start - Start the bot\n"
        "/buy - View subscription plans\n"
        "/help - Show this help message\n"
    )

    if update.effective_user.id == ADMIN_ID:
        text += "\nAdmin Commands:\n/cleanup - Remove expired users"

    await update.message.reply_text(text)


# ============================================================
# /BUY
# ============================================================

async def buy(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await show_plans(update)


# ============================================================
# SHOW PLANS
# ============================================================

async def show_plans(update: Update):

    text = (
        "💎 Bongo Verse Premium\n\n"
        "Choose your subscription plan:\n\n"
        "🟢 1 Month — ₹59\n"
        "🟢 3 Months — ₹159\n"
        "🟢 6 Months — ₹309\n"
        "🟢 1 Year — ₹599\n"
        "🟢 2 Years — ₹999"
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "1 Month • ₹59",
                callback_data="plan_1m"
            )
        ],
        [
            InlineKeyboardButton(
                "3 Months • ₹159",
                callback_data="plan_3m"
            )
        ],
        [
            InlineKeyboardButton(
                "6 Months • ₹309",
                callback_data="plan_6m"
            )
        ],
        [
            InlineKeyboardButton(
                "1 Year • ₹599",
                callback_data="plan_1y"
            )
        ],
        [
            InlineKeyboardButton(
                "2 Years • ₹999",
                callback_data="plan_2y"
            )
        ],
    ]

    markup = InlineKeyboardMarkup(keyboard)

    if update.callback_query:

        await update.callback_query.edit_message_text(
            text,
            reply_markup=markup
        )

    else:

        await update.message.reply_text(
            text,
            reply_markup=markup
        )


# ============================================================
# PLAN SELECTED
# ============================================================

async def plan_selected(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    await query.answer()

    plan_id = query.data.replace("plan_", "")

    if plan_id not in PLANS:
        await query.edit_message_text(
            "❌ Invalid plan."
        )
        return

    plan = PLANS[plan_id]

    text = (
        f"💎 {plan['name']} Premium\n\n"
        f"Price: ₹{plan['amount']}\n"
        f"Duration: {plan['days']} days\n\n"
        "Click below to continue with payment."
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
                "⬅️ Back",
                callback_data="plans"
            )
        ]
    ]

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ============================================================
# CREATE PAYMENT LINK
# ============================================================

async def pay_now(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    await query.answer()

    plan_id = query.data.replace("pay_", "")

    if plan_id not in PLANS:

        await query.edit_message_text(
            "❌ Invalid plan."
        )

        return

    plan = PLANS[plan_id]

    user = update.effective_user

    tg_id = user.id

    timestamp = int(time.time())

    reference_id = f"tg_{tg_id}_{plan_id}_{timestamp}"

    description = (
        f"Bongo Verse Premium - "
        f"{plan['name']}"
    )

    try:

        payment_link = create_payment_link(
            amount=plan["amount"],
            description=description,
            reference_id=reference_id,
        )

    except Exception as e:

        print("Payment link creation error:", e)

        await query.edit_message_text(
            "❌ Unable to create payment link right now.\n\n"
            "Please try again later."
        )

        return

    payment_link_id = payment_link.get("id")

    short_url = payment_link.get("short_url")

    if not payment_link_id or not short_url:

        await query.edit_message_text(
            "❌ Payment link creation failed."
        )

        return

    # --------------------------------------------------------
    # SAVE PAYMENT RECORD
    # --------------------------------------------------------
    payment_date = datetime.now().strftime("%m/%d/%Y")
    try:

        add_payment(
            tg_id=tg_id,
            payment_link_id=payment_link_id,
            plan=plan["name"],
            amount=plan["amount"],
             payment_date=payment_date,
        )

    except Exception as e:

        print("Payment sheet error:", e)

    # --------------------------------------------------------
    # SEND PAYMENT LINK
    # --------------------------------------------------------

    text = (
        f"💳 {plan['name']} Premium\n\n"
        f"Amount: ₹{plan['amount']}\n"
        f"Duration: {plan['days']} days\n\n"
        "Click the button below to complete your payment.\n\n"
        "After successful payment, your premium access "
        "will be activated automatically."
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
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ============================================================
# BACK TO PLANS
# ============================================================

async def back_to_plans(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    await query.answer()

    await show_plans(update)


# ============================================================
# /CLEANUP
# ============================================================

async def cleanup(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    # --------------------------------------------------------
    # ADMIN CHECK
    # --------------------------------------------------------

    if update.effective_user.id != ADMIN_ID:

        await update.message.reply_text(
            "❌ You are not authorized to use this command."
        )

        return

    await update.message.reply_text(
        "🔍 Checking expired subscriptions..."
    )

    try:

        members = get_all_members()

    except Exception as e:

        print("Error loading members:", e)

        await update.message.reply_text(
            "❌ Failed to read members from Google Sheets."
        )

        return

    today = datetime.now().strftime("%m/%d/%Y")

    expired_count = 0
    removed_count = 0
    already_absent_count = 0
    failed_count = 0

    removed_users = []

    # ========================================================
    # CHECK MEMBERS
    # ========================================================

    for member in members:

        tg_id_raw = member.get("ID")

        if not tg_id_raw:
            continue

        try:

            tg_id = int(str(tg_id_raw).strip())

        except (ValueError, TypeError):

            continue

        days_left_raw = member.get("Days Left")

        # ----------------------------------------------------
        # LIFETIME MEMBERS
        # ----------------------------------------------------

        if str(days_left_raw).strip() in ("∞", "inf", "Infinity"):

            continue

        # ----------------------------------------------------
        # PARSE DAYS LEFT
        # ----------------------------------------------------

        try:

            days_left = float(days_left_raw)

        except (ValueError, TypeError):

            continue

        # ----------------------------------------------------
        # NOT EXPIRED
        # ----------------------------------------------------

        if days_left > 0:
            continue

        expired_count += 1

        name = str(member.get("Name", "")).strip()
        username = str(member.get("Username", "")).strip()
        expired_date = str(member.get("End Date", "")).strip()

        # ====================================================
        # ADD TO EXPIRED SHEET
        # ====================================================

        try:

            add_expired_user(
                tg_id=tg_id,
                name=name,
                username=username,
                expired_date=expired_date,
            )

        except Exception as e:

            print(
                f"Expired sheet error for {tg_id}:",
                e
            )

        # ====================================================
        # CHECK CHANNEL MEMBERSHIP
        # ====================================================

        try:

            chat_member = await context.bot.get_chat_member(
                chat_id=PREMIUM_CHANNEL_ID,
                user_id=tg_id
            )

            status = chat_member.status

            print(
                f"User {tg_id} channel status: {status}"
            )

        except Exception as e:

            print(
                f"Could not check channel membership "
                f"for {tg_id}: {e}"
            )

            failed_count += 1

            continue

        # ====================================================
        # USER IS CURRENTLY IN CHANNEL
        # ====================================================

        if status in (
            "member",
            "administrator",
            "creator",
        ):

            try:

                # ------------------------------------------------
                # BAN USER
                # ------------------------------------------------

                await context.bot.ban_chat_member(
                    chat_id=PREMIUM_CHANNEL_ID,
                    user_id=tg_id
                )

                print(
                    f"Successfully banned {tg_id}"
                )

                # ------------------------------------------------
                # UPDATE EXPIRED SHEET
                # ------------------------------------------------

                update_expired_user(
                    tg_id=tg_id,
                    removed_date=today,
                    status="Removed",
                )

                # ------------------------------------------------
                # DELETE FROM MAIN SHEET
                # ------------------------------------------------

                delete_member(tg_id)

                removed_count += 1

                removed_users.append({
                    "id": tg_id,
                    "name": name,
                    "username": username,
                    "expired_date": expired_date,
                    "status": "Banned + Removed",
                })

            except Exception as e:

                print(
                    f"Failed to remove {tg_id}:",
                    e
                )

                failed_count += 1

        # ====================================================
        # USER ALREADY LEFT / NOT PRESENT
        # ====================================================

        else:

            try:

                update_expired_user(
                    tg_id=tg_id,
                    removed_date=today,
                    status="Already Absent",
                )

                # ------------------------------------------------
                # STILL DELETE FROM MAIN SHEET
                # ------------------------------------------------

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

                print(
                    f"Failed to process absent user {tg_id}:",
                    e
                )

                failed_count += 1

    # ========================================================
    # ADMIN REPORT
    # ========================================================

    report = (
        "🧹 Cleanup Completed\n\n"
        f"Expired Found: {expired_count}\n"
        f"Banned & Removed: {removed_count}\n"
        f"Already Absent: {already_absent_count}\n"
        f"Failed: {failed_count}\n"
    )

    # --------------------------------------------------------
    # REMOVED USER DETAILS
    # --------------------------------------------------------

    if removed_users:

        report += "\n━━━━━━━━━━━━━━━━━━\n"
        report += "Removed Users\n"
        report += "━━━━━━━━━━━━━━━━━━\n\n"

        for user in removed_users:

            username = user["username"]

            if username:
                username_text = f"@{username.lstrip('@')}"
            else:
                username_text = "No username"

            report += (
                f"ID: {user['id']}\n"
                f"Name: {user['name']}\n"
                f"Username: {username_text}\n"
                f"Expired: {user['expired_date']}\n"
                f"Status: {user['status']}\n\n"
            )

    else:

        report += "\nNo users were removed."

    # ========================================================
    # SEND REPORT
    # ========================================================

    try:

        await update.message.reply_text(
            report
        )

    except Exception as e:

        print(
            "Could not send cleanup report:",
            e
        )


# ============================================================
# APPLICATION BUILDER
# ============================================================

def build_application():

    application = (
        Application.builder()
        .token(BOT_TOKEN)
        .build()
    )

    # --------------------------------------------------------
    # COMMANDS
    # --------------------------------------------------------

    application.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    application.add_handler(
        CommandHandler(
            "buy",
            buy
        )
    )

    application.add_handler(
        CommandHandler(
            "help",
            help_command
        )
    )

    application.add_handler(
        CommandHandler(
            "cleanup",
            cleanup
        )
    )

    # --------------------------------------------------------
    # CALLBACKS
    # --------------------------------------------------------

    application.add_handler(
        CallbackQueryHandler(
            plan_selected,
            pattern=r"^plan_"
        )
    )

    application.add_handler(
        CallbackQueryHandler(
            pay_now,
            pattern=r"^pay_"
        )
    )

    application.add_handler(
        CallbackQueryHandler(
            back_to_plans,
            pattern=r"^plans$"
        )
    )

    return application


# ============================================================
# MAIN - LOCAL POLLING MODE
# ============================================================

def main():

    application = build_application()

    print("Bongo Verse Premium Bot started in polling mode...")

    application.run_polling()


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
