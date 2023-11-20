import frappe

from frappe_utils.test_helper.testing_base import FrappeTestingBase
from frappe_utils.test_helper.util_testing_helper import UtilTestingHelper

from frappe_utils.test.sandbox_test.customer.sandbox_customer_bootstrap import (  # noqa: E501 #isort: skip
    bootstrap_customer,
)  # noqa: E501

helper = UtilTestingHelper()


def set_up_doctype():
    bootstrap_customer()

    customer_doctype = frappe.get_doc("DocType", "Custom Customer")

    # appending new fields in customer doctype
    fields_to_add = [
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
    ]

    for fields in fields_to_add:
        customer_doctype.append("fields", fields)

    customer_doctype.save()


def update_entries_in_customer():
    customer_list = frappe.get_list("Custom Customer")

    customer_doc = frappe.get_doc(
        "Custom Customer", customer_list[0].get("name")  # noqa: E501
    )

    customer_doc.last_name = frappe.mock("last_name")
    customer_doc.age = frappe.mock("random_digit")
    customer_doc.gender = "Male"
    customer_doc.save()
    frappe.db.commit()


def create_composite_key(doctype, key_seperator, key_field, composite_fields):
    new_doc = frappe.get_doc(
        {
            "doctype": "Composite Key",
            "for_doctype": doctype,
            "key_separator": key_seperator,
            "composite_key_field": key_field,
        }
    )
    new_doc.insert()
    frappe.db.commit()
    helper.append_tear_down_doc("Composite Key", new_doc.name)

    # For composite Field
    for index, field in enumerate(composite_fields):
        new_doc = frappe.get_doc(
            {
                "doctype": "Composite Key Field",
                "field_name": field,
                "idx": index,
                "parent": doctype,
                "parentfield": "Composite_fields",
                "parenttype": "Composite Key",
            }
        )
        new_doc.insert()
        frappe.db.commit()
        helper.append_tear_down_doc("Composite Key Field", new_doc.name)


class TestCompositeKey(FrappeTestingBase):
    def setUp(self):
        set_up_doctype()
        create_composite_key(
            "Custom Customer",
            "-",
            "composite_key",
            ["last_name", "name1", "age", "gender"],
        )
        update_entries_in_customer()

    def test_composite_key_on_save(self):
        customer_list = frappe.get_list("Custom Customer")
        customer_doc = frappe.get_doc(
            "Custom Customer", customer_list[0].get("name")  # noqa: E501
        )
        composite_key_doc = frappe.get_doc(
            "Composite Key", customer_doc.doctype  # noqa: E501
        )
        composite_key_value = customer_doc.composite_key

        # Hard coding composite key value for testing
        composite_key_fields = []
        key_seperator = composite_key_doc.key_separator

        for row in composite_key_doc.composite_fields:
            composite_key_fields.append(
                str(customer_doc.get(row.field_name))
            )  # noqa: E501

        value = key_seperator.join(composite_key_fields)

        # Comparing composite key values
        self.assertEqual(
            composite_key_value, value, f"composite key should be '{value}'"
        )
