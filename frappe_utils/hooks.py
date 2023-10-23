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
        "before_validate": "frappe_utils.doc_events_hooks.before_validate.before_validate",  # noqa: E501
        "on_trash": "frappe_utils.doc_events_hooks.on_trash.on_trash",  # noqa: E501
        "on_cancel": "frappe_utils.doc_events_hooks.on_cancel.on_cancel",  # noqa: E501
        "before_save": "frappe_utils.doc_events_hooks.before_save.before_save",
    },
    "User Permission": {
        "before_validate": "frappe_utils.overrides.user_permission.user_permission.before_validate"  # noqa: 501
    },
}


doctype_js = {
    "User Permission": "overrides/user_permission/user_permission.js",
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
                    "User Permission-custom_has_permission_rule",
                ],
            ]
        ],
    }
]
