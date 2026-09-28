from src.sheets import (
    get_expired_records,
    add_expired_user,
    find_expired_user,
)


print("Existing Expired records:")
print(get_expired_records())


print("\nAdding test user...")

result = add_expired_user(
    tg_id=999999999,
    name="Expiry Test",
    username="@expiry_test",
    expired_date="09/28/2026",
)

print("Added:", result)


print("\nFinding test user...")

user = find_expired_user(999999999)

print(user)