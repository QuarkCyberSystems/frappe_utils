## Frappe Utils

utility tools and more around frappe framework

## Table of Contents

- [Frappe Permission Parser](##frappe_perm_parser)

## frappe_perm_parser

For cases where a custom query is created and permissions need to be validated use `has_valid_perms` function to validate doctype access.

```py
    has_valid_perms(
        qb,                     # Query builder or pure SQL query
        exclude=[],             # Doctype names that should be bypass validation
        user=None,              # Specify user or session user will be used
        ptype="read",           # Permission type (Default = "read")
        raise_exception=False   # Throws frappe.permission error with standard message if true
    )
```

### Examples

- Frappe Query Builder

```py
import frappe
from frappe.query_builder.functions import Count
from frappe_utils.frappe_perm_parser.frappe_perm_parser import has_valid_perms

WebPageView = frappe.qb.DocType("Web Page View")
count_all = Count('*').as_("count")

builder = frappe.qb.from_(WebPageView).select(WebPageView.path, count_all)

has_valid_perms(builder) # Throws frappe permission error or returns true.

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

has_valid_perms(query) # Throws frappe permission error or returns true.

return frappe.db.sql(query)
```

## License

This repository has been released under the [MIT License](LICENSE).
