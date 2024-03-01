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
        "autoname": ["frappe_utils.doc_events_hooks.autoname.autoname"],
        # will run after any DocType record is inserted into database
        "before_validate": "frappe_utils.doc_events_hooks.before_validate.before_validate",  # noqa: E501
        "on_trash": [
            "frappe_utils.doc_events_hooks.on_trash.on_trash",
            "frappe_utils.workflow.custom.process_workflow_actions",
        ],  # noqa: E501
        "on_cancel": [
            "frappe_utils.doc_events_hooks.on_cancel.on_cancel",
            "frappe_utils.workflow.custom.process_workflow_actions",
        ],
        "before_save": "frappe_utils.doc_events_hooks.before_save.before_save",
        "on_update": [
            "frappe_utils.workflow.custom.process_workflow_actions",
        ],
        "on_update_after_submit": "frappe_utils.workflow.custom.process_workflow_actions",  # noqa: 501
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

scheduler_events = {
    "cron": {
        "0 */6 * * *": ["frappe_utils.jobs.oauth_bearer.clear_expiry_token"],
        "0 */3 * * *": [
            "frappe_utils.jobs.redis_session_cache.clear_expired_sessions_as_batch"  # noqa: E501
        ],
    }
}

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
                    "Workflow-custom_send_granular_email_alert",
                ],
            ]
        ],
    }
]
