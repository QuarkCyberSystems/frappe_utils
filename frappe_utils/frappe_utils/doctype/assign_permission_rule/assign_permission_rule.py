# Copyright (c) 2023, Prafful Suthar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AssignPermissionRule(Document):
    def before_insert(self):
        create_user_permission(self)

    def after_delete(self):
        delete_user_permission(self)


def create_user_permission(self):
    for rule in self.permission_rules:
        perm_rule = frappe.get_cached_doc(
            "Permission Rule", rule.permission_rule
        )  # noqa: 501

        for perm_rule_links in perm_rule.permission_rule_links:
            user_perm = {
                "doctype": "User Permission",
                "user": self.user,
                "allow": perm_rule_links.link_doctype,
                "for_value": perm_rule_links.link_name,
                "apply_to_all_doctypes": False,
                "applicable_for": self.for_doctype,
            }

            user_perm_exists = frappe.db.exists(user_perm)
            if user_perm_exists:
                user_perm_doc = frappe.get_cached_doc(
                    "User Permission", user_perm_exists
                )
            else:
                user_perm_doc = frappe.get_doc(user_perm).insert(
                    ignore_permissions=True
                )

            # skip duplicate links
            if not any(
                link.link_name == user_perm_doc.name
                for link in self.links
                if self.links
            ):
                self.append(
                    "links",
                    {
                        "link_doctype": "User Permission",
                        "link_name": user_perm_doc.name,
                    },
                )


def delete_user_permission(self):
    for perm in self.links:
        try:
            frappe.delete_doc(perm.link_doctype, perm.link_name)
        except frappe.LinkExistsError:
            # hide error popup from frontend
            # removes Link error from message log
            frappe.clear_last_message()
            pass
