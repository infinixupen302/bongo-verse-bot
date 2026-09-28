import asyncio

from telegram import Bot
from telegram.request import HTTPXRequest

from src.config import (
    BOT_TOKEN,
    PREMIUM_CHANNEL_ID,
)


TEST_USER_ID = 1651633725


async def main():

    request = HTTPXRequest(
        connect_timeout=30,
        read_timeout=30,
        write_timeout=30,
        pool_timeout=30,
    )

    bot = Bot(
        token=BOT_TOKEN,
        request=request,
    )

    try:

        # =================================================
        # TEST 1: BOT API
        # =================================================

        me = await bot.get_me()

        print(
            f"✅ Bot API: @{me.username}"
        )


        # =================================================
        # TEST 2: USER LOOKUP
        # =================================================

        chat = await bot.get_chat(
            TEST_USER_ID
        )

        full_name = (
            f"{chat.first_name or ''} "
            f"{chat.last_name or ''}"
        ).strip()

        print(
            f"✅ User lookup: {full_name}"
        )


        # =================================================
        # TEST 3: CREATE PREMIUM INVITE
        # =================================================

        invite = await bot.create_chat_invite_link(
            chat_id=int(PREMIUM_CHANNEL_ID),
            member_limit=1,
            name="Bongo Verse Timeout Test",
        )

        print(
            "✅ Invite creation successful"
        )

        print(
            "Invite:",
            invite.invite_link
        )


        # =================================================
        # TEST 4: SEND MESSAGE
        # =================================================

        await bot.send_message(
            chat_id=TEST_USER_ID,
            text=(
                "✅ Bongo Verse Telegram API "
                "timeout test successful."
            ),
        )

        print(
            "✅ Message sending successful"
        )


    except Exception as e:

        print(
            "❌ Telegram test failed"
        )

        print(
            type(e).__name__,
            e
        )


    finally:

        await bot.shutdown()


if __name__ == "__main__":
    asyncio.run(main())