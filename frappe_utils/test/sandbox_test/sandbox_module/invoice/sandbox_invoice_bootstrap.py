
import frappe

from frappe_utils.test.helper.tear_down_helper import append_tear_down_doc
from frappe_utils.test.sandbox.customer.sandbox_customer_bootstrap import \
    bootstrap_customer
from frappe_utils.test.sandbox.customer.sandbox_customer_bootstrap import \
    state as customer_state

state = {"bootstrap": False, "example_names": []}


def __bootstrap_dependant():
    bootstrap_customer()


def bootstrap_invoice():
    if state["bootstrap"]:
        print("[bootstrap_customer] Customers already bootstrapped.")  # noqa: T001, 501
        return

    __bootstrap_dependant()

    # Customer doctype
    invoice_doctype = frappe.get_doc(
        {
            "doctype": "DocType",
            "module": "Frappe Utils",
            "naming_rule": "Expression",
            "autoname": "format:{first_name}",
            "fields": [
                {
                    "fieldname": "first_name",
                    "label": "First Name",
                    "fieldtype": "Data",
                    "reqd": 1,
                },
                {
                    "fieldname": "last_name",
                    "label": "Last Name",
                    "fieldtype": "Data",
                },
                {
                    "fieldname": "age",
                    "label": "Age",
                    "fieldtype": "Int",
                },
                {
                    "default": "Male",
                    "fieldname": "gender",
                    "label": "Gender",
                    "fieldtype": "Select",
                    "options": "Male\nFemale\nOther",
                },
                {
                    "fieldname": "customer",
                    "label": "Customer",
                    "fieldtype": "Link",
                    "options": "Custom Customer",
                },
                {
                    "fieldname": "composite_key",
                    "fieldtype": "Data",
                    "label": "Composite Key",
                    "read_only": 1,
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

    append_tear_down_doc("Doctype", invoice_doctype.name)
    state["bootstrap"] = True


def spin_examples():
    examples = [
        {
            "doctype": "Custom Customer",
            "first_name": "John",
            "last_name": "Doe",
            "customer": customer_state["example_names"][0],
            "age": 25,
            "gender": "Male",
        },
        {
            "doctype": "Custom Customer",
            "first_name": "Hilary",
            "last_name": "Clinton",
            "customer": customer_state["example_names"][1],
            "age": 42,
            "gender": "Female",
        },
        {
            "doctype": "Custom Customer",
            "first_name": "Donald",
            "last_name": "Trump",
            "customer": customer_state["example_names"][2],
            "age": 55,
            "gender": "Male",
        },
    ]

    for doc in examples:
        new_doc = frappe.get_doc(doc)
        new_doc.insert()
        append_tear_down_doc("Custom Invoice", new_doc.name)
        state["example_names"].append(new_doc.name)
