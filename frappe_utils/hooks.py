from . import __version__

app_name = "frappe_utils"
app_title = "Frappe Utils"
app_publisher = "Prafful Suthar"
app_description = "utility tools and more around frappe framework"
app_email = "prafful@castlecraft.in"
app_license = "MIT"
app_version = __version__

doc_events = {
    "*": {
        # will run after any DocType record is inserted into database
        "before_validate": "frappe_utils.granular_permission.granular_permission_policy.validate",  # noqa: E501
        "on_trash": "frappe_utils.granular_permission.granular_permission_policy.on_trash",  # noqa: E501
        "on_cancel": "frappe_utils.granular_permission.granular_permission_policy.on_cancel",  # noqa: E501
        "before_insert": "frappe_utils.before_insert.before_insert",
    },
}


doctype_js = {
    "User Permission": "public/js/user_permission.js",
}

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            [
                "name",
                "in",
                [
                    "User Permission-custom_section_break",
                    "User Permission-custom_granular_permission_check",
                    "User Permission-custom_granular_permission_select",
                    "User Permission-custom_granular_permission_read",
                    "User Permission-custom_granular_permission_write",
                    "User Permission-custom_granular_permission_create",
                    "User Permission-custom_granular_permission_delete",
                    "User Permission-custom_column_break",
                    "User Permission-custom_granular_permission_submit",
                    "User Permission-custom_granular_permission_cancel",
                    "User Permission-custom_granular_permission_amend",
                    "User Permission-custom_section_break_0",
                ],
            ]
        ],
    }
]
