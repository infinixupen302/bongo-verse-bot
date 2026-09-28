import gspread

from datetime import datetime, timedelta

from google.oauth2.service_account import Credentials

from .config import (
    SHEET_ID,
    SHEET_NAME,
    PAYMENTS_SHEET_NAME,
    GOOGLE_CREDENTIALS,
    EXPIRED_SHEET_NAME
)


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


# =========================================================
# GOOGLE SHEETS CONNECTION
# =========================================================

def get_spreadsheet():
    credentials = Credentials.from_service_account_file(
        GOOGLE_CREDENTIALS,
        scopes=SCOPES,
    )

    client = gspread.authorize(credentials)

    return client.open_by_key(SHEET_ID)


def get_sheet():
    spreadsheet = get_spreadsheet()

    return spreadsheet.worksheet(SHEET_NAME)


# =========================================================
# MEMBERS
# =========================================================

def get_all_members():
    sheet = get_sheet()

    return sheet.get_all_records(head=3)


def find_member(tg_id):
    members = get_all_members()

    tg_id = str(tg_id).strip()

    for member in members:

        if str(member.get("ID", "")).strip() == tg_id:
            return member

    return None


def get_member_row(tg_id):

    sheet = get_sheet()

    records = sheet.get_all_records(head=3)

    tg_id = str(tg_id).strip()

    for index, member in enumerate(records, start=4):

        if str(member.get("ID", "")).strip() == tg_id:
            return index

    return None


def add_member(
    tg_id,
    name,
    username,
    start_date,
    end_date,
):
    sheet = get_sheet()

    values = sheet.get_all_values()

    next_row = len(values) + 1

    serial_number = next_row - 3

    row = [
        serial_number,
        str(tg_id),
        name,
        username,
        start_date,
        end_date,
    ]

    sheet.update(
        range_name=f"A{next_row}:F{next_row}",
        values=[row],
        raw=False,
    )

    # Status formula
    status_formula = (
        f'=IF(F{next_row}>$C$2,"Active","Expired")'
    )

    # Days Left formula
    days_left_formula = (
        f'=IF(ISNUMBER(F{next_row}),F{next_row}-$C$2,"")'
    )

    sheet.update(
        range_name=f"G{next_row}:H{next_row}",
        values=[
            [
                status_formula,
                days_left_formula,
            ]
        ],
        raw=False,
    )

    return next_row
def update_member(
    tg_id,
    name=None,
    username=None,
    start_date=None,
    end_date=None,
    status=None,
):

    sheet = get_sheet()

    row = get_member_row(tg_id)

    if row is None:
        return False

    updates = {
        3: name,
        4: username,
        5: start_date,
        6: end_date,
        7: status,
    }

    for column, value in updates.items():

        if value is not None:

            sheet.update_cell(
                row,
                column,
                value,
            )

    return True


# =========================================================
# ACTIVATE / RENEW SUBSCRIPTION
# =========================================================

def activate_subscription(
    tg_id,
    plan_days,
    payment_date,
    name,
    username,
):

    payment_dt = datetime.strptime(
        payment_date,
        "%m/%d/%Y",
    )

    member = find_member(tg_id)

    if member:

        end_date_str = str(
            member.get(
                "End Date",
                "",
            )
        ).strip()

        try:

            current_end = datetime.strptime(
                end_date_str,
                "%m/%d/%Y",
            )

        except ValueError:

            current_end = payment_dt

        if current_end.date() >= payment_dt.date():

            start_date = str(
                member.get(
                    "Start Date",
                    payment_date,
                )
            )

            new_end = (
                current_end
                + timedelta(days=plan_days)
            )

        else:

            start_date = payment_date

            new_end = (
                payment_dt
                + timedelta(days=plan_days)
            )

        update_member(
            tg_id=tg_id,
            name=name,
            username=username,
            start_date=start_date,
            end_date=new_end.strftime(
                "%m/%d/%Y"
            ),
        )

        return {
            "action": "renewed",
            "start_date": start_date,
            "end_date": new_end.strftime(
                "%m/%d/%Y"
            ),
        }

    else:

        start_date = payment_date

        end_date = (
            payment_dt
            + timedelta(days=plan_days)
        )

        add_member(
            tg_id=tg_id,
            name=name,
            username=username,
            start_date=start_date,
            end_date=end_date.strftime(
                "%m/%d/%Y"
            ),
        )

        return {
            "action": "created",
            "start_date": start_date,
            "end_date": end_date.strftime(
                "%m/%d/%Y"
            ),
        }


# =========================================================
# PAYMENTS SHEET
# =========================================================

def get_payments_sheet():

    spreadsheet = get_spreadsheet()

    return spreadsheet.worksheet(
        PAYMENTS_SHEET_NAME
    )


def add_payment(
    tg_id,
    payment_link_id,
    plan,
    amount,
    payment_date,
    status="Created",
):

    sheet = get_payments_sheet()

    values = sheet.get_all_values()

    next_row = len(values) + 1

    serial_number = next_row - 1

    row = [
        serial_number,
        str(tg_id),
        payment_link_id,
        "",
        plan,
        amount,
        payment_date,
        status,
        "",
    ]

    sheet.update(
        range_name=f"A{next_row}:I{next_row}",
        values=[row],
    )

    return next_row


def get_payment(payment_link_id):

    sheet = get_payments_sheet()

    records = sheet.get_all_records()

    for payment in records:

        if (
            str(
                payment.get(
                    "Payment Link ID",
                    "",
                )
            ).strip()
            ==
            str(payment_link_id).strip()
        ):

            return payment

    return None


def update_payment(
    payment_link_id,
    payment_id=None,
    status=None,
    invite_link=None,
):

    sheet = get_payments_sheet()

    records = sheet.get_all_records()

    for row_number, payment in enumerate(
        records,
        start=2,
    ):

        if (
            str(
                payment.get(
                    "Payment Link ID",
                    "",
                )
            ).strip()
            ==
            str(payment_link_id).strip()
        ):

            if payment_id is not None:

                sheet.update_cell(
                    row_number,
                    4,
                    payment_id,
                )

            if status is not None:

                sheet.update_cell(
                    row_number,
                    8,
                    status,
                )

            if invite_link is not None:

                sheet.update_cell(
                    row_number,
                    9,
                    invite_link,
                )

            return True

    return False
# =========================================================
# EXPIRED USERS SHEET
# =========================================================

def get_expired_sheet():
    spreadsheet = get_spreadsheet()

    return spreadsheet.worksheet(
        EXPIRED_SHEET_NAME
    )


def get_expired_records():
    sheet = get_expired_sheet()

    return sheet.get_all_records()


def find_expired_user(tg_id):
    records = get_expired_records()

    tg_id = str(tg_id).strip()

    for record in records:

        if str(
            record.get(
                "ID",
                "",
            )
        ).strip() == tg_id:

            return record

    return None


def add_expired_user(
    tg_id,
    name,
    username,
    expired_date,
):
    sheet = get_expired_sheet()

    existing = find_expired_user(tg_id)

    # Don't create duplicate records.
    if existing:
        return False

    values = sheet.get_all_values()

    next_row = len(values) + 1

    row = [
        str(tg_id),
        name,
        username,
        expired_date,
        "",
        "Expired",
        "",
        "",
        "",
        "",
    ]

    sheet.update(
        range_name=f"A{next_row}:J{next_row}",
        values=[row],
    )

    return True


def update_expired_user(
    tg_id,
    removed_date=None,
    status=None,
    notice_3_day=None,
    notice_2_day=None,
    notice_1_day=None,
    expiry_notice=None,
):
    sheet = get_expired_sheet()

    records = sheet.get_all_records()

    tg_id = str(tg_id).strip()

    for row_number, record in enumerate(
        records,
        start=2,
    ):

        if str(
            record.get(
                "ID",
                "",
            )
        ).strip() != tg_id:

            continue

        updates = {
            5: removed_date,
            6: status,
            7: notice_3_day,
            8: notice_2_day,
            9: notice_1_day,
            10: expiry_notice,
        }

        for column, value in updates.items():

            if value is not None:

                sheet.update_cell(
                    row_number,
                    column,
                    value,
                )

        return True

    return False
def delete_member(tg_id):
    sheet = get_sheet()

    row = get_member_row(tg_id)

    if row is None:
        return False

    sheet.delete_rows(row)

    return True