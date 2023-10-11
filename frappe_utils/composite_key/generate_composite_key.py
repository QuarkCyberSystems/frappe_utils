import frappe


def generate_composite_key(self):
    if self.doctype != "Composite Key" and frappe.db.exists(
        "Composite Key", self.doctype
    ):
        doc = frappe.get_cached_doc("Composite Key", self.doctype)

        # Create composite key with empty values for missing fields
        composite_key_value = doc.key_separator.join(
            get_validated_composite_field(self, row)
            for row in doc.composite_fields  # noqa: E501
        )

        # Trim trailing separator if present
        if composite_key_value.endswith(doc.key_separator):
            composite_key_value = composite_key_value[
                : -len(doc.key_separator)
            ]  # noqa: 501
        setattr(self, doc.composite_key_field, composite_key_value)


def get_validated_composite_field(self, row):
    return (
        str(self.get(row.field_name))
        if (self.get(row.field_name))
        or (
            self.get(row.field_name) == 0
            or type(self.get(row.field_name)) == int  # noqa: E501
        )  # noqa: 501
        else ""
    )
