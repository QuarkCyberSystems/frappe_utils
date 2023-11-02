import frappe

from frappe_utils.test.helper.tear_down_helper import append_tear_down_doc

state = {"bootstrap": False, "example_names": []}


def __bootstrap_dependant():
    bootstrap_customer()


def bootstrap_customer():
    # Customer doctype
    __bootstrap_dependant

    customer_doctype = frappe.get_doc(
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

    customer_doctype.name = "Custom Customer"
    customer_doctype.insert()

    append_tear_down_doc("Doctype", customer_doctype.name)
    state["bootstrap"] = True


def spin_examples():
    examples = [
        {
            "doctype": "Custom Customer",
            "first_name": "John",
            "last_name": "Doe",
            "age": 25,
            "gender": "Male",
        },
        {
            "doctype": "Custom Customer",
            "first_name": "Hilary",
            "last_name": "Clinton",
            "age": 42,
            "gender": "Female",
        },
        {
            "doctype": "Custom Customer",
            "first_name": "Donald",
            "last_name": "Trump",
            "age": 55,
            "gender": "Male",
        },
    ]

    for doc in examples:
        new_doc = frappe.get_doc(doc)
        new_doc.insert()
        append_tear_down_doc("Custom Customer", new_doc.name)
        state["example_names"].append(new_doc.name)
