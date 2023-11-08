
import frappe

from frappe_utils.test_helper.util_testing_helper import UtilTestingHelper

from frappe_utils.test.sandbox_test.customer.sandbox_customer_bootstrap import \
    bootstrap_customer

from frappe_utils.test.sandbox_test.customer.sandbox_customer_bootstrap import \
    state as customer_state



state = {"bootstrap": False, "example_names": []}


def __bootstrap_dependant():
    bootstrap_customer()


def bootstrap_invoice():
    if state["bootstrap"]:
        print("[bootstrap_invoice] Invoice already bootstrapped.")  # noqa: T001, 501
        return

    __bootstrap_dependant()

    # Customer doctype
    invoice_doctype = frappe.get_doc(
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
                {
                    "fieldname": "customer",
                    "label": "Customer",
                    "fieldtype": "Link",
                    "options": "Custom Customer",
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

    invoice_doctype.name = "Custom Invoice"
    invoice_doctype.insert()

    UtilTestingHelper().append_tear_down_doc("Doctype", invoice_doctype.name)
    state["bootstrap"] = True


def spin_examples():
    examples = [
        {
            "doctype": "Custom Invoice",
            "name1": frappe.get_mock("first_name"),
            "customer": customer_state.get("example_names")[0]

        },
        {
            "doctype": "Custom Customer",
            "name1": frappe.get_mock("first_name"),
            "customer": customer_state.get("example_names")[1]

        },
        {
            "doctype": "Custom Customer",
            "name1": frappe.get_mock("first_name"),
            "customer": customer_state.get("example_names")[2]

        },
    ]

    for doc in examples:
        new_doc = frappe.get_doc(doc)
        new_doc.insert()
        UtilTestingHelper().append_tear_down_doc("Custom Invoice", new_doc.name)
        state["example_names"].append(new_doc.name)
