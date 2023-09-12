import frappe

from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_sql_helper import (  # noqa: E501 isort: skip
    get_linked_fields_and_doctypes_hash,
)
from frappe_utils.granular_permission.granular_permission_case import (  # noqa: E501 isort: skip
    GranularPermissionCase,
)


class GranularPermissionValidator:
    def __init__(self, custom_granular_permissions):
        self.custom_granular_permissions = custom_granular_permissions

    def has_custom_granular_permission(self, doc):
        if not self.custom_granular_permissions.get(doc.doctype):
            return True

        for perm in self.custom_granular_permissions[doc.doctype]:
            if perm.custom_granular_permission_check:
                return True

        return False

    def validate_granular_perms(self, doc, ptype="read"):
        links = get_linked_fields_and_doctypes_hash(doc)

        for key, value in links.items():
            if self.has_ptype_permission(doc, key, value, ptype):
                pass
            else:
                frappe.throw(
                    ("User has no access for {} on {} -- {} !!!!").format(
                        ptype, key, value
                    )
                )  # noqa: E501

    def get_linked_field_doctype_hash(self, doc):
        return get_linked_fields_and_doctypes_hash(doc)

    def has_ptype_permission(
        self, doc, linked_doctype_name, linked_doctype_field, ptype
    ):
        perm = self.custom_granular_permissions.get(linked_doctype_name)
        is_valid = False

        if not perm:
            return True

        for value in perm:
            # Should also check
            # if doc.doctype == value.applicable_for
            # or
            # value.applicable_for == None
            if doc.get(linked_doctype_field) == value.get("doc"):
                is_valid = GranularPermissionCase().has_ptype(
                    ptype=ptype, doc=value
                )  # noqa: 501
                break

        return is_valid
