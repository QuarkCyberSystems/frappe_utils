from frappe_utils.granular_permission.granular_permission_validator import (  # noqa: 501 isort:skip
    GranularPermissionValidator,
)

# Validate with granular permission from `User Permission`
# based on hook action.
# Note: Following hook is called `before_validate` for all docs


def validate(doc, method=None):
    if method is None:
        return True

    validator = GranularPermissionValidator(doc)

    if not validator.has_custom_granular_permission():
        return True

    # Check the operation and append the ptype accordingly.
    # hook method args should have something
    if doc.is_new():
        # New doc
        return validator.validate_granular_perms("create")
    elif doc.docstatus == 0:
        # Existing document is being updated
        return validator.validate_granular_perms("write")
    elif doc.docstatus == 1:
        # Existing document is being submitted
        return validator.validate_granular_perms("submit")
    elif doc.docstatus == 2:
        # Existing document is being deleted
        return validator.validate_granular_perms("delete")

    return True
