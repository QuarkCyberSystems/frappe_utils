from frappe_utils.common.pre_hook_validate import should_skip_hook

from frappe_utils.granular_permission.granular_permission_policy import (  # noqa: 501 isort:skip
    validate_trash,
)


def on_trash(doc, method=None):
    if should_skip_hook():
        return True

    if method is None:
        return True

    validate_trash(doc)
