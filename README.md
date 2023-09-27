## Frappe Utils

utility tools and more around frappe framework

## Table of Contents

- [Paginated Child Tables](#paginated-child-tables)
- [Granular Permissions](#granular-permissions)
- [Frappe Permission Parser](#frappe_perm_parser)
- [Single App Migration](#single-app-migration)

## Paginated Child Tables

For listing `Email Group` linked to a `Newsletter` **castlecraft** you can query it as belows

**_API_**

```
https://<YOUR_FRAPPE_SITE>/api/method/frappe_utils.common.crud.get_paginated_list?
    doctype=Newsletter Email Group
    fields=["*"]
    filters=[
        [
            "parent","=","castlecraft"
        ]
    ]
    limit_start=0
    limit_page_length=5
```

**_CURL_**

```
curl 'https://<YOUR_FRAPPE_SITE>/api/method/frappe_utils.common.crud.get_paginated_list?doctype=Newsletter%20Email%20Group&fields=%5B%22*%22%5D&filters=%5B%5B%22parent%22%2C%22%3D%22%2C%22castlecraft%22%5D%5D&limit_start=0&limit_page_length=1'
```

All filters used in [frappe listing API](https://frappeframework.com/docs/user/en/api/rest) can be used here.

## Granular Permissions

For having single document based granular control over linked doctypes **Granular Permissions** can be used, functionality is directly appended to frappe **User Permissions**

check [Granular Permissions Example](https://gitlab.com/castlecraft/frappe_utils/-/issues/9) for details.

## frappe_perm_parser

For cases where a custom query is created and permissions need to be validated use `has_valid_perms` function to validate doctype access.

```py
    has_valid_perms(
        qb,                             # Query builder or pure SQL query
        exclude=[],                     # Doctype names that should be bypass validation
        user=None,                      # Specify user or session user will be used
        ptype="read",                   # Permission type (Default = "read")
        raise_exception=False           # Throws frappe.permission error with standard message if true
        append_query_validations=True   # Appends query validation for field level and global permissions
    )
```

### Examples

- Frappe Query Builder

```py
import frappe
from frappe_utils.frappe_perm_parser.frappe_perm_parser import has_valid_perms

WebPageView = frappe.qb.DocType("Note")

builder = frappe.qb.from_(WebPageView).select("*")

builder = has_valid_perms(builder) # Throws frappe permission error or returns query with appended filters.

return builder.run()
```

- Frappe DB SQL

```py
import frappe
from frappe_utils.frappe_perm_parser.frappe_perm_parser import has_valid_perms

query = f"""
    SELECT `path`,
            COUNT(*) as count,
            COUNT(CASE WHEN CAST(`is_unique` as Integer) = 1 THEN 1 END) as unique_count
    FROM `tabWeb Page View`
    WHERE `creation` BETWEEN {some_date} AND {some_later_date}
    """

query = has_valid_perms(query) # Throws frappe permission error or returns true.

return frappe.db.sql(query)
```

## Single App Migration

```shell
bench --site {site} migrate-app {app}
```

Note:

- replace `{site}` and `{app}` with appropriate values.
- `{app}/__init__.py` should have a flag `is_set_to_migrate` for app to be migrated.

## License

This repository has been released under the [MIT License](LICENSE).
