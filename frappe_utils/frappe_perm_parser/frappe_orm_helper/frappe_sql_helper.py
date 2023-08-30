import frappe
from frappe.database.query import Permission

# returns list of doctypes from provided pure query


def get_doctype_from_query(query=None):
    table_names = Permission.get_tables_from_query(query.get_sql())

    # returns outer join for doctypes from query and excluded ones.
    return get_linked_doctypes(table_names)


# Returns set of doctype names from provided list of table names


def get_linked_doctypes(table_names=[]):
    doctype_names = set()

    for table_name in table_names:
        meta = frappe.get_meta(table_name)
        if meta:
            doctype_names.add(meta.name)

        # We may need a throw depending on cases where a
        # invalid input was provided or we encounter an edge case

        # else:
        #       handle something..
    return doctype_names
