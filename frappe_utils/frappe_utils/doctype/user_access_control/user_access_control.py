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
