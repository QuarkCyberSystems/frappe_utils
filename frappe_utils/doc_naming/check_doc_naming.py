import frappe
from frappe import _
from frappe.core.doctype.document_naming_settings.document_naming_settings import DocumentNamingSettings
from frappe.model.naming import NamingSeries
from frappe.model.naming import _format_autoname

def check_doc_naming_series(doc):
    autoname = doc.get("autoname")
    if not autoname:
        return

    if "#" in autoname:
        document_naming_settings : DocumentNamingSettings = frappe.get_doc("Document Naming Settings")
        prefixes = document_naming_settings.get_transactions_and_prefixes().get('prefixes')
        print("prefixes: ", prefixes, "autoname: ", doc.get('autoname'))


        if autoname.lower().startswith("field:"):
            return True


        if autoname.lower().startswith("eval:"):
            return True

        # if autoname.lower() not in ("prompt", "hash"):
        #     return True

        if autoname.lower().startswith("naming_series:"):
            return True

        if autoname.lower().startswith("format:"):
            print("====================================================================================")
            first_colon_index = autoname.find(":")
            autoname_value = autoname[first_colon_index + 1 :]
            name = _format_autoname(autoname, doc)
            print("name: ", name)











            # autoname_value = autoname_value.replace('{', '.').replace('}', '')
            # print("autoname_value: ", autoname_value)

            # naming_series = NamingSeries(autoname_value).get_prefix()
            # print("naming_series: ", naming_series)
















            # if naming_series in prefixes:
            #     frappe.throw(_("Naming series already exist"))




















    # naming_series = NamingSeries(doc.autoname).get_prefix()
    # print("naming_series: ", naming_series)
