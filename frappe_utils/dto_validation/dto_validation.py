import frappe

from frappe_utils.dto_validation.common_function import extract_payload
from frappe_utils.dto_validation.schema_validation import validate_schema


@frappe.whitelist()
def dto_validation():
    payload = extract_payload()

    validate_schema(
        "bank_guarantee_draft.get_draft_details",
        "query",
        payload,
        True,
    )
