import razorpay

from .config import (
    RAZORPAY_KEY_ID,
    RAZORPAY_KEY_SECRET,
)


client = razorpay.Client(
    auth=(
        RAZORPAY_KEY_ID,
        RAZORPAY_KEY_SECRET
    )
)


def create_payment_link(
    amount,
    description,
    reference_id,
):
    """
    Create a Razorpay Payment Link.

    amount is in INR.
    """

    data = {
        "amount": int(amount * 100),
        "currency": "INR",
        "description": description,
        "reference_id": reference_id,
        "expire_by": None,
        "notify": {
            "sms": False,
            "email": False,
        },
        "reminder_enable": False,
    }

    return client.payment_link.create(data)