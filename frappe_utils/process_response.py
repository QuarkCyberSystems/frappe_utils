import json

import frappe

from frappe_utils.exceptions import BadGatewayError


def process_response(response):
    reason = response.reason
    try:
        if getattr(response, "json", None):
            reason = response.json()
        if response.status_code < 300 and response.status_code > 199:
            return response.json()
    except json.JSONDecodeError:
        pass
        # return {
        #     "status_code": response.status_code,
        #     "reason": reason,
        # }

    frappe.throw(
        "Bad Gateway Error: " + json.dumps(reason), BadGatewayError(reason)
    )  # noqa: 501 isort:skip
