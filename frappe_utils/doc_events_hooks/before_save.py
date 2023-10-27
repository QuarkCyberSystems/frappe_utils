from frappe_utils.common.decorators import exclude_doc_event_hooks
from frappe_utils.doc_naming.check_doc_naming import check_doc_naming_series

from frappe_utils.composite_key.generate_composite_key import (  # noqa: 501 isort:skip
    generate_composite_key,
)


@exclude_doc_event_hooks()
def before_save(self, method=None):
    if method is None:
        return True

    generate_composite_key(self)


@exclude_doc_event_hooks()
def before_save_doctype(self, method=None):
    if method is None:
        return True

    autoname = self.get("autoname")
    if not autoname:
        return True

    check_doc_naming_series(self)
