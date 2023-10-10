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
        provider = frappe.get_cached_doc(
            "Custom Provider", authorization_header
        )  # noqa: 501

        if provider.enable:
            return validate_custom_provider(provider)
        else:
            frappe.throw("Frappe provider disabled")

    else:
        frappe.throw(
            """
            No expected header found, please add appropriate value
            for 'X-FRAPPE-CUSTOM-HEADER'
        """
        )


def validate_custom_provider(provider):
    # Validate Referer
    validate_referer(provider)

    # Append Cookies
    cookies = map_provider_cookies(provider)

    # Append header
    headers = map_provider_token(provider)

    # Make provider authorization request
    response = CustomAuthHttpCase().get_token_response(
        method=provider.method,
        url=provider.url,
        headers=headers,
        cookies=cookies,
        verify=not bool(provider.bypass_tls_validate),
    )

    # Map user email from response with provider mapping
    user_email = map_user_email_from_response(provider, response)
    # Check if email from response exists on frappe
    user_exists = frappe.db.exists("User", user_email)

    # Create user if configured
    if not user_exists:
        if provider.create_user_flag:
            create_new_user(provider, response, user_email)
        else:
            frappe.throw(
                """
                No user found for provided email,
                please add user or enable new user creation.
            """
            )

    generate_user_token(user_email, provider.oauth_client)
    frappe.db.commit()


def validate_referer(provider):
    request_referer = frappe.get_request_header("Referer", "")

    # Validate referer
    if request_referer != provider.referer:
        frappe.throw("Found invalid referer: " + request_referer)

    return True


def map_user_email_from_response(provider, response):
    # Map user email from response
    try:
        return get_data(payload=response, param=provider.email_map)  # noqa: 501
    except Exception as e:
        frappe.log_error(
            title="frappe_utils_auth_response_failed_email_parsing",
            message=e,
        )
        frappe.throw(
            """
            Failed to parse email, please check mapping for email response.
        """
        )


def map_provider_cookies(provider):
    # Append cookie
    if provider.header == "Cookie":
        return {
            provider.value: frappe.request.cookies.get(provider.value, "")  # noqa: 501
        }

    return {}


def map_provider_token(provider):
    # Append header
    if provider.header == "Token":
        token_header = frappe.get_request_header(provider.value, "")  # noqa: 501

        return {provider.value: token_header}

    return {}


def create_new_user(provider, response, user_email):
    try:
        user_name = (
            get_data(payload=response, param=provider.name_map)
            if provider.name_map
            else user_email
        )

        # Create User
        user_doc = frappe.get_doc(
            {
                "doctype": "User",
                "email": user_email,
                "send_welcome_email": 0,
            }
        )

        user_doc.first_name = user_name

        for role in provider.roles:
            user_doc.append("roles", {"role": role.role})

        user_doc.insert(ignore_permissions=True)

        return user_doc

    except Exception as e:
        frappe.log_error(
            title="frappe_utils_auth_response_failed_name_parsing", message=e
        )
        frappe.throw(
            """
            Failed to parse name, please check mapping for name response.
        """
        )


def generate_user_token(User, oauth_client):
    # create oauth_bearer_token
    token_doc = frappe.new_doc("OAuth Bearer Token")
    token_doc.user = User
    token_doc.client = oauth_client
    token_doc.access_token = frappe.generate_hash(length=30)
    token_doc.refresh_token = frappe.generate_hash(length=30)
    token_doc.expires_in = 3600
    token_doc.scopes = "openid all"
    token_doc.insert(ignore_permissions=True)

    frappe.local.response = frappe._dict(
        {
            "access_token": token_doc.access_token,
            "refresh_token": token_doc.refresh_token,
            "expires_in": token_doc.expires_in,
        }
    )
    return


def get_data(payload, param):
    param = param.split(".")
    result = payload
    if param:
        for key in param:
            result = result.get(key, {})
        return result
    else:
        return None
