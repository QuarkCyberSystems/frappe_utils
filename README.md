## Frappe Utils

Utility tools and more around frappe framework

# Getting Started

To get started, you will need install frappe_utils just like any other frappe app.

```sh
# Fetch frappe utils
bench get-app https://gitlab.com/castlecraft/frappe_utils --branch main

# Install to your site
bench --site YOUR_SITE install-app frappe_utils

# Install dependencies
bench setup requirements frappe_utils

# Update schema and patches
bench --site YOUR_SITE migrate
```

## Table of Contents

- [Paginated Child Tables](docs/paginated-child-tables.md)
- [Granular Permissions](docs/granular-permissions.md)
- [Frappe Permission Parser](docs/frappe-perm-parser.md)
- [Single App Migration](docs/single-app-migration.md)
- [Sync Masters](docs/sync-masters.md)
- [Custom Auth Provider (SSO)](docs/custom-auth-provider.md)
- [Composite Key](docs/composite-key.md)

## License

This repository has been released under the [MIT License](LICENSE).
