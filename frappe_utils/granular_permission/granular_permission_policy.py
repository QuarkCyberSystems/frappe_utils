from frappe_utils.granular_permission.granular_permission_validator import (  # noqa: 501 isort:skip
    GranularPermissionValidator,
)
import frappe

from frappe_utils.common.pre_hook_validate import should_skip_hook

# Validate with granular permission from `User Permission`
# based on hook action.
# Note: Following hook is called `before_validate` for all docs


def validate(doc, method=None):
    if should_skip_hook():
        return True

    if method is None:
        return True

    try:
        validator = GranularPermissionValidator(doc)

        if not validator.has_custom_granular_permission():
            return True

        # Check the operation and append the ptype accordingly.
        # hook method args should have something
        if doc.is_new():
            # New doc
            return (
                validate_amend(validator)
                if doc.get("amended_from")
                else validator.validate_granular_perms("create")
            )
        elif doc.docstatus == 0:
            # Existing document is being updated
            return validator.validate_granular_perms("write")
        elif doc.docstatus == 1:
            # Existing document is being submitted
            return validator.validate_granular_perms("submit")
    except frappe.PermissionError as e:
        raise e
    except Exception:
        frappe.log_error(
            title="Custom Granular Permission", message=frappe.get_traceback()
        )

    return True


def validate_amend(validator: GranularPermissionValidator):
    return validator.validate_granular_perms(
        "create"
    ) and validator.validate_granular_perms("amend")


def on_trash(doc, method=None):
    if should_skip_hook():
        return True

    if method is None:
        return True

    validator = GranularPermissionValidator(doc)

    if not validator.has_custom_granular_permission():
        return True

    # Existing document is being deleted
    return validator.validate_granular_perms("delete")


def on_cancel(doc, method=None):
    if should_skip_hook():
        return True

    if method is None:
        return True

    validator = GranularPermissionValidator(doc)

    if not validator.has_custom_granular_permission():
        return True

    # Existing document is being canceled
    return validator.validate_granular_perms("cancel")
