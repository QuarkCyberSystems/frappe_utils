import frappe
from frappe import _
from frappe.model.naming import NamingSeries

from frappe.core.doctype.document_naming_settings.document_naming_settings import (  # noqa: E501; isort: skip
    DocumentNamingSettings,  # noqa: E501; isort: skip
)


def check_doc_naming_series(doc):
    autoname = doc.get("autoname")
    if not autoname:
        return

    if "#" in autoname:
        document_naming_settings: DocumentNamingSettings = frappe.get_doc(
            "Document Naming Settings"
        )
        prefixes = (
            document_naming_settings.get_transactions_and_prefixes().get(  # noqa: E501
                "prefixes"
            )
        )

        if autoname.lower().startswith("field:"):
            return True

        if autoname.lower().startswith("eval:"):
            return True

        # if autoname.lower() not in ("prompt", "hash"):
        #     return True

        if autoname.lower().startswith("naming_series:"):
            return True

        if autoname.lower().startswith("format:"):
            first_colon_index = autoname.find(":")
            autoname_value = autoname[  # noqa: F841
                first_colon_index + 1 :  # noqa: E203
            ]  # noqa: E501;
            return True

        naming_series = NamingSeries(autoname).get_prefix()

        if naming_series in prefixes:
            frappe.throw(_("Naming series already exist"))
