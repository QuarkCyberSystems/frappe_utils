from frappe_utils.common.decorators import exclude_doc_event_hooks

from frappe_utils.granular_permission.granular_permission_policy import (  # noqa: 501 isort:skip
    validate_trash as validate_granular_permission_on_trash,
)


@exclude_doc_event_hooks()
def on_trash(doc, method=None):

    if method is None:
        return True

    validate_granular_permission_on_trash(doc)
