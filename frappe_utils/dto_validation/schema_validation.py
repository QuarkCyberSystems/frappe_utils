import json
import os

import frappe
from jsonschema import Draft202012Validator


def validate(instance, schema):
    validator = Draft202012Validator(schema)
    validation_errors = []

    for error in validator.iter_errors(instance):
        validation_errors.append(error.message)

    return validation_errors


def get_schema(constants_path):
    with open(constants_path) as constants_file:
        constants = constants_file.read()
        return json.loads(constants)


def validate_schema(
    api_name: str, payload_type: str, instance, raise_errors: bool = True
):
    api = api_name.split(".")
    if len(api) != 2:
        raise Exception("Invalid schema path")

    constants_path = os.path.join(
        frappe.get_app_path("jpp_fr_treasury"),
        "modules",
        "models",
        "request",
        f"{api[0]}.json",
    )

    if not os.path.exists(constants_path):
        raise Exception("Invalid schema file path")

    schema = get_schema(constants_path)
    inst = instance.get(payload_type)
    errors = validate(inst, schema.get(api[1]))
    if errors and raise_errors:
        frappe.response["schema_errors"] = errors
        raise Exception("Payload validation failed")
    else:
        return {"success": False if errors else True, "errors": errors}
