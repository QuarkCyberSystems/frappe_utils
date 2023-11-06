import datetime

import frappe


def extract_payload():
    return {
        "body": get_body(),
        "query": frappe.request.args if frappe.request.args else {},
        "user": frappe.session.user if frappe.session.user else None,
    }


def get_body():
    try:
        return frappe.request.json
    except Exception:
        return {}


def format_date(date: str) -> str:
    try:
        if isinstance(date, str) and len(date) > 0:
            return date.replace("-", "/")
        d = date
        return d.strftime("%d/%m/%Y")
    except Exception:
        return date


def format_date_ymd(date: str) -> str:
    try:
        # eg: dd-mm-yyyy
        if isinstance(date, str) and len(date) > 0:
            date_list = date.split("-")
            datetime.datetime(
                year=date_list[2], month=date_list[1], day=date_list[0]  # noqa: E501
            )

            return f"{date_list[2]}-{date_list[1]}-{date_list[0]}"

    except Exception:
        return date


def valid_date(date: str):
    try:
        # eg: yyyy-mm-dd
        date_list = date.split("-")
        return f"{date_list[2]}-{date_list[1]}-{date_list[0]}"

    except Exception:
        return False
