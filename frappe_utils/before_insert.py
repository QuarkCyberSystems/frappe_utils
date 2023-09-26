import frappe


def before_insert(self, method=None):
    generate_composite_key(self)


def generate_composite_key(self):
    if self.doctype != "Composite Key" and frappe.db.exists(
        "Composite Key", self.doctype
    ):
        doc = frappe.get_cached_doc("Composite Key", self.doctype)
        composite_key_value = doc.key_separator.join(
            str(self.get(row.field_name)) for row in doc.composite_fields
        )
        setattr(self, doc.composite_key_field, composite_key_value)
