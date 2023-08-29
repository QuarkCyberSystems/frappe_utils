import frappe

def get_doctype_from_query(query):
    doctype_names = set()
    table_names = extract_tables(query)

    for table_name in table_names:
        meta = frappe.get_meta(table_name)
        if meta:
            doctype_names.add(meta.name)

        # We may need a throw depending on cases where a invalid input was provided or we encounter an edge case
        # else:
        #       handle something..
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
def add_custom_condition(query, table_names=None, condition = {}):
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
                    query["and"].append({f"{table_name}.{condition.key}": condition.value})
                    table_names.add(table_name)
            elif isinstance(value, (dict, list)):
                add_custom_condition(value, table_names)


