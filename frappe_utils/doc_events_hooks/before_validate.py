import frappe

from frappe_utils.common.decorators import exclude_doc_event_hooks
from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_sql_helper import \
    get_linked_fields_and_doctypes_hash

from frappe_utils.granular_permission.granular_permission_policy import (  # noqa: 501 isort:skip
    validate as validate_granular_permission_acl,
)



@exclude_doc_event_hooks()
def before_validate(doc, method=None):

    if method is None:
        return True

    ptype = "read"
    if doc.is_new():
        if doc.get("amended_from"):
            ptype = "amend"
        else:
            ptype = "create"
    elif doc.docstatus == 0:
        ptype = "write"
    elif doc.docstatus == 1:
        ptype = "submit"

    validate_perms(doc, ptype)


def get_hash_map(permission_rules):
    hash_map = {
        "select": set(),
        "read": set(),
        "write": set(),
        "create": set(),
        "delete": set(),
        "submit": set(),
        "cancel": set(),
        "amend": set(),
    }

    for permission_rule in permission_rules:
        rules = frappe.get_all(
            "Permission Rule Link",
            filters=[["parent", "in", permission_rule.name]],
            fields=["link_doctype", "link_name"],
        )

        for rule in rules:
            if permission_rule.granular_permission_select:
                hash_map["select"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_read:
                hash_map["read"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_write:
                hash_map["write"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_create:
                hash_map["create"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_delete:
                hash_map["delete"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_submit:
                hash_map["submit"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_cancel:
                hash_map["cancel"].add((rule["link_doctype"], rule["link_name"]))
            if permission_rule.granular_permission_amend:
                hash_map["amend"].add((rule["link_doctype"], rule["link_name"]))
    return hash_map


def validate_perms(doc, ptype="read"):
    permission_rules = get_permission_rules(doc)

    if not len(permission_rules):
        return

    hashmap = get_hash_map(doc, permission_rules)

    link_fields = get_linked_fields_and_doctypes_hash(doc)

    # temp fix
    if ptype != "amend" and link_fields.get(doc.doctype):
        link_fields.pop(doc.doctype)

    for doctype, field in link_fields.items():
        if (doctype, doc.get(field)) not in hashmap.get(ptype, set()):
            frappe.throw(
                (
                    "Requesting user has no granular {} permission for Doctype {}."
                ).format(ptype, doc.doctype)
            )


def get_permission_rules(doc):
    user_permission_rules = frappe.get_list(
        "User Permission Rule",
        filters=[["user", "=", frappe.session.user], ["for_doctype", "=", doc.doctype]],
        pluck="name",
    )

    user_permission_rule_links = frappe.get_all(
        "User Permission Rule Link",
        filters=[["parent", "in", user_permission_rules]],
        pluck="permission_rule",
    )

    permission_rules = frappe.get_list(
        "Permission Rule",
        filters=[
            ["name", "in", user_permission_rule_links],
            ["granular_permission_check", "=", 1],
        ],
        fields=[
            "name",
            "granular_permission_check",
            "granular_permission_select",
            "granular_permission_read",
            "granular_permission_write",
            "granular_permission_create",
            "granular_permission_delete",
            "granular_permission_submit",
            "granular_permission_cancel",
            "granular_permission_amend",
        ],
    )

    return permission_rules
