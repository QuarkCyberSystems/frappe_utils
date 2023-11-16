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
        "before_validate": "frappe_utils.doc_events_hooks.user_permission.before_validate"  # noqa: 501
    },
    "File": {
        "after_insert": "frappe_utils.controller.file_upload_to_s3",
        "on_trash": "frappe_utils.controller.delete_from_cloud",
    },
}

doctype_js = {
    "User Permission": "public/js/user_permission.js",
}


override_email_send = "frappe_utils.smtp_relay.email_send"

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            [
                "name",
                "in",
                [
                    "User Permission-custom_has_permission_rule",
                    "Email Account-custom_is_smtp_relay",
                ],
            ]
        ],
    }
]
