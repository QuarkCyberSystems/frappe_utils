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

## License

This repository has been released under the [MIT License](LICENSE).
