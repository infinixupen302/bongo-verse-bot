import gspread
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from google.oauth2.service_account import Credentials

from .config import (
    SHEET_ID,
    SHEET_NAME,
    PAYMENTS_SHEET_NAME,
    EXPIRED_SHEET_NAME,
    GOOGLE_CREDENTIALS,
)

logger = logging.getLogger(__name__)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

# Cached client and spreadsheet references
_gspread_client: Optional[gspread.Client] = None
_spreadsheet: Optional[gspread.Spreadsheet] = None


def get_spreadsheet() -> gspread.Spreadsheet:
    """
    Get or initialize the cached Google Spreadsheet instance.
    Automatically handles credential authorization and refreshing.
    """
    global _gspread_client, _spreadsheet

    if _spreadsheet is None or _gspread_client is None:
        credentials = Credentials.from_service_account_file(
            GOOGLE_CREDENTIALS,
            scopes=SCOPES,
        )
        _gspread_client = gspread.authorize(credentials)
        _spreadsheet = _gspread_client.open_by_key(SHEET_ID)

    return _spreadsheet


def get_sheet(sheet_name: str = SHEET_NAME) -> gspread.Worksheet:
    """Retrieve a specific worksheet by name."""
    spreadsheet = get_spreadsheet()
    return spreadsheet.worksheet(sheet_name)


def get_payments_sheet() -> gspread.Worksheet:
    """Retrieve the Payments worksheet."""
    return get_sheet(PAYMENTS_SHEET_NAME)


def get_expired_sheet() -> gspread.Worksheet:
    """Retrieve the Expired worksheet."""
    return get_sheet(EXPIRED_SHEET_NAME)


def _normalize_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize record keys by stripping whitespace (e.g. 'Username ' -> 'Username').
    Preserves both stripped and original keys for full backwards-compatibility.
    """
    normalized: Dict[str, Any] = {}
    for key, value in record.items():
        stripped_key = str(key).strip()
        normalized[stripped_key] = value
        if stripped_key != key:
            normalized[key] = value
    return normalized


def parse_date(date_str: str) -> Optional[datetime]:
    """
    Parse date string safely across common Google Sheets and user formats.
    Returns datetime object or None if invalid.
    """
    if not date_str or not isinstance(date_str, str):
        return None

    cleaned = date_str.strip()
    if cleaned in ("Lifetime", "∞", "inf", "Infinity"):
        return None

    formats = [
        "%m/%d/%Y",
        "%d/%m/%Y",
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%m-%d-%Y",
        "%Y/%m/%d",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(cleaned, fmt)
        except ValueError:
            continue

    return None


# =========================================================
# MEMBERS (Sheet1)
# =========================================================

def get_all_members() -> List[Dict[str, Any]]:
    """Retrieve all active/stored members from Sheet1 (headers at row 3)."""
    sheet = get_sheet(SHEET_NAME)
    records = sheet.get_all_records(head=3)
    return [_normalize_record(r) for r in records]


def find_member(tg_id: int | str) -> Optional[Dict[str, Any]]:
    """Find a subscriber record in Sheet1 by Telegram user ID."""
    tg_id_str = str(tg_id).strip()
    members = get_all_members()

    for member in members:
        if str(member.get("ID", "")).strip() == tg_id_str:
            return member

    return None


def get_member_row(tg_id: int | str) -> Optional[int]:
    """
    Find the 1-based row index of a subscriber in Sheet1.
    Headers are at row 3; data starts at row 4.
    """
    sheet = get_sheet(SHEET_NAME)
    records = sheet.get_all_records(head=3)
    tg_id_str = str(tg_id).strip()

    for index, member in enumerate(records, start=4):
        if str(member.get("ID", "")).strip() == tg_id_str:
            return index

    return None


def add_member(
    tg_id: int | str,
    name: str,
    username: str,
    start_date: str,
    end_date: str,
) -> int:
    """
    Add a new subscriber row to Sheet1 in a single atomic batch update.
    Inserts exact formulas for S. No, Status, and Days Left.
    """
    sheet = get_sheet(SHEET_NAME)
    all_values = sheet.get_all_values()
    next_row = len(all_values) + 1

    # Exact formulas matching production sheet specification
    status_formula = f'=IF(F{next_row}>$C$2,"Active","Expired")'
    days_left_formula = f'=IF(ISNUMBER(F{next_row}),F{next_row}-$C$2,"∞")'

    clean_username = username if username and username.strip() else "N/A"
    clean_name = name if name and name.strip() else "User"

    row_data = [
        f"=ROW()-3",
        str(tg_id),
        clean_name,
        clean_username,
        start_date,
        end_date,
        status_formula,
        days_left_formula,
    ]

    sheet.update(
        range_name=f"A{next_row}:H{next_row}",
        values=[row_data],
        raw=False,
    )

    logger.info(f"Added member {tg_id} at row {next_row}")
    return next_row


def update_member(
    tg_id: int | str,
    name: Optional[str] = None,
    username: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
) -> bool:
    """
    Update an existing member in Sheet1 in a single batch range update (Cols C to F).
    Preserves S. No. and formula columns (G, H).
    """
    sheet = get_sheet(SHEET_NAME)
    row = get_member_row(tg_id)
    if row is None:
        return False

    current_data = sheet.get(f"C{row}:F{row}")
    current_values = current_data[0] if current_data else ["", "", "", ""]
    while len(current_values) < 4:
        current_values.append("")

    new_name = name if name is not None else current_values[0]
    new_username = username if username is not None else current_values[1]
    new_start = start_date if start_date is not None else current_values[2]
    new_end = end_date if end_date is not None else current_values[3]

    sheet.update(
        range_name=f"C{row}:F{row}",
        values=[[new_name, new_username, new_start, new_end]],
        raw=False,
    )
    return True


def delete_member(tg_id: int | str) -> bool:
    """Remove a member row from Sheet1."""
    sheet = get_sheet(SHEET_NAME)
    row = get_member_row(tg_id)
    if row is None:
        return False

    sheet.delete_rows(row)
    logger.info(f"Deleted member {tg_id} from row {row}")
    return True


# =========================================================
# ACTIVATE / RENEW SUBSCRIPTION
# =========================================================

def activate_subscription(
    tg_id: int | str,
    plan_days: int,
    payment_date: str,
    name: str,
    username: str,
) -> Dict[str, Any]:
    """
    Activate a new subscription or extend an active one.
    Protects lifetime subscriptions from being overwritten or degraded.
    """
    payment_dt = parse_date(payment_date) or datetime.now()
    member = find_member(tg_id)

    if member:
        end_date_raw = str(member.get("End Date", "")).strip()

        # Check for lifetime status
        if end_date_raw in ("Lifetime", "∞") or "∞" in str(member.get("Days Left", "")):
            logger.info(f"User {tg_id} is a Lifetime member. Preserving status.")
            return {
                "action": "lifetime_preserved",
                "start_date": str(member.get("Start Date", payment_date)),
                "end_date": "Lifetime",
            }

        current_end = parse_date(end_date_raw)

        # Active member renewal: extend from current end date
        if current_end and current_end.date() >= payment_dt.date():
            start_date = str(member.get("Start Date", payment_date))
            new_end = current_end + timedelta(days=plan_days)
        else:
            # Expired member renewal
            start_date = payment_date
            new_end = payment_dt + timedelta(days=plan_days)

        new_end_str = new_end.strftime("%m/%d/%Y")

        update_member(
            tg_id=tg_id,
            name=name,
            username=username,
            start_date=start_date,
            end_date=new_end_str,
        )

        return {
            "action": "renewed",
            "start_date": start_date,
            "end_date": new_end_str,
        }

    else:
        # Brand new subscriber
        start_date = payment_date
        new_end = payment_dt + timedelta(days=plan_days)
        new_end_str = new_end.strftime("%m/%d/%Y")

        add_member(
            tg_id=tg_id,
            name=name,
            username=username,
            start_date=start_date,
            end_date=new_end_str,
        )

        return {
            "action": "created",
            "start_date": start_date,
            "end_date": new_end_str,
        }


# =========================================================
# PAYMENTS SHEET
# =========================================================

def get_all_payments() -> List[Dict[str, Any]]:
    """Retrieve all payment records."""
    sheet = get_payments_sheet()
    records = sheet.get_all_records()
    return [_normalize_record(r) for r in records]


def get_payment(payment_link_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve payment record by Payment Link ID."""
    payment_link_id = str(payment_link_id).strip()
    payments = get_all_payments()

    for p in payments:
        if str(p.get("Payment Link ID", "")).strip() == payment_link_id:
            return p

    return None


def add_payment(
    tg_id: int | str,
    payment_link_id: str,
    plan: str,
    amount: int | float,
    payment_date: str,
    status: str = "Created",
) -> int:
    """
    Append a new payment record if not already existing.
    Prevents duplicate rows for the same Payment Link ID.
    """
    existing = get_payment(payment_link_id)
    if existing:
        logger.info(f"Payment record for {payment_link_id} already exists.")
        return 0

    sheet = get_payments_sheet()
    values = sheet.get_all_values()
    next_row = len(values) + 1
    serial_number = max(1, next_row - 1)

    row = [
        serial_number,
        str(tg_id),
        str(payment_link_id).strip(),
        "",          # Payment ID (filled on webhook)
        plan,
        amount,
        payment_date,
        status,
        "",          # Invite Link (filled on activation)
    ]

    sheet.update(
        range_name=f"A{next_row}:I{next_row}",
        values=[row],
        raw=False,
    )
    return next_row


def update_payment(
    payment_link_id: str,
    payment_id: Optional[str] = None,
    status: Optional[str] = None,
    invite_link: Optional[str] = None,
) -> bool:
    """
    Update payment details for a specific Payment Link ID in a single batch range update.
    """
    sheet = get_payments_sheet()
    records = sheet.get_all_records()
    payment_link_id_str = str(payment_link_id).strip()

    for row_number, payment in enumerate(records, start=2):
        if str(payment.get("Payment Link ID", "")).strip() == payment_link_id_str:
            # Current row values: D: Payment ID, E: Plan, F: Amount, G: Date, H: Status, I: Invite Link
            current_vals = sheet.get(f"D{row_number}:I{row_number}")
            row_slice = current_vals[0] if current_vals else ["", "", "", "", "", ""]
            while len(row_slice) < 6:
                row_slice.append("")

            if payment_id is not None:
                row_slice[0] = payment_id
            if status is not None:
                row_slice[4] = status
            if invite_link is not None:
                row_slice[5] = invite_link

            sheet.update(
                range_name=f"D{row_number}:I{row_number}",
                values=[row_slice],
                raw=False,
            )
            return True

    return False


# =========================================================
# EXPIRED SHEET
# =========================================================

def get_expired_records() -> List[Dict[str, Any]]:
    """Retrieve all records from the Expired worksheet."""
    sheet = get_expired_sheet()
    records = sheet.get_all_records()
    return [_normalize_record(r) for r in records]


def find_expired_user(tg_id: int | str) -> Optional[Dict[str, Any]]:
    """Find user record in the Expired worksheet."""
    tg_id_str = str(tg_id).strip()
    records = get_expired_records()

    for record in records:
        if str(record.get("ID", "")).strip() == tg_id_str:
            return record

    return None


def add_expired_user(
    tg_id: int | str,
    name: str,
    username: str,
    expired_date: str,
) -> bool:
    """Record an expired user in the Expired worksheet if not present."""
    existing = find_expired_user(tg_id)
    if existing:
        return False

    sheet = get_expired_sheet()
    values = sheet.get_all_values()
    next_row = len(values) + 1

    clean_username = username if username and username.strip() else "N/A"
    clean_name = name if name and name.strip() else "User"

    row = [
        str(tg_id),
        clean_name,
        clean_username,
        expired_date,
        "",         # Removed Date
        "Expired",  # Status
        "",         # 3-Day Notice
        "",         # 2-Day Notice
        "",         # 1-Day Notice
        "",         # Expiry Notice
    ]

    sheet.update(
        range_name=f"A{next_row}:J{next_row}",
        values=[row],
        raw=False,
    )
    return True


def update_expired_user(
    tg_id: int | str,
    removed_date: Optional[str] = None,
    status: Optional[str] = None,
    notice_3_day: Optional[str] = None,
    notice_2_day: Optional[str] = None,
    notice_1_day: Optional[str] = None,
    expiry_notice: Optional[str] = None,
) -> bool:
    """Update historical status and notices in the Expired worksheet."""
    sheet = get_expired_sheet()
    records = sheet.get_all_records()
    tg_id_str = str(tg_id).strip()

    for row_number, record in enumerate(records, start=2):
        if str(record.get("ID", "")).strip() == tg_id_str:
            current_vals = sheet.get(f"E{row_number}:J{row_number}")
            row_slice = current_vals[0] if current_vals else ["", "", "", "", "", ""]
            while len(row_slice) < 6:
                row_slice.append("")

            if removed_date is not None:
                row_slice[0] = removed_date
            if status is not None:
                row_slice[1] = status
            if notice_3_day is not None:
                row_slice[2] = notice_3_day
            if notice_2_day is not None:
                row_slice[3] = notice_2_day
            if notice_1_day is not None:
                row_slice[4] = notice_1_day
            if expiry_notice is not None:
                row_slice[5] = expiry_notice

            sheet.update(
                range_name=f"E{row_number}:J{row_number}",
                values=[row_slice],
                raw=False,
            )
            return True

    return False
