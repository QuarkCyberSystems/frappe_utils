from functools import reduce

import frappe

from frappe_utils.custom_auth_case import CustomAuthHttpCase


@frappe.whitelist()
def validate():
    """
    Additional validation to execute along with frappe request
    """
    authorization_header = frappe.get_request_header(
        "X-FRAPPE-CUSTOM-HEADER", ""
    )  # noqa: E501

    if authorization_header:
        try:
            provider = frappe.get_cached_doc(
                "Custom Provider", authorization_header
            )  # noqa: 501
            cookies, headers = {}, {}

            if provider.header == "Cookie":
                cookies = {
                    provider.value: frappe.request.cookies.get(
                        provider.value, ""
                    )  # noqa: 501
                }
            elif provider.header == "Token":
                token_header = frappe.get_request_header(provider.value, "")
                headers = {provider.value: token_header}

            payload = CustomAuthHttpCase().get_token_response(
                method=provider.method,
                url=provider.url,
                headers=headers,
                cookies=cookies,
            )

            mapped_payload = None
            mapping_keys = (
                provider.response_map.split(".")
                if provider.response_map
                else None  # noqa: 501
            )
            if mapping_keys:
                mapped_payload = reduce(
                    lambda data, key: data[key] if key in data else None,
                    mapping_keys,
                    payload,
                )

            frappe.log_error(
                title="frappe_utils_auth_response",
                message=mapped_payload if mapped_payload else payload,
            )
        except Exception:
            frappe.log_error(
                title="frappe_utils_auth_error", message=frappe.get_traceback()
            )  # noqa: 501

    pass
