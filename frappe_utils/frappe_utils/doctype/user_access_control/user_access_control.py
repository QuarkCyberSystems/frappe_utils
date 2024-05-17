# Copyright (c) 2024, Prafful Suthar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.naming import getseries


class UserAccessControl(Document):
    def autoname(self):
        prefix = self.get("module").strip()
        self.name = f"{prefix}-{getseries(prefix, 4)}"

    def before_insert(self):
        if not self.module:
            return

        if frappe.db.exists(
            "User Access Control",
            {
                "module": self.get("module"),
                "docstatus": 0,
            },
        ):
            frappe.throw(
                f"Draft of '{self.get('module')}' already exist"
                ", Please submit the existing one or use the same "
                "one to edit."
            )

    def on_submit(self):
        if self.access_controls:
            for user in self.access_controls:
                access_control_doc = frappe.get_doc(
                    "Access Control", user.access_control
                )

                # Roles
                roles = [role.role for role in access_control_doc.roles]
                user_doc = frappe.get_doc("User", self.user)
                existing_roles = {
                    user_role.role for user_role in user_doc.roles
                }  # noqa: E501

                for role in roles:
                    if role not in existing_roles:
                        user_doc.append("roles", {"role": role})

                user_doc.save(ignore_permissions=True)

                # Permission Rule
                perm_rule = [
                    perm.permission_rule
                    for perm in access_control_doc.has_permission_rule
                ]
                for perm in perm_rule:
                    perm_rule_doc = frappe.get_doc("Permission Rule", perm)
                    user_perm_rule_doc = frappe.new_doc(
                        "User Permission Rule"
                    )  # noqa: E501

                    user_perm_rule_doc.user = self.user
                    user_perm_rule_doc.for_doctype = (
                        perm_rule_doc.for_doctype
                    )  # noqa: E501
                    user_perm_rule_doc.append(
                        "permission_rules", {"permission_rule": perm}
                    )

                    user_perm_rule_doc.insert()

                # User Permission
                user_perm_doc = frappe.new_doc("User Permission")
                user_perm_doc.user = self.user
                user_perm_doc.allow = access_control_doc.for_doctype
                user_perm_doc.for_value = access_control_doc.for_value
                user_perm_doc.is_default = access_control_doc.is_default
                user_perm_doc.apply_to_all_doctypes = (
                    access_control_doc.apply_to_all_doctypes
                )

                if access_control_doc.applicable_for:
                    user_perm_doc.applicable_for = (
                        access_control_doc.applicable_for
                    )  # noqa: E501

                user_perm_doc.insert()
