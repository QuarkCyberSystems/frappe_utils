import frappe
from sql_metadata import Parser

# returns list of doctypes from provided pure query
def get_doctype_from_builder(query="", exclude=[]):
    # Parses sql query and provides respective metadata
    # https://github.com/macbre/sql-metadata

    tableNames = Parser(query).tables
    doctypes = set()

    for tab_name in tableNames:
        # fetch doctype meta for respectable table
        meta = frappe.get_meta(tab_name)
        doctypes.add(meta.name)

    # returns outer join for doctypes from query and excluded ones.
    return [x for x in doctypes if x not in exclude]

# Returns set of doctype names from provided list of table names
def get_linked_doctypes(table_names = []):
    doctype_names = set()

    for table_name in table_names:
        meta = frappe.get_meta(table_name)
        if meta:
            doctype_names.add(meta.name)

        # We may need a throw depending on cases where a invalid input was provided or we encounter an edge case
        # else:
        #       handle something..
    return doctype_names
