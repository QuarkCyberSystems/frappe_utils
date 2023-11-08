import unittest

import frappe

from frappe_utils.test_helper.testing_base import TestingBase

from frappe_utils.test.sandbox_test.invoice.sandbox_invoice_bootstrap import \
    bootstrap_customer

from frappe_utils.test.sandbox_test.invoice.sandbox_invoice_bootstrap import \
    bootstrap_invoice

from frappe_utils.test.sandbox_test.customer.sandbox_customer_bootstrap import \
    state as invoice_state



class TestCompositeKey(TestingBase):
    def setUp(self):
        bootstrap_invoice()
        bootstrap_customer()

    def test_invoice_on_save(self):
        # Your Test Logic.
        invoice = frappe.get_doc("Custom Invoice", invoice_state.get("example_names")[0])

        customer_doc = frappe.get_doc("Custom Customer", invoice.get("customer"))

        self.assertIsNotNone(
            customer_doc, "Customer Doc not found {}".format(invoice.get("customer"))
        )

