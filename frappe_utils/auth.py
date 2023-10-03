import frappe

from frappe_utils.custom_auth_case import CustomAuthHttpCase


@frappe.whitelist(allow_guest=True)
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
            if provider.enable:
                header_referer = frappe.get_request_header("Referer", "")
                if header_referer != provider.referer:
                    frappe.throw("Invalid Referer " + header_referer)

                if provider.header == "Cookie":
                    cookies = {
                        provider.value: frappe.request.cookies.get(
                            provider.value, ""
                        )  # noqa: 501
                    }
                elif provider.header == "Token":
                    token_header = frappe.get_request_header(
                        provider.value, ""
                    )  # noqa: 501
                    headers = {provider.value: token_header}
                payload = CustomAuthHttpCase().get_token_response(
                    method=provider.method,
                    url=provider.url,
                    headers=headers,
                    cookies=cookies,
                )
                user_email = get_data(
                    payload=payload, param=provider.email_map
                )  # noqa: 501
                user_name = get_data(payload=payload, param=provider.name_map)
                if user_email:
                    user_doc = frappe.db.exists("User", user_email)
                    # if !user and create user then create user
                    if not user_doc and provider.create_user_flag:
                        user_doc = frappe.get_doc(
                            {
                                "doctype": "User",
                                "email": user_email,
                                "send_welcome_email": 0,
                            }
                        )

                        user_doc.first_name = (
                            user_name if user_name else user_email  # noqa: 501
                        )
                        for role in provider.roles:
                            user_doc.append("roles", {"role": role.role})

                        user_doc.insert(ignore_permissions=True)

                    # create oauth_bearer_token
                    token_doc = frappe.new_doc("OAuth Bearer Token")
                    token_doc.user = user_doc
                    token_doc.client = provider.oauth_client
                    token_doc.access_token = frappe.generate_hash(length=30)
                    token_doc.refresh_token = frappe.generate_hash(length=30)
                    token_doc.expires_in = 3600
                    token_doc.scopes = "openid all"
                    token_doc.insert(ignore_permissions=True)
                    return {
                        "access_token": token_doc.access_token,
                        "refresh_token": token_doc.refresh_token,
                    }

                frappe.log_error(
                    title="frappe_utils_auth_response",
                    message=user_email if user_email else payload,
                )
        except Exception:
            frappe.log_error(
                title="frappe_utils_auth_error", message=frappe.get_traceback()
            )  # noqa: 501

    pass


def get_user(email):
    return frappe.db.exists("User", email)


def get_data(payload, param):
    param = param.split(".")
    result = payload
    if param:
        for key in param:
            result = result.get(key, {})
        return result
    else:
        return None
