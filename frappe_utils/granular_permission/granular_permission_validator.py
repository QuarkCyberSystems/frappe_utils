import frappe
from frappe import _

from frappe_utils.common.common_user_permission import get_user_permissions

from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_sql_helper import (  # noqa: E501 isort: skip
    get_linked_fields_and_doctypes_hash,
)
from frappe_utils.granular_permission.granular_permission_case import (  # noqa: E501 isort: skip
    GranularPermissionCase,
)


class GranularPermissionValidator:
    def __init__(self, doc):
        self.doc = doc
        self.custom_granular_permissions = get_user_permissions(
            frappe.session.user
        )  # noqa: 501

    def has_custom_granular_permission(self):
        return (
            True
            if len(self.custom_granular_permissions.items()) != 0
            else False  # noqa: E501
        )

    def validate_granular_perms(self, ptype="read"):
        links = get_linked_fields_and_doctypes_hash(self.doc)

        for key, value in links.items():
            if self.has_ptype_permission(key, value, ptype):
                pass
            else:
                frappe.throw(
                    _(
                        "Requesting user has no granular {0} permission for Doctype {1}."  # noqa: E501
                    ).format(ptype, key),
                    frappe.PermissionError,
                )  # noqa: E501

    def get_linked_field_doctype_hash(self, doc):
        return get_linked_fields_and_doctypes_hash(doc)

    def has_ptype_permission(
        self, linked_doctype_name, linked_doctype_field, ptype
    ):  # noqa: E501
        perm = self.custom_granular_permissions.get(linked_doctype_name)
        is_valid = False

        if not perm:
            return True

        for value in perm:
            if self.doc.get(linked_doctype_field) == value.get("doc"):
                if value.get("custom_granular_permission_check") == 0:
                    is_valid = True

                else:
                    is_valid = GranularPermissionCase().has_ptype(
                        ptype=ptype, doc=value
                    )  # noqa: 501

            if is_valid:
                return is_valid

        return is_valid
