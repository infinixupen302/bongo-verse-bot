from src.sheets import add_payment

row = add_payment(
    tg_id=999999999,
    order_id="TEST_ORDER",
    plan="1 Month",
    amount=59,
    payment_date="28/09/2026",
    status="TEST"
)

print(f"✅ Test payment written to row {row}")