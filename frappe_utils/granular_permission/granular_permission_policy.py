# Validate with granular permission from `User Permission`
# based on hook action.

# Note: Following hook is called `before_validate` for all

import frappe

from frappe_utils.common.common_user_permission import get_user_permissions

from frappe_utils.granular_permission.granular_permission_validator import (  # noqa: 501 isort:skip
    GranularPermissionValidator,
)


def validate(self, doc, method=None):
    # Check `get_user_permissions_as_hash` from frappe_sql_helper if
    #        it serves any purpose, It provides a bifercated hash of
    #        what access a user has.
    #        Ideally user permissions from frappe itself should be fine

    user_permissions = get_user_permissions(frappe.session.user)

    validator = GranularPermissionValidator(user_permissions[self.doctype])

    if not validator.has_custom_granular_permission():
        return True

    # Check the operation and append the ptype accordingly.
    # hook method args should have something
    validator.validate_granular_perms(doc, "create")

    return True
