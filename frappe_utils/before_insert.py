import frappe

from frappe_utils.common.pre_hook_validate import should_skip_hook


def before_insert(self, method=None):
    if should_skip_hook():
        return True

    generate_composite_key(self)


def generate_composite_key(self):
    if self.doctype != "Composite Key" and frappe.db.exists(
        "Composite Key", self.doctype
    ):
        doc = frappe.get_cached_doc("Composite Key", self.doctype)

        # Create composite key with empty values for missing fields
        composite_key_value = doc.key_separator.join(
            str(self.get(row.field_name)) if self.get(row.field_name) else ""
            for row in doc.composite_fields
        )

        # Trim trailing separator if present
        if composite_key_value.endswith(doc.key_separator):
            composite_key_value = composite_key_value[
                : -len(doc.key_separator)
            ]  # noqa: 501
        setattr(self, doc.composite_key_field, composite_key_value)
