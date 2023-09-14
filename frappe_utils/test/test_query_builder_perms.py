import unittest
import frappe
import frappe_utils

# List to store the records to be deleted
records_to_delete = {
    "Customer": [],
    "Warehouse": [],
    "Invoice": [],
}

# List to store the doctype to be delted
doctype_to_delete = []


def set_up_doctype():
    frappe.set_user("Administrator")
    # Customer doctype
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
    doctype_to_delete.append(customer_doctype.name)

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
    doctype_to_delete.append(warehouse_doctype.name)

    # Invoice doctype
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
                {
                    "fieldname": "warehouse",
                    "label": "Warehouse",
                    "fieldtype": "Link",
                    "options": "Custom Warehouse",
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
    doctype_to_delete.append(invoice_doctype.name)


def create_entries_in_custom_customer():
    frappe.set_user("Administrator")

    number_of_doc = 2
    for i in range(number_of_doc):
        customer_doc = frappe.get_doc(
            {
                "doctype": "Custom Customer",
                "name1": f"customer {i+1}",
            }
        )
        customer_doc.insert()
        records_to_delete["Customer"].append(customer_doc.name)


def create_entries_in_custom_warehouse():
    frappe.set_user("Administrator")

    number_of_doc = 2
    for i in range(number_of_doc):
        warehouse_doc = frappe.get_doc(
            {
                "doctype": "Custom Warehouse",
                "name1": f"warehouse {i+1}",
            }
        )
        warehouse_doc.insert()
        records_to_delete["Warehouse"].append(warehouse_doc.name)


def create_entries_in_custom_invoice():
    frappe.set_user("Administrator")

    number_of_doc = 2
    for i in range(number_of_doc):
        invoice_doc = frappe.get_doc(
            {
                "doctype": "Custom Invoice",
                "name1": f"invoice {i+1}",
                "customer": f"customer {i+1}",
                "warehouse": f"warehouse {i+1}",
            }
        )
        invoice_doc.insert()
        records_to_delete["Invoice"].append(invoice_doc.name)


class TestQueryBuilderPerms(unittest.TestCase):
    def setUp(self):
        set_up_doctype()
        create_entries_in_custom_customer()
        create_entries_in_custom_warehouse()
        create_entries_in_custom_invoice()
        # add user1 as our test user
        # add test data
        # Example
        #   add customer (cust-1, cust-2, cust-3)
        #   add warehouse (war-1, war-2, war-3)
        #   add invoice multiple invoices with combination of cust + warehouse

        # Add User Permissions for our use1
        # add perimssion he has access to cust1 for invoice
        # make a query builder (check readme or here - https://gitlab.com/castlecraft/frappe_utils#examples) # noqa: E501
        # run above query via `has_valid_perms` and make sure only correct
        # invoices are visible

        # similarly check for at least 3 cases
        pass

    def tearDown(self):
        # DB Cleaning goes here....
        frappe.set_user("Administrator")
        # Remove test records for `Custom Invoice` doctype
        for doc_name in records_to_delete["Invoice"]:
            frappe.delete_doc("Custom Invoice", doc_name)
        records_to_delete["Invoice"].clear()

        # Remove test records for `Custom Customer` doctype
        for doc_name in records_to_delete["Customer"]:
            frappe.delete_doc("Custom Customer", doc_name)
        records_to_delete["Customer"].clear()

        # Remove test records for `Custom Warehouse` doctype
        for doc_name in records_to_delete["Warehouse"]:
            frappe.delete_doc("Custom Warehouse", doc_name)
        records_to_delete["Warehouse"].clear()

        # Remove all doctype
        for doc_name in doctype_to_delete:
            frappe.delete_doc("DocType", doc_name)
        doctype_to_delete.clear()

    def test_single_doc_permission(self):
        pass

    def test_multi_doc_permissions(self):
        pass

    def test_query_builder_with_join(self):
        pass

    def test_query_builder_with_groups(self):
        pass
