import datetime

import frappe


def clear_expiry_token():
    frappe.log_error("cron triggered")

    def expire_token(before_timestamp):
        oauth_bearer_token = frappe.qb.DocType("OAuth Bearer Token")
        query = (
            frappe.qb.from_(oauth_bearer_token)
            .delete()
            .where(oauth_bearer_token.expiration_time < before_timestamp)
        )
        query.run()
        frappe.db.commit()

    frappe_util_setting = frappe.get_doc("Frappe Util Settings")
    expiration_duration = frappe_util_setting.get(
        "oauth_bearer_token_expiration"  # noqa: E501
    )

    # Set default duration
    if not expiration_duration:
        expiration_duration = "2 week"

    if expiration_duration == "1 day":
        now = datetime.datetime.now()
        one_day_ago = now - datetime.timedelta(days=1)
        expire_token(one_day_ago)

    elif expiration_duration == "1 week":
        now = datetime.datetime.now()
        one_week_ago = now - datetime.timedelta(days=7)
        expire_token(one_week_ago)

    elif expiration_duration == "2 week":
        now = datetime.datetime.now()
        one_week_ago = now - datetime.timedelta(days=14)
        expire_token(one_week_ago)

    elif expiration_duration == "1 month":
        now = datetime.datetime.now()
        one_month_ago = now - datetime.timedelta(days=30)
        expire_token(one_month_ago)
