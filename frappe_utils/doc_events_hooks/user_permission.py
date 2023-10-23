import frappe


def before_validate(self, method=None):

    if self.is_new():
        return

    if self.custom_has_permission_rule:
        frappe.throw("Doc with linked Permission Rule cannot be updated")
