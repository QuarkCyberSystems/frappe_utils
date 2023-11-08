import frappe

from frappe_utils.test_helper.util_testing_helper import UtilTestingHelper

state = {"bootstrap": False, "example_names": []}

def __bootstrap_dependant():
    pass


def bootstrap_customer():

    if state["bootstrap"]:
        print("[bootstrap_customer] Customers already bootstrapped.")  # noqa: T001, 501
        return
    
    # Customer doctype
    __bootstrap_dependant()

    customer_doctype = frappe.get_doc(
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

    customer_doctype.name = "Custom Customer"
    customer_doctype.insert()

    UtilTestingHelper().append_tear_down_doc("Doctype", customer_doctype.name)
    state["bootstrap"] = True


def spin_examples():
    examples = [
        {
            "doctype": "Custom Customer",
            "name1": frappe.mock("first_name"),
        },
        {
            "doctype": "Custom Customer",
            "name1": frappe.mock("first_name"),
          
        },
        {
            "doctype": "Custom Customer",
            "name1": frappe.mock("first_name"),
        },
    ]

    for doc in examples:
        new_doc = frappe.get_doc(doc)
        new_doc.insert()
        UtilTestingHelper().append_tear_down_doc("Custom Customer", new_doc.name)
        state["example_names"].append(new_doc.name)
