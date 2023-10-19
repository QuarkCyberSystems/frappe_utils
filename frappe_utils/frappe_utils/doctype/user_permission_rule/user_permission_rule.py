# Copyright (c) 2023, Prafful Suthar and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class UserPermissionRule(Document):
    def before_save(self):
        create_user_permissions_on_link_addition(self)

    def on_update(self):
        delete_user_permissions_on_link_removal(self)

    def after_delete(self):
        delete_all_linked_user_permissions(self)


def create_user_permissions_on_link_addition(self):
    for rule in self.permission_rules:
        perm_rule = frappe.get_cached_doc(
            "Permission Rule", rule.permission_rule
        )  # noqa: 501

        for perm_rule_links in perm_rule.permission_rule_links:
            user_perm = get_user_permission_values(self, perm_rule_links)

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


def delete_user_permissions_on_link_removal(self):
    before_save_doc = self.get_doc_before_save()

    # return if new doc
    if not before_save_doc:
        return

    # get latest permission rules from child
    new_perm_rules = [
        new_rule.permission_rule for new_rule in self.permission_rules
    ]  # noqa: 501

    # filter out old permission rules
    deleted_links = [
        old_rule.permission_rule
        for old_rule in before_save_doc.permission_rules
        if old_rule.permission_rule not in new_perm_rules
    ]

    for permission_rule_name in deleted_links:
        perm_rule = frappe.get_cached_doc(
            "Permission Rule", permission_rule_name
        )  # noqa: 501

        # delete removed permission rules from reference table
        # and save doc again
        for perm_rule_links in perm_rule.permission_rule_links:
            user_perm = get_user_permission_values(self, perm_rule_links)
            user_perm_exists = frappe.db.exists(user_perm)
            row = next(
                (
                    link
                    for link in self.links
                    if link.link_name == user_perm_exists  # noqa: 501
                ),
                None,
            )
            self.remove(row)

        # fix child table index
        for index, row in enumerate(self.links):
            row.idx = index

        self.save()
        self.reload()

        # delete removed permission rules from User Permission doctype
        for perm_rule_links in perm_rule.permission_rule_links:
            user_perm = get_user_permission_values(self, perm_rule_links)
            user_perm_exists = frappe.db.exists(user_perm)
            if user_perm_exists:
                delete_user_permission(user_perm_exists)


def get_user_permission_values(self, permission_rule):
    return {
        "doctype": "User Permission",
        "user": self.user,
        "allow": permission_rule.link_doctype,
        "for_value": permission_rule.link_name,
        "apply_to_all_doctypes": False,
        "applicable_for": self.for_doctype,
    }


def delete_all_linked_user_permissions(self):
    for perm in self.links:
        delete_user_permission(perm.link_name)


def delete_user_permission(user_permission_name):
    try:
        frappe.delete_doc("User Permission", user_permission_name)
    except frappe.LinkExistsError:
        # hide error popup from frontend
        # removes Link error from message log
        frappe.clear_last_message()
        pass
