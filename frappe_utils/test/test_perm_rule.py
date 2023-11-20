import frappe
from frappe.exceptions import ValidationError

from frappe_utils.test_helper.testing_base import FrappeTestingBase
from frappe_utils.test_helper.util_testing_helper import UtilTestingHelper

from frappe_utils.test.sandbox_test.customer.sandbox_customer_bootstrap import (  # noqa: E501 #isort: skip
    bootstrap_customer,
)  # noqa: E501

from frappe_utils.test.sandbox_test.invoice.sandbox_invoice_bootstrap import (  # noqa: E501 #isort: skip
    bootstrap_invoice,
)  # noqa: E501

helper = UtilTestingHelper()

number_of_doc = 3


def set_up_doctype():
    bootstrap_invoice()
    bootstrap_customer()

    # Location doctype
    location_doctype = frappe.get_doc(
        {
            "doctype": "DocType",
            "module": "Frappe Utils",
            "naming_rule": "Expression",
            "autoname": "format:{name1}",
            "fields": [
                {
                    "fieldname": "name1",
                    "label": "Name",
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
    location_doctype.name = "Custom Location"
    location_doctype.insert()
    helper.append_tear_down_doc("DocType", location_doctype.name)

    # Warehouse doctype
    warehouse_doctype = frappe.get_doc(
        {
            "doctype": "DocType",
            "module": "Frappe Utils",
            "naming_rule": "Expression",
            "autoname": "format:{name1}",
            "fields": [
                {
                    "fieldname": "name1",
                    "label": "Name",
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
    warehouse_doctype.name = "Custom Warehouse"
    warehouse_doctype.insert()
    helper.append_tear_down_doc("DocType", warehouse_doctype.name)

    invoice_doctype = frappe.get_doc("DocType", "Custom Invoice")

    # appending new fields in invoice doctype
    fields_to_add = [
        {
            "fieldname": "warehouse",
            "label": "Warehouse",
            "fieldtype": "Link",
            "options": "Custom Warehouse",
        },
        {
            "fieldname": "location",
            "label": "Location",
            "fieldtype": "Link",
            "options": "Custom Location",
        },
    ]

    for fields in fields_to_add:
        invoice_doctype.append("fields", fields)

    invoice_doctype.save()


def create_entries_in_custom_doctypes(custom_doctype):
    for i in range(number_of_doc):
        new_doc = frappe.get_doc(
            {
                "doctype": f"Custom {custom_doctype}",
                "name1": f"{custom_doctype} {i+1}",
            }
        )
        new_doc.insert()
        helper.append_tear_down_doc("Custom " + custom_doctype, new_doc.name)


def create_entries_in_invoice():
    invoice_doc = frappe.get_doc(
        {
            "doctype": "Custom Invoice",
            "name1": "invoice 1",
            "customer": "customer 1",
            "warehouse": "warehouse 1",
            "location": "location 1",
        }
    )
    invoice_doc.insert()
    helper.append_tear_down_doc("Custom Invoice", invoice_doc.name)

    invoice_doc = frappe.get_doc(
        {
            "doctype": "Custom Invoice",
            "name1": "invoice 2",
            "customer": "customer 1",
            "warehouse": "warehouse 1",
            "location": "location 2",
        }
    )
    invoice_doc.insert()
    helper.append_tear_down_doc("Custom Invoice", invoice_doc.name)

    invoice_doc = frappe.get_doc(
        {
            "doctype": "Custom Invoice",
            "name1": "invoice 3",
            "customer": "customer 1",
            "warehouse": "warehouse 1",
            "location": "location 3",
        }
    )
    invoice_doc.insert()
    helper.append_tear_down_doc("Custom Invoice", invoice_doc.name)


def create_perm_rule(name, for_doctype, perm_rule_links, granular_perm):
    payload = {
        "permission_rule_name": name,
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
        "permission_rule_links": [
            {
                "link_doctype": "Custom Customer",
                "link_name": perm_rule_links[0],
                "parentfield": "permission_rule_links",
                "parenttype": "Permission Rule",
                "doctype": "Permission Rule Link",
            },
            {
                "link_doctype": "Custom Warehouse",
                "link_name": perm_rule_links[1],
                "parentfield": "permission_rule_links",
                "parenttype": "Permission Rule",
                "doctype": "Permission Rule Link",
            },
            {
                "link_doctype": "Custom Location",
                "link_name": perm_rule_links[2],
                "parentfield": "permission_rule_links",
                "parenttype": "Permission Rule",
                "doctype": "Permission Rule Link",
            },
        ],
    }
    new_doc = frappe.get_doc(payload)
    new_doc.insert()
    frappe.db.commit()
    helper.append_tear_down_doc("Permission Rule", new_doc.name)


def assign_perm_rule(user, for_doctype, permission_rule_name):
    new_doc = frappe.get_doc(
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
    new_doc.insert()
    frappe.db.commit()
    helper.append_tear_down_doc("User Permission Rule", new_doc.name)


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
        helper.append_tear_down_doc("User", user_doc.email)


class TestPermissionRule(FrappeTestingBase):
    def setUp(self):
        set_up_doctype()
        create_entries_in_custom_doctypes("Customer")
        create_entries_in_custom_doctypes("Warehouse")
        create_entries_in_custom_doctypes("Location")
        create_entries_in_invoice()
        create_user("New User", "newuser@gmail.com")

    def test_perm_rule_read(self):
        # Create permission rules and assign to user
        create_perm_rule(
            "invoice rule 01",
            "Custom Invoice",
            ["customer 1", "warehouse 1", "location 1"],
            [0, 0, 0, 0, 0, 0],
        )
        assign_perm_rule(
            "newuser@gmail.com", "Custom Invoice", "invoice rule 01"  # noqa: E501
        )

        create_perm_rule(
            "invoice rule 02",
            "Custom Invoice",
            ["customer 1", "warehouse 1", "location 2"],
            [0, 0, 0, 0, 0, 0],
        )
        assign_perm_rule(
            "newuser@gmail.com", "Custom Invoice", "invoice rule 02"  # noqa: E501
        )

        frappe.set_user(helper.get_sample_doc_names("User")[0])

        # Get the list of invoice that user can see
        invoice_from_get_list = frappe.get_list("Custom Invoice")

        expected_invoice = [{"name": "invoice 1"}, {"name": "invoice 2"}]

        self.assertCountEqual(
            expected_invoice,
            invoice_from_get_list,
            f"\n expected invoice should be {expected_invoice} but user can see {invoice_from_get_list}",  # noqa: E501
        )

    def test_perm_rule_write(self):
        # Create perm rules and assign to user
        create_perm_rule(
            "invoice rule 01",
            "Custom Invoice",
            ["customer 1", "warehouse 1", "location 1"],
            [0, 0, 0, 0, 0, 0],  # can read
        )
        assign_perm_rule(
            "newuser@gmail.com", "Custom Invoice", "invoice rule 01"  # noqa: E501
        )

        create_perm_rule(
            "invoice rule 02",
            "Custom Invoice",
            ["customer 1", "warehouse 1", "location 2"],
            [1, 0, 0, 0, 0, 0],  # can read & write
        )
        assign_perm_rule(
            "newuser@gmail.com", "Custom Invoice", "invoice rule 02"  # noqa: E501
        )

        frappe.set_user(helper.get_sample_doc_names("User")[0])

        invoice1_doc = frappe.get_doc("Custom Invoice", "invoice 1")
        invoice2_doc = frappe.get_doc("Custom Invoice", "invoice 2")

        try:
            invoice2_doc.name1 = "invoice 002"
            invoice2_doc.save()
            frappe.db.commit()
            self.assertTrue(True, "")

        except ValidationError:
            self.assertFalse(
                True,
                "Unable to edit record when 'write' permission is granted.",
            )

        else:
            try:
                invoice1_doc.name1 = "invoice 001"
                invoice1_doc.save()
                frappe.db.commit()
                self.assertFalse(
                    True,
                    "It is able to edit record when 'write' permission is not granted.",  # noqa: E501
                )

            except Exception:
                self.assertTrue(True, "")

    def test_perm_rule_delete(self):
        # Create perm rules and assign to user
        create_perm_rule(
            "invoice rule 01",
            "Custom Invoice",
            ["customer 1", "warehouse 1", "location 1"],
            [0, 0, 0, 0, 0, 0],  # can read
        )
        assign_perm_rule(
            "newuser@gmail.com", "Custom Invoice", "invoice rule 01"  # noqa: E501
        )

        create_perm_rule(
            "invoice rule 02",
            "Custom Invoice",
            ["customer 1", "warehouse 1", "location 2"],
            [0, 0, 1, 0, 0, 0],  # can read & delete
        )
        assign_perm_rule(
            "newuser@gmail.com", "Custom Invoice", "invoice rule 02"  # noqa: E501
        )

        frappe.set_user(helper.get_sample_doc_names("User")[0])

        try:
            frappe.delete_doc("Custom Invoice", "invoice 2")
            frappe.db.commit()
            self.assertTrue(True, "")

        except ValidationError:
            self.assertFalse(
                True,
                "unable to delete record when 'delete' permission is granted.",  # noqa: E501
            )

        else:
            try:
                frappe.delete_doc("Custom Invoice", "invoice 1")
                frappe.db.commit()
                self.assertFalse(
                    True,
                    "It is able to delete record when 'delete' permission is not granted.",  # noqa: E501
                )

            except Exception:
                self.assertTrue(True, "")
