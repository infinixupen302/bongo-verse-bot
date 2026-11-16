import unittest
from unittest.mock import AsyncMock, MagicMock
from telegram import Update, User, Message, CallbackQuery

from src.bot import start, help_command, buy, plan_selected, cleanup
from src.config import ADMIN_ID, PLANS


class TestBotHandlers(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.context = MagicMock()
        self.context.bot = AsyncMock()

    def _create_mock_update(self, user_id=12345, is_admin=False, message_text="/start"):
        user = MagicMock(spec=User)
        user.id = ADMIN_ID if is_admin else user_id
        user.first_name = "TestUser"
        user.username = "tester"

        message = MagicMock(spec=Message)
        message.message_id = 1
        message.from_user = user
        message.text = message_text
        message.reply_text = AsyncMock()

        update = MagicMock(spec=Update)
        update.effective_user = user
        update.message = message
        update.callback_query = None
        return update

    async def test_start_command(self):
        update = self._create_mock_update()
        await start(update, self.context)

        update.message.reply_text.assert_called_once()
        args, kwargs = update.message.reply_text.call_args
        self.assertIn("Welcome to *Bongo Verse Premium*", args[0])
        self.assertIn("reply_markup", kwargs)

    async def test_help_command_user(self):
        update = self._create_mock_update(is_admin=False)
        await help_command(update, self.context)

        update.message.reply_text.assert_called_once()
        text = update.message.reply_text.call_args[0][0]
        self.assertIn("/start", text)
        self.assertIn("/buy", text)
        self.assertNotIn("/cleanup", text)

    async def test_help_command_admin(self):
        update = self._create_mock_update(is_admin=True)
        await help_command(update, self.context)

        update.message.reply_text.assert_called_once()
        text = update.message.reply_text.call_args[0][0]
        self.assertIn("/cleanup", text)

    async def test_buy_command(self):
        update = self._create_mock_update(message_text="/buy")
        await buy(update, self.context)

        update.message.reply_text.assert_called_once()
        text = update.message.reply_text.call_args[0][0]
        self.assertIn("Bongo Verse Premium Plans", text)
        for plan in PLANS.values():
            self.assertIn(str(plan["amount"]), text)

    async def test_cleanup_authorization_rejected_for_non_admin(self):
        """Verify non-admin users cannot execute /cleanup."""
        update = self._create_mock_update(user_id=987654321, is_admin=False, message_text="/cleanup")
        await cleanup(update, self.context)

        update.message.reply_text.assert_called_once_with("❌ You are not authorized to use this command.")

    async def test_plan_selected_callback(self):
        user = MagicMock(spec=User)
        user.id = 12345
        user.first_name = "Test"

        query = MagicMock(spec=CallbackQuery)
        query.data = "plan_1m"
        query.from_user = user
        query.answer = AsyncMock()
        query.edit_message_text = AsyncMock()

        update = MagicMock(spec=Update)
        update.callback_query = query
        update.effective_user = user
        update.message = None

        await plan_selected(update, self.context)

        query.answer.assert_called_once()
        query.edit_message_text.assert_called_once()
        text = query.edit_message_text.call_args[0][0]
        self.assertIn("1 Month", text)
        self.assertIn("₹59", text)


if __name__ == "__main__":
    unittest.main()
