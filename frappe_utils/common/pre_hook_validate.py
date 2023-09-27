import frappe


def should_skip():
    if frappe.flags.in_migrate:
        return True
