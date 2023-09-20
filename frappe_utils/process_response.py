import json

import frappe

from frappe_utils.exceptions import BadGatewayError


def process_response(response):
    reason = response.reason
    try:
        if getattr(response, "json", None):
            reason = response.json()
        if response.ok:
            return response.json()
    except json.JSONDecodeError:
        pass

    frappe.throw(
        "Bad Gateway Error: " + json.dumps(reason), BadGatewayError(reason)
    )  # noqa: 501 isort:skip
