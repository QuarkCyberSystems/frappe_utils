from frappe.database.query import Permission
from frappe.database.utils import get_doctype_name


def get_doctype_from_builder(query):
    doctype_names = set()
    table_names = Permission.get_tables_from_query(query.get_sql())

    for table_name in table_names:
        doctype_name = get_doctype_name(table_name)
        if doctype_name:
            doctype_names.add(doctype_name)

        # We may need a throw depending on cases where a
        # invalid input was provided or we encounter an edge case
        # else:
        #       handle edge-case..
    return doctype_names


# Returns set of all tables referenced in query builder


def extract_tables(query):
    tables = set()

    if isinstance(query, list):
        for item in query:
            tables.update(extract_tables(item))
    elif isinstance(query, dict):
        for key, value in query.items():
            if key == "table":
                tables.add(value)
            elif isinstance(value, (dict, list)):
                tables.update(extract_tables(value))

    return tables


# Appends a custom condition to frappe query builder for each table referenced
# TODO: Needs more update around conditions WIP


def add_custom_condition(query, table_names=None, condition={}):
    if table_names is None:
        table_names = set()

    if isinstance(query, list):
        for item in query:
            add_custom_condition(item, table_names)
    elif isinstance(query, dict):
        for key, value in query.items():
            if key == "table":
                table_name = value
                if table_name not in table_names:
                    query["and"] = query.get("and", [])
                    query["and"].append(
                        {f"{table_name}.{condition.key}": condition.value}
                    )
                    table_names.add(table_name)
            elif isinstance(value, (dict, list)):
                add_custom_condition(value, table_names)
