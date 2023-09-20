from functools import reduce

import frappe

from frappe_utils.custom_auth_case import CustomAuthHttpCase


def validate():
    """
    Additional validation to execute along with frappe request
    """
    authorization_header = frappe.get_request_header(
        "X-FRAPPE-CUSTOM-HEADER", ""
    )  # noqa: E501

    if authorization_header:
        try:
            provider = frappe.get_doc("Custom Provider", authorization_header)

            headers = {provider.header: provider.value}

            payload = CustomAuthHttpCase().get_token_response(
                method=provider.method, url=provider.url, headers=headers
            )

            mapping_keys = provider.response_map.split(".")
            if mapping_keys:
                result = reduce(
                    lambda data, key: data[key] if key in data else None,
                    mapping_keys,
                    payload,
                )

                frappe.log_error(title="Auth Response", message=result)
        except Exception:
            frappe.log_error(
                title="Auth Error", message=frappe.get_traceback()
            )  # noqa: 501

    pass
