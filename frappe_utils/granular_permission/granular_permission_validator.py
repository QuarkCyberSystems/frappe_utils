from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_sql_helper import (  # noqa: 501 isort: skip
    get_linked_fields_and_doctypes_hash,
)

import frappe


def validate_perms(doc, ptype="read"):
    permission_rules = get_permission_rules(doc)

    # return if no Permission Rule created
    if not len(permission_rules):
        return True

    link_fields = get_linked_fields_and_doctypes_hash(doc)

    # temp fix
    # remove self doctype if doc is submittable
    # will need to ignore this in case of amend
    if link_fields.get(doc.doctype) and ptype != "amend":
        link_fields.pop(doc.doctype)

    hashmap = get_perm_rule_hash_map(permission_rules)

    for doctype, field in link_fields.items():
        # need to improve for amend
        if ptype == "amend":
            validate_perms(doc, "create")
            return
        else:
            if (doctype, doc.get(field)) not in hashmap.get(ptype, set()):
                frappe.throw(
                    (
                        "Requesting user has no granular <b>{}</b> permission for Doctype <b>{}</b>."  # noqa: 501
                    ).format(ptype, doc.doctype)
                )


def get_perm_rule_hash_map(permission_rules):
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
        # get all Permission Rule Link child table config
        # linked in Permission Rule DocType
        rules = frappe.get_all(
            "Permission Rule Link",
            filters=[["parent", "in", permission_rule.name]],
            fields=["link_doctype", "link_name"],
        )

        for rule in rules:
            if permission_rule.granular_permission_select:
                hash_map["select"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            if permission_rule.granular_permission_read:
                hash_map["read"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            if permission_rule.granular_permission_write:
                hash_map["write"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            if permission_rule.granular_permission_create:
                hash_map["create"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            if permission_rule.granular_permission_delete:
                hash_map["delete"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            if permission_rule.granular_permission_submit:
                hash_map["submit"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            if permission_rule.granular_permission_cancel:
                hash_map["cancel"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

            # need to be fixed
            if permission_rule.granular_permission_amend:
                hash_map["amend"].add(
                    (rule["link_doctype"], rule["link_name"])
                )  # noqa: 501

    return hash_map


def get_permission_rules(doc):
    # get all User Permission Rule names
    # based on session user and current doctype
    user_permission_rules = frappe.get_list(
        "User Permission Rule",
        filters=[
            ["user", "=", frappe.session.user],
            ["for_doctype", "=", doc.doctype],
        ],  # noqa: 501
        pluck="name",
    )

    # get User Permission Rule Link child table
    # linked to User Permission Rule
    user_permission_rule_links = frappe.get_all(
        "User Permission Rule Link",
        filters=[["parent", "in", user_permission_rules]],
        pluck="permission_rule",
    )

    # get all granular permissions config from User Permission
    # linked in User Permission Rule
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
