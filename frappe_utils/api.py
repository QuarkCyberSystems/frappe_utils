import frappe
from frappe.model.db_query import DatabaseQuery, check_parent_permission

from frappe_utils.auth import get_decoded_base64_object
from frappe_utils.override import CustomDatabaseQuery


@frappe.whitelist()
def custom_resource_list(
    doctype,
    fields=None,
    filters=None,
    order_by=None,
    limit_start=None,
    limit_page_length=20,
    parent=None,
    debug=False,
    as_dict=True,
    or_filters=None,
    overwrite_options="e30=",
    *args,
    **kwargs,
):
    if frappe.is_table(doctype):
        check_parent_permission(parent, doctype)

    kwargs = frappe._dict(
        doctype=doctype,
        parent_doctype=parent,
        fields=fields,
        filters=filters,
        or_filters=or_filters,
        order_by=order_by,
        limit_start=limit_start,
        limit_page_length=limit_page_length,
        debug=debug,
        as_list=not as_dict,
    )

    del kwargs["doctype"]

    options = get_decoded_base64_object(
        overwrite_options,
        "Failed to decode 'overwrite_options' please ensure"
        " you have provided stringified base64 encoded options",
    )

    if options:
        return CustomDatabaseQuery(
            doctype=doctype, overwrite_options=options  # noqa: E501
        ).execute(*args, **kwargs)
    else:
        return DatabaseQuery(doctype).execute(*args, **kwargs)
