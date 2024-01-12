import os
import secrets
import frappe
from frappe.modules.import_file import import_file_by_path


def deep_merge(a, b, path=[]):
    for key in b:
        if key in a:
            if isinstance(a[key], dict) and isinstance(b[key], dict):
                deep_merge(a[key], b[key], path + [str(key)])
            elif type(a[key]) is type(b[key]):
                a[key] = b[key]
            elif a[key] != b[key]:
                raise Exception("Conflict at " + ".".join(path + [str(key)]))
        else:
            a[key] = b[key]
    return a


def sync_json_to_schema(json):
    """
    - create a temp meta json file
    - provide it to frappe's import_file_by_path
    - remove meta json file once imported
    """

    temp_path = "/tmp/meta-{}.json".format(secrets.token_hex(3))

    with open(temp_path, "w") as outfile:
        outfile.write(frappe.as_json(json))

    is_imported = import_file_by_path(
        temp_path, data_import=True, force=True, reset_permissions=True
    )

    if is_imported:
        frappe.db.commit()

    os.remove(temp_path)
