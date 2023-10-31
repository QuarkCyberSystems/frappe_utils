from frappe_utils.common.decorators import exclude_doc_event_hooks
from frappe_utils.doc_events_hooks.before_validate import validate_perms

from frappe_utils.granular_permission.granular_permission_policy import (  # noqa: 501 isort:skip
    validate_cancel as validate_granular_permission_cancel,
)


@exclude_doc_event_hooks()
def on_cancel(doc, method=None):

    if method is None:
        return True

    # validate_granular_permission_cancel(doc)
    validate_perms(doc, "cancel")
