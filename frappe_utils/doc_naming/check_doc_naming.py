import frappe
from frappe import _
from frappe.core.doctype.document_naming_settings.document_naming_settings import DocumentNamingSettings
from frappe.model.naming import NamingSeries

def check_doc_naming_series(doc):
    document_naming_settings : DocumentNamingSettings = frappe.get_doc("Document Naming Settings")
    
    prefixes = document_naming_settings.get_transactions_and_prefixes().get('prefixes')
    print("prefixes: ", prefixes, "autoname: ", doc.get('autoname'))

    naming_series = NamingSeries(doc.autoname).get_prefix()
    print("naming_series: ", naming_series)

    if naming_series in prefixes:
        frappe.throw(_("Naming series already exist"))
    