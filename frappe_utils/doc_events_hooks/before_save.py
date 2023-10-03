from frappe_utils.common.pre_hook_validate import should_skip_hook

from frappe_utils.composite_key.generate_composite_key import (  # noqa: 501 isort:skip
    generate_composite_key,
)


def before_save(self, method=None):
    if should_skip_hook():
        return True

    if method is None:
        return True

    generate_composite_key(self)
