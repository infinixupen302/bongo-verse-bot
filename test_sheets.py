import gspread
from google.oauth2.service_account import Credentials

SHEET_ID = "1SHkWYfQ3MTB2bHdjsbYFM9mF35v0UTYljvGXU4vRRxU"
SHEET_NAME = "Sheet1"

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

credentials = Credentials.from_service_account_file(
    "credentials/google-service-account.json",
    scopes=SCOPES
)

client = gspread.authorize(credentials)

spreadsheet = client.open_by_key(SHEET_ID)
sheet = spreadsheet.worksheet(SHEET_NAME)

print("✅ Connected to Google Sheets")

# Read existing records
records = sheet.get_all_records(head=3)
print(f"📊 Existing subscriptions: {len(records)}")

# Find next empty row
next_row = len(sheet.get_all_values()) + 1

# Temporary test data
test_data = [
    next_row - 3,
    "TEST_TG_ID",
    "BOT TEST USER",
    "@bot_test",
    "09/28/2026",
    "09/29/2026",
    "TEST",
    1
]

# Write test row
sheet.update(
    range_name=f"A{next_row}:H{next_row}",
    values=[test_data]
)

print(f"✍️ Test row written at row {next_row}")

# Read it back
written_data = sheet.get(f"A{next_row}:H{next_row}")

print("📖 Written data:")
print(written_data)

# Delete the test row
sheet.delete_rows(next_row)

print("🗑️ Test row deleted")
print("✅ READ + WRITE test completed successfully!")