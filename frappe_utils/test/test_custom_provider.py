import unittest

import frappe
import requests

from frappe_utils.auth import get_data

referer = "https://www.google.com"
provider_name = "Provider X"
api_endpoint = "http://172.17.0.1:10001/token-get"
email_api_endpoint_url = "http://172.17.0.1:10001/token-get-email"
api_response = {}
name_map = "data.fullName"
email_map = "data.emailId"
prefix = "data.employee_id"
separator = "_"
suffix = "data.mobile"
domain = "ril.com"
token = "token"
oauth_client = "RIL"


def fetch_endpoint_data(endpoint):
    headers = {"Token": token}
    global api_response
    api_response = requests.get(endpoint, headers=headers).json()


def create_oauth_client():
    oauth_client_doc = frappe.get_doc(
        {
            "doctype": "OAuth Client",
            "app_name": oauth_client,
            "scopes": "openid all",
            "default_redirect_uri": referer,
        }
    )
    oauth_client_doc.insert()
    frappe.db.commit()


def create_custom_provider(endpoint):
    oauth_client_doc = frappe.db.get(
        "OAuth Client", filters={"app_name": oauth_client}
    )  # noqa: 501

    provider_doc = frappe.get_doc(
        {
            "doctype": "Custom Provider",
            "enable": True,
            "method": "GET",
            "email_map": email_map,
            "bypass_tls_validate": True,
            "header": "Token",
            "oauth_client": oauth_client_doc.client_id,
            "provider_name": provider_name,
            "referer": referer,
            "url": endpoint,
            "value": token,
            "create_user_flag": True,
            "roles": [{"role": "System Manager"}],
        }
    )
    provider_doc.insert()
    frappe.db.commit()


def set_name_map():
    provider_doc = frappe.get_doc("Custom Provider", provider_name)
    provider_doc.name_map = name_map
    provider_doc.save()
    frappe.db.commit()


def create_domain():
    domain_doc = frappe.get_doc({"doctype": "Domain", "domain": domain})
    domain_doc.insert()
    frappe.db.commit()


def set_non_email_user():
    provider_doc = frappe.get_doc("Custom Provider", provider_name)
    provider_doc.non_email_user_flag = True
    provider_doc.prefix = prefix
    provider_doc.separator = separator
    provider_doc.suffix = suffix
    provider_doc.domain = frappe.get_doc("Domain", domain)
    provider_doc.save()
    frappe.db.commit()


def generate_bearer_token():
    url = frappe.utils.get_url() + "/api/method/frappe_utils.auth.validate"
    headers = {
        "X-FRAPPE-CUSTOM-HEADER": provider_name,
        "Referer": referer,
        "Token": token,
    }
    requests.get(url, headers=headers)


def check_bearer_token(user):
    access_tokens = frappe.db.get_list(
        "OAuth Bearer Token", filters={"user": user}
    )  # noqa: 501
    if not access_tokens:
        frappe.throw("OAuth Bearer Token not generated")


def remove_domain():
    frappe.delete_doc("Domain", domain)
    frappe.db.commit()


def remove_bearer_tokens(user):
    access_tokens = frappe.get_list(
        "OAuth Bearer Token", filters={"user": user}
    )  # noqa: 501
    for token in access_tokens:
        frappe.delete_doc("OAuth Bearer Token", token.name)
    frappe.db.commit()


def remove_user(user):
    frappe.delete_doc("User", user)
    frappe.db.commit()


def remove_custom_provider():
    frappe.delete_doc("Custom Provider", provider_name)
    frappe.db.commit()


def remove_oauth_client():
    frappe.db.delete("OAuth Client", filters={"app_name": oauth_client})
    frappe.db.commit()


class TestCustomProvider(unittest.TestCase):
    frappe.set_user("Administrator")

    def test_email_user(self):
        fetch_endpoint_data(email_api_endpoint_url)
        create_oauth_client()
        create_custom_provider(email_api_endpoint_url)
        generate_bearer_token()
        check_bearer_token(get_data(api_response, email_map))

        remove_bearer_tokens(get_data(api_response, email_map))
        remove_custom_provider()
        remove_oauth_client()
        remove_user(get_data(api_response, email_map))

    def test_named_user(self):
        fetch_endpoint_data(email_api_endpoint_url)
        create_oauth_client()
        create_custom_provider(email_api_endpoint_url)
        set_name_map()
        generate_bearer_token()
        check_bearer_token(get_data(api_response, email_map))

        remove_bearer_tokens(get_data(api_response, email_map))
        remove_custom_provider()
        remove_oauth_client()
        remove_user(get_data(api_response, email_map))

    def test_non_email_user(self):
        fetch_endpoint_data(api_endpoint)
        create_oauth_client()
        create_custom_provider(api_endpoint)
        create_domain()
        set_non_email_user()
        generate_bearer_token()
        check_bearer_token(
            get_data(api_response, prefix)
            + separator
            + get_data(api_response, suffix)
            + "@"
            + domain
        )

        remove_bearer_tokens(
            get_data(api_response, prefix)
            + separator
            + get_data(api_response, suffix)
            + "@"
            + domain
        )
        remove_custom_provider()
        remove_oauth_client()
        remove_user(
            get_data(api_response, prefix)
            + separator
            + get_data(api_response, suffix)
            + "@"
            + domain
        )
        remove_domain()
