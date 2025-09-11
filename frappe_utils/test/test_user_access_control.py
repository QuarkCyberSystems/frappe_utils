import unittest

import frappe

# from frappe.exceptions import ValidationError

# List to store the records and doctypes to be deleted
# Sequence is IMPORTANT
tear_down_data = {
    "User Permission Rule": [],
    "User Permission": [],
    "User Access Control": [],
    "Access Control": [],
    "Permission Rule": [],
    "Custom Address": [],
    "Custom Country": [],
    "Unified Application Access": [],
    "User": [],
    "DocType": [],
}


def set_up_doctype():
    # Country doctype
    country_doctype = frappe.get_doc(
        {
            "doctype": "DocType",
            "module": "Frappe Utils",
            "naming_rule": "By fieldname",
            "autoname": "field:country_name",
            "fields": [
                {
                    "fieldname": "country_name",
                    "label": "Country Name",
                    "fieldtype": "Data",
                    "reqd": 1,
                },
            ],
            "permissions": [
                {
                    "role": "Sales Manager",
                    "read": 1,
                    "write": 0,
                    "create": 0,
                    "delete": 0,
                },
                {
                    "role": "System Manager",
                    "read": 1,
                    "write": 1,
                    "create": 1,
                    "delete": 1,
                },
            ],
        }
    )
    country_doctype.name = "Custom Country"
    country_doctype.insert()
    tear_down_data["DocType"].append(country_doctype.name)

    # Address doctype
    address_doctype = frappe.get_doc(
        {
            "doctype": "DocType",
            "module": "Frappe Utils",
            "naming_rule": "By fieldname",
            "autoname": "field:address_title",
            "fields": [
                {
                    "fieldname": "address_title",
                    "fieldtype": "Data",
                    "label": "Address Title",
                    "reqd": 1,
                },
                {
                    "fieldname": "country",
                    "fieldtype": "Link",
                    "label": "Country",
                    "options": "Custom Country",
                    "reqd": 1,
                },
            ],
            "permissions": [
                {
                    "role": "Sales Manager",
                    "read": 1,
                    "write": 0,
                    "create": 0,
                    "delete": 0,
                },
                {
                    "role": "System Manager",
                    "read": 1,
                    "write": 1,
                    "create": 1,
                    "delete": 1,
                },
            ],
        }
    )
    address_doctype.name = "Custom Address"
    address_doctype.insert()
    tear_down_data["DocType"].append(address_doctype.name)


def create_entries_in_country_doctype():
    countries = ["Australia", "India", "Pakistan"]

    for country in countries:
        country_doc = frappe.get_doc(
            {
                "doctype": "Custom Country",
                "country_name": f"{country}",
            }
        )
        country_doc.insert()
        tear_down_data["Custom Country"].append(country_doc.name)


def create_entries_in_address_doctype():
    cities = {
        "Canberra": "Australia",
        "Delhi": "India",
        "Islamabad": "Pakistan",
    }

    for city, country in cities.items():
        address_doc = frappe.get_doc(
            {
                "doctype": "Custom Address",
                "address_title": f"{city}",
                "country": f"{country}",
            }
        )
        address_doc.insert()
        tear_down_data["Custom Address"].append(address_doc.name)


def create_entries_in_unified_application_access_doctype():
    unified_application_entires = {
        "Custom Amazon": "www.amazon.com",
        "Custom Flipkart": "www.flipkart.com",
    }

    for unified_app, url in unified_application_entires.items():
        unified_application_access_doc = frappe.get_doc(
            {
                "doctype": "Unified Application Access",
                "icon": "table",
                "application_name": f"{unified_app}",
                "url": f"{url}",
                "description": "welcome to e-commerce",
            }
        )
        unified_application_access_doc.insert()
        tear_down_data["Unified Application Access"].append(
            unified_application_access_doc.name
        )


def create_entries_in_permission_rule_and_assign_perm_rule():
    create_perm_rule(
        "Custom-Address-Country-India",
        "Custom Address",
        {
            "Custom Country": "India",
        },
        [0, 1, 0, 0, 0, 0],  # can create
    )

    assign_perm_rule(
        "newuser@gmail.com",
        "Custom Address",
        "Custom-Address-Country-India",  # noqa: E501
    )

    create_perm_rule(
        "Custom-Address-Country-Pakistan",
        "Custom Address",
        {
            "Custom Country": "Pakistan",
        },
        [0, 1, 0, 0, 0, 0],  # can create
    )

    assign_perm_rule(
        "newuser@gmail.com",
        "Custom Address",
        "Custom-Address-Country-Pakistan",  # noqa: E501
    )


def create_perm_rule(
    docName, for_doctype, permission_rule_links, granular_perm
):  # noqa: E501
    perm_rule_links = []
    for link_doctype, link_name in permission_rule_links.items():
        perm_rule = {
            "link_doctype": link_doctype,
            "link_name": link_name,
            "parentfield": "permission_rule_links",
            "parenttype": "Permission Rule",
            "doctype": "Permission Rule Link",
        }
        perm_rule_links.append(perm_rule)

    payload = {
        "permission_rule_name": docName,
        "for_doctype": for_doctype,
        "doctype": "Permission Rule",
        "granular_permission_check": 1,
        "granular_permission_select": 1,
        "granular_permission_read": 1,
        "granular_permission_write": granular_perm[0],
        "granular_permission_create": granular_perm[1],
        "granular_permission_delete": granular_perm[2],
        "granular_permission_submit": granular_perm[3],
        "granular_permission_cancel": granular_perm[4],
        "granular_permission_amend": granular_perm[5],
        "permission_rule_links": perm_rule_links,
    }
    new_doc = frappe.get_doc(payload)
    new_doc.insert()
    frappe.db.commit()
    tear_down_data["Permission Rule"].append(docName)


def assign_perm_rule(user, for_doctype, permission_rule_name):
    perm_rule_doc = frappe.get_doc(
        {
            "user": user,
            "for_doctype": for_doctype,
            "doctype": "User Permission Rule",
            "permission_rules": [
                {
                    "permission_rule": permission_rule_name,
                }
            ],
        }
    )
    perm_rule_doc.insert()
    frappe.db.commit()
    tear_down_data["User Permission Rule"].append(perm_rule_doc.name)


def create_user(name, email):
    user_doc = frappe.get_doc(
        {
            "doctype": "User",
            "first_name": name,
            "email": email,
            "roles": [{"role": "System Manager"}],
        }
    )
    user_doc.insert()
    if user_doc.first_name != "Anonymous":
        # Do not delete the Dummy User
        tear_down_data["User"].append(user_doc.email)


def create_access_control_doc(
    doc_name=None,
    for_doctype=None,
    module=None,
    enable_user_permission=0,
    unified_application_name=None,
    perm_rule=[],
    user_perm=[],
):
    has_perm_rule = [{"permission_rule": rule} for rule in perm_rule]

    user_permission = []
    for perm in user_perm:
        perm_dict = {
            "allow": perm["allow"],
            "for_value": perm["for_value"],
            "is_default": perm["is_default"],
            "apply_to_all_doctypes": perm["apply_to_all_doctypes"],
        }

        if not perm["apply_to_all_doctypes"]:
            perm_dict["applicable_for"] = for_doctype

        if "hide_descendants" in perm and perm["hide_descendants"]:
            perm_dict["hide_descendants"] = perm["hide_descendants"]

        user_permission.append(perm_dict)

    access_control_doc = frappe.get_doc(
        {
            "doctype": "Access Control",
            "user_access_control_name": doc_name,
            "for_doctype": for_doctype,
            "module": module,
            "unified_application_name": unified_application_name,
            "enable_user_permission": enable_user_permission,
            "roles": [
                {
                    "role": "Dashboard Manager",
                },
                {
                    "role": "Prepared Report User",
                },
            ],
            "has_permission_rule": has_perm_rule,
            "user_permission": user_permission,
        }
    )

    access_control_doc.insert()
    frappe.db.commit()
    tear_down_data["Access Control"].append(access_control_doc.name)


def create_user_access_control_doc(
    self, access_control=[], module=None, throwError=False
):
    user_permission_doc = []
    access_control_list = []
    user_perm_rule_list = 0
    for acc_ctrl in access_control:
        acc_ctrl_doc = frappe.get_doc("Access Control", acc_ctrl)
        access_control_list.append({"access_control": acc_ctrl})
        if module is not None and acc_ctrl_doc.enable_user_permission == 1:
            if acc_ctrl_doc.has_permission_rule:
                user_perm_rule_list += 1

            if acc_ctrl_doc.user_permission:
                for user_perm in acc_ctrl_doc.user_permission:
                    perm_doc = {
                        "allow": user_perm.allow,
                        "for_value": user_perm.for_value,
                        "is_default": user_perm.is_default,
                        "apply_to_all_doctypes": user_perm.apply_to_all_doctypes,  # noqa: E501
                    }
                    if user_perm.apply_to_all_doctypes == 0:
                        perm_doc["applicable_for"] = user_perm.applicable_for

                    if (
                        hasattr(user_perm, "hide_descendants")
                        and user_perm.hide_descendants
                    ):
                        perm_doc[
                            "hide_descendants"
                        ] = user_perm.hide_descendants  # noqa: E501

                    user_permission_doc.append(perm_doc)

    doc_dict = {
        "doctype": "User Access Control",
        "user": "newuser@gmail.com",
        "access_controls": access_control_list,
    }

    # Add the module field if it's not None
    if module is not None:
        doc_dict["module"] = module

    user_access_control_doc = frappe.get_doc(doc_dict)

    user_access_control_doc.insert()
    frappe.db.commit()
    tear_down_data["User Access Control"].append(user_access_control_doc.name)

    if throwError:
        try:
            user_access_control_doc.submit()
            self.assertFalse(
                True, "It's able to create duplicate User Permission."
            )  # noqa: E501
        except Exception:
            self.assertTrue(True, "")
    else:
        user_access_control_doc.submit()

    user_access_control_doc.cancel()

    if module:
        # Retrieve "User Permission" doc if (enable_user_permission == 1)
        for perm_doc in user_permission_doc:
            filters = {
                "user": user_access_control_doc.user,
                "allow": perm_doc["allow"],
                "for_value": perm_doc["for_value"],
                "is_default": perm_doc["is_default"],
                "apply_to_all_doctypes": perm_doc["apply_to_all_doctypes"],
            }
            if "applicable_for" in perm_doc:
                filters["applicable_for"] = perm_doc["applicable_for"]

            if "hide_descendants" in perm_doc and perm_doc["hide_descendants"]:
                filters["hide_descendants"] = perm_doc["hide_descendants"]

            get_last_user_permission_doc = frappe.get_all(
                "User Permission",
                filters=filters,
                fields=["name"],
                order_by="creation desc",
                limit=1,
            )

            if (
                get_last_user_permission_doc
                and get_last_user_permission_doc[0].name
                not in tear_down_data["User Permission"]
            ):
                tear_down_data["User Permission"].append(
                    get_last_user_permission_doc[0].name
                )

        # Retrieve the last N 'User Permission Rule' documents
        if user_perm_rule_list > 0:
            user_permission_rule_docs = frappe.get_all(
                "User Permission Rule",
                filters={"user": user_access_control_doc.user},
                fields=["name"],
                order_by="creation desc",
                limit=user_perm_rule_list,
            )
            if user_permission_rule_docs:
                for doc in user_permission_rule_docs:
                    tear_down_data["User Permission Rule"].append(doc.name)


class TestCompositeKey(unittest.TestCase):
    frappe.set_user("Administrator")
    exists = frappe.db.exists("User", "anonymous@gmail.com")
    if not exists:
        # Create a Dummy User with System Manager rights
        # if not present already and forget it
        create_user("Anonymous", "anonymous@gmail.com")

    def setUp(self):
        set_up_doctype()
        create_entries_in_country_doctype()
        create_entries_in_address_doctype()
        create_entries_in_unified_application_access_doctype()
        create_user("New User", "newuser@gmail.com")
        create_entries_in_permission_rule_and_assign_perm_rule()

    def tearDown(self):
        # DB Cleaning goes here....
        frappe.set_user("Administrator")

        # Remove all other doctypes
        for key, array in tear_down_data.items():
            for element in array:
                frappe.delete_doc(key, element)

    def test_access_control_enabled_permission_rule(self):
        create_access_control_doc(
            doc_name="Custom Test-01",
            for_doctype="Custom Address",
            module="Frappe Utils",
            enable_user_permission=1,
            perm_rule=[
                "Custom-Address-Country-Pakistan",
            ],
            user_perm=[
                {
                    "allow": "Custom Address",
                    "for_value": "Canberra",
                    "is_default": 0,
                    "apply_to_all_doctypes": 1,
                },
                {
                    "allow": "Custom Country",
                    "for_value": "Australia",
                    "is_default": 0,
                    "apply_to_all_doctypes": 0,
                },
            ],
        )

        create_user_access_control_doc(
            self, access_control=["Custom Test-01"], module="Frappe Utils"
        )

    def test_access_control_disabled_permission_rule(self):
        create_access_control_doc(
            doc_name="Custom Test-02",
            enable_user_permission=0,
        )

        create_user_access_control_doc(
            self, access_control=["Custom Test-02"], module="Frappe Utils"
        )

    def test_access_control_unified_application_access(self):
        create_access_control_doc(
            doc_name="Custom Test-03",
            unified_application_name="Custom Amazon",
            enable_user_permission=0,
        )

        create_user_access_control_doc(self, access_control=["Custom Test-03"])

        frappe.delete_doc(
            "User Unified Application Access", "newuser@gmail.com"
        )  # noqa: E501
        frappe.db.commit()

    def test_access_control_conflicting_permission_rule(self):
        create_access_control_doc(
            doc_name="Custom Test-04",
            for_doctype="Custom Address",
            module="Frappe Utils",
            enable_user_permission=1,
            perm_rule=[
                "Custom-Address-Country-Pakistan",
                "Custom-Address-Country-India",
            ],
            user_perm=[
                {
                    "allow": "Custom Address",
                    "for_value": "Canberra",
                    "is_default": 0,
                    "apply_to_all_doctypes": 1,
                },
                {
                    "allow": "Custom Country",
                    "for_value": "Australia",
                    "is_default": 0,
                    "apply_to_all_doctypes": 0,
                },
            ],
        )

        create_access_control_doc(
            doc_name="Custom Test-05",
            for_doctype="Custom Address",
            module="Frappe Utils",
            enable_user_permission=1,
            perm_rule=["Custom-Address-Country-India"],
            user_perm=[
                {
                    "allow": "Custom Address",
                    "for_value": "Delhi",
                    "is_default": 0,
                    "apply_to_all_doctypes": 1,
                },
            ],
        )

        create_user_access_control_doc(
            self,
            access_control=["Custom Test-04", "Custom Test-05"],
            module="Frappe Utils",
        )

    def test_access_control_conflicting_user_permission(self):
        create_access_control_doc(
            doc_name="Custom Test-06",
            for_doctype="Custom Address",
            module="Frappe Utils",
            enable_user_permission=1,
            perm_rule=["Custom-Address-Country-Pakistan"],
            user_perm=[
                {
                    "allow": "Custom Address",
                    "for_value": "Islamabad",
                    "is_default": 0,
                    "apply_to_all_doctypes": 1,
                },
            ],
        )

        create_access_control_doc(
            doc_name="Custom Test-07",
            for_doctype="Custom Address",
            module="Frappe Utils",
            enable_user_permission=1,
            perm_rule=["Custom-Address-Country-India"],
            user_perm=[
                {
                    "allow": "Custom Address",
                    "for_value": "Islamabad",
                    "is_default": 0,
                    "apply_to_all_doctypes": 1,
                },
            ],
        )

        create_user_access_control_doc(
            self,
            access_control=["Custom Test-06", "Custom Test-07"],
            module="Frappe Utils",
            throwError=True,
        )
