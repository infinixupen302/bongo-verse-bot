import asyncio
import unittest
from unittest.mock import AsyncMock, patch, MagicMock

from src.services.subscription import process_payment_link_paid


class TestSubscriptionService(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.bot = AsyncMock()
        self.bot.create_chat_invite_link = AsyncMock(
            return_value=MagicMock(invite_link="https://t.me/+TESTINVITE123")
        )
        self.bot.send_message = AsyncMock()
        self.bot.unban_chat_member = AsyncMock()
        self.bot.get_chat = AsyncMock(
            return_value=MagicMock(first_name="John", last_name="Doe", username="johndoe")
        )

        self.payment_link_entity = {
            "id": "plink_test_12345",
            "reference_id": "tg_999001_1m_1700000000",
            "description": "Bongo Verse Premium - 1 Month",
        }
        self.payment_entity = {
            "id": "pay_test_999",
            "created_at": 1700000000,
        }

    @patch("src.services.subscription.get_payment")
    @patch("src.services.subscription.update_payment")
    @patch("src.services.subscription.activate_subscription")
    @patch("src.services.subscription.find_expired_user")
    @patch("src.services.subscription.find_member")
    async def test_new_subscriber_activation(
        self, mock_find_member, mock_find_expired, mock_activate, mock_update_payment, mock_get_payment
    ):
        """Test full new subscriber pipeline."""
        mock_get_payment.return_value = {
            "Payment Link ID": "plink_test_12345",
            "TG ID": "999001",
            "Status": "Created",
            "Invite Link": "",
        }
        mock_find_expired.return_value = None
        mock_activate.return_value = {"action": "created", "end_date": "12/16/2026"}
        mock_find_member.return_value = {"End Date": "12/16/2026"}

        res = await process_payment_link_paid(
            self.payment_link_entity, self.payment_entity, self.bot
        )

        self.assertEqual(res["status"], "success")
        mock_activate.assert_called_once()
        self.bot.create_chat_invite_link.assert_called_once()
        self.bot.send_message.assert_called_once()
        # Verify status transitions: Processing -> Activated -> InviteCreated -> Paid
        statuses = [call.kwargs.get("status") for call in mock_update_payment.call_args_list]
        self.assertIn("Processing", statuses)
        self.assertIn("Activated", statuses)
        self.assertIn("InviteCreated", statuses)
        self.assertIn("Paid", statuses)

    @patch("src.services.subscription.get_payment")
    async def test_already_paid_idempotency(self, mock_get_payment):
        """Test duplicate webhook when payment is already Paid."""
        mock_get_payment.return_value = {
            "Payment Link ID": "plink_test_12345",
            "Status": "Paid",
            "Invite Link": "https://t.me/+EXISTING123",
        }

        res = await process_payment_link_paid(
            self.payment_link_entity, self.payment_entity, self.bot
        )

        self.assertEqual(res["status"], "already_processed")
        self.bot.create_chat_invite_link.assert_not_called()
        self.bot.send_message.assert_not_called()

    @patch("src.services.subscription.get_payment")
    @patch("src.services.subscription.update_payment")
    @patch("src.services.subscription.activate_subscription")
    @patch("src.services.subscription.find_expired_user")
    @patch("src.services.subscription.update_expired_user")
    @patch("src.services.subscription.find_member")
    async def test_expired_subscriber_renewal(
        self, mock_find_member, mock_update_expired, mock_find_expired, mock_activate, mock_update_payment, mock_get_payment
    ):
        """Test renewing an expired subscriber unbans them from the channel."""
        mock_get_payment.return_value = {
            "Payment Link ID": "plink_test_12345",
            "TG ID": "999001",
            "Status": "Created",
            "Invite Link": "",
        }
        mock_find_expired.return_value = {"ID": "999001", "Status": "Expired"}
        mock_activate.return_value = {"action": "created", "end_date": "12/16/2026"}
        mock_find_member.return_value = {"End Date": "12/16/2026"}

        res = await process_payment_link_paid(
            self.payment_link_entity, self.payment_entity, self.bot
        )

        self.assertEqual(res["status"], "success")
        self.bot.unban_chat_member.assert_called_once()
        mock_update_expired.assert_called_once_with(tg_id=999001, status="Renewed")

    @patch("src.services.subscription.get_payment")
    @patch("src.services.subscription.update_payment")
    @patch("src.services.subscription.activate_subscription")
    @patch("src.services.subscription.find_expired_user")
    @patch("src.services.subscription.find_member")
    async def test_reuse_existing_invite_link(
        self, mock_find_member, mock_find_expired, mock_activate, mock_update_payment, mock_get_payment
    ):
        """Test that if an invite link was already generated, it is reused and not recreated."""
        mock_get_payment.return_value = {
            "Payment Link ID": "plink_test_12345",
            "TG ID": "999001",
            "Status": "InviteCreated",
            "Invite Link": "https://t.me/+SAVED_LINK",
        }
        mock_find_expired.return_value = None
        mock_find_member.return_value = {"End Date": "12/16/2026"}

        res = await process_payment_link_paid(
            self.payment_link_entity, self.payment_entity, self.bot
        )

        self.assertEqual(res["status"], "success")
        # Should not activate again
        mock_activate.assert_not_called()
        # Should NOT generate a new invite link
        self.bot.create_chat_invite_link.assert_not_called()
        # Should deliver the saved link
        self.bot.send_message.assert_called_once()
        sent_text = self.bot.send_message.call_args.kwargs.get("text")
        self.assertIn("https://t.me/+SAVED_LINK", sent_text)

    @patch("src.services.subscription.get_payment")
    @patch("src.services.subscription.update_payment")
    @patch("src.services.subscription.activate_subscription")
    @patch("src.services.subscription.find_expired_user")
    @patch("src.services.subscription.find_member")
    async def test_concurrent_duplicate_webhooks(
        self, mock_find_member, mock_find_expired, mock_activate, mock_update_payment, mock_get_payment
    ):
        """
        Verify concurrent webhook deliveries for the same payment link ID.
        Per-payment lock serializes execution; subsequent calls see updated state.
        """
        state = {
            "Payment Link ID": "plink_test_12345",
            "TG ID": "999001",
            "Status": "Created",
            "Invite Link": "",
        }

        def mock_get(payment_link_id=None):
            return dict(state)

        def mock_update(payment_link_id, payment_id=None, status=None, invite_link=None):
            if status:
                state["Status"] = status
            if invite_link:
                state["Invite Link"] = invite_link
            return True

        mock_get_payment.side_effect = mock_get
        mock_update_payment.side_effect = mock_update
        mock_find_expired.return_value = None
        mock_activate.return_value = {"action": "created", "end_date": "12/16/2026"}
        mock_find_member.return_value = {"End Date": "12/16/2026"}

        # Launch 3 concurrent webhook calls for the exact same payment_link_id
        tasks = [
            process_payment_link_paid(self.payment_link_entity, self.payment_entity, self.bot)
            for _ in range(3)
        ]
        results = await asyncio.gather(*tasks)

        # First request succeeds; concurrent/subsequent requests see Paid and return already_processed
        statuses = [r["status"] for r in results]
        self.assertIn("success", statuses)
        self.assertEqual(statuses.count("success"), 1)
        self.assertEqual(statuses.count("already_processed"), 2)

        # Exactly 1 invite link was created across all 3 concurrent requests!
        self.assertEqual(self.bot.create_chat_invite_link.call_count, 1)


if __name__ == "__main__":
    unittest.main()
