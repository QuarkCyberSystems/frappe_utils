import frappe
from frappe.desk.reportview import get_count as get_filtered_count
from frappe.desk.reportview import get_form_params
from frappe.utils import deprecated


@frappe.whitelist()
@deprecated
def get_paginated_list():
    """
    DEPRECATED: Please use frappe_utils.api.custom_resource_list instead.
    """

    args = get_form_params()
    docs = frappe.get_list(**args)

    frappe.local.form_dict.pop("limit_page_length", None)

    return {
        "docs": docs,
        "length": get_filtered_count(),
    }
