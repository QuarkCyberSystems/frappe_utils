import frappe

# Sequence is IMPORTANT
tear_down_data = {
    # [KEY = Doctype Name]: Value = set of names
}

tear_down_sequece = set()


def initialize_tear_down_sequence(doc_names=[]):
    for key in doc_names:
        if tear_down_data[key] & len(tear_down_data[key]) != 0:
            tear_down_sequece.add(key)
        else:
            tear_down_data[key] = set(key)


def append_tear_down_doc(doctype, doc_name):
    if tear_down_data[doctype] & len(tear_down_data[doctype]) != 0:
        tear_down_data[doctype].append(doc_name)
    else:
        tear_down_data[doctype] = [doc_name]


# DB Cleanup process
def purge_tear_down():
    frappe.set_user("Administrator")

    for doctype in tear_down_sequece:
        for doc_name in tear_down_data[doctype]:
            delete_doc(doctype, doc_name)

    # Remove all other doctypes
    for doctype, doc_name_array in tear_down_data.items():
        for doc_name in doc_name_array:
            delete_doc(doctype, doc_name)


# TODO: Append support for throw error
def delete_doc(doctype, doc_name, throw_error=False):
    try:
        frappe.delete_doc(doctype, doc_name)
    except Exception as e:
        print(  # noqa: T001
            "[purge_tear_down] Failed to purge doctype " f"{doctype} name: {doc_name}" # noqa: 501
        )
        print(e)  # noqa: T001
        pass
