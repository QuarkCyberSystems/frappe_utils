class GranularPermissionCase:
    def has_ptype(self, doc, ptype="read"):

        return getattr(self, "ptype_" + ptype)(doc)

    def ptype_read(self, doc):
        return bool(doc.get("custom_granular_permission_read"))

    def ptype_write(self, doc):
        return bool(doc.get("custom_granular_permission_write"))

    def ptype_create(self, doc):
        return bool(doc.get("custom_granular_permission_create"))

    def ptype_delete(self, doc):
        return bool(doc.get("custom_granular_permission_delete"))

    def ptype_submit(self, doc):
        return bool(doc.get("custom_granular_permission_submit"))

    def ptype_cancel(self, doc):
        return bool(doc.get("custom_granular_permission_cancel"))

    def ptype_amend(self, doc):
        return bool(doc.get("custom_granular_permission_amend"))
