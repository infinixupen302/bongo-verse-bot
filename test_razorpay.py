import razorpay

from src.config import (
    RAZORPAY_KEY_ID,
    RAZORPAY_KEY_SECRET,
)


client = razorpay.Client(
    auth=(
        RAZORPAY_KEY_ID,
        RAZORPAY_KEY_SECRET
    )
)

print("✅ Razorpay client initialized")

order = client.order.create({
    "amount": 5900,  # ₹59 in paise
    "currency": "INR",
    "receipt": "test_receipt_001",
})

print("✅ Test order created")
print(f"Order ID: {order['id']}")
print(f"Amount: ₹{order['amount'] / 100}")
print(f"Status: {order['status']}")