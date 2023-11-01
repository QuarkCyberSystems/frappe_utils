from frappe_utils.granular_permission.granular_permission_validator import (  # noqa: 501 isort:skip
    validate_perms,
)

# Validate with granular permission from `Permission Rule`
# based on hook action.


# Note: This hook is called `before_validate` for all docs
def validate(doc):
    if doc.is_new():
        ptype = "amend" if doc.get("amended_from") else "create"
    elif doc.docstatus == 0:
        ptype = "write"
    elif doc.docstatus == 1:
        ptype = "submit"
    else:
        ptype = "read"

    validate_perms(doc, ptype)


# Note: This hook is called `on_trash` for all docs
def validate_trash(doc):
    validate_perms(doc, "delete")


# Note: This hook is called `on_cancel` for all docs
def validate_cancel(doc):
    validate_perms(doc, "cancel")
