
import frappe
from frappe import _
from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_sql_helper import get_doctype_from_query
from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_query_builder_helper import get_doctype_from_builder
from pypika.dialects import MySQLQueryBuilder

# """
# """
"""
    Validates frappe permissions for provided query builder query
	Returns True if the user has permission `ptype` for refremced tables in query.	

	:param qb: Query builder instance or pure SQL query.
	:param exclude: Doctype names that should bypass validation.
	:param user: [optional] Check for given user. Default: current user.
	:param ptype: Permission type (`read`, `write`, `create`, `submit`, `cancel`, `amend`). Default: `read`.
	:param raise_exception: Raises `frappe.PermissionError` if user isn't permitted and `throw` is truthy
"""
def has_valid_perms(
    qb=None,
    exclude=[],
    user=None,
    ptype="read",
    raise_exception=False
):
    has_permissions = False
    doctypes = []

    if isinstance(qb, MySQLQueryBuilder):
        doctypes = get_doctype_from_builder(qb)
    elif isinstance(qb, str):
        doctypes = get_doctype_from_query(qb)
    else:
        frappe.throw(
            _("Invalid query, please provide either a builder query or pure SQL as string."))

    if len(doctypes) == 0:
        frappe.throw(
            _("Invalid query, no table reference detected."))

    # Remove excluded ones with Outer join.
    doctypes = [x for x in doctypes if x not in exclude]

    # Itterate over provided doctypes and check if session user has permissions
    for doc in doctypes:

        # following function will make sure to validate child table permissions as well.
        has_permissions = frappe.has_permission(
            doctype=doc,
            user=user,
            ptype=ptype,
            throw=raise_exception
        )

        if not has_permissions:
            break

    return has_permissions

# """
#     Append required filters for query builder as per provided custom permisisons on doctype
# 
#     WIP: Following is under testing for edge cases and needs few more checkmarks before its available to consumed 
# 
# """


def append_query_filters(qb=None):

    return True
