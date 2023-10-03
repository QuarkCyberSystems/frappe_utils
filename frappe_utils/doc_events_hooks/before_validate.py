from frappe_utils.common.decorators import exclude_doc_event_hooks

from frappe_utils.granular_permission.granular_permission_policy import (  # noqa: 501 isort:skip
    validate,
)


@exclude_doc_event_hooks()
def before_validate(doc, method=None):

    if method is None:
        return True

    validate(doc)
