import frappe

from frappe_utils.test_helper.util_testing_helper import UtilTestingHelper
from frappe_utils.test_helper.decorator import bootstrap_doctype, spin_examples  # type: ignore

__doctype = "Custom Customer"


def __bootstrap_dependant():
    pass


@bootstrap_doctype(__doctype)
def bootstrap_customer(create_example=True):
    # Customer doctype
    __bootstrap_dependant()
    __spin_examples() if create_example else True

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

    customer_doctype.name = __doctype
    customer_doctype.insert()

    UtilTestingHelper().append_tear_down_doc("Doctype", customer_doctype.name)


@spin_examples(__doctype)
def __spin_examples():
    return [
        {
            "doctype": __doctype,
            "name1": frappe.mock("first_name"),
        },
        {
            "doctype": __doctype,
            "name1": frappe.mock("first_name"),
        },
        {
            "doctype": __doctype,
            "name1": frappe.mock("first_name"),
        },
    ]
