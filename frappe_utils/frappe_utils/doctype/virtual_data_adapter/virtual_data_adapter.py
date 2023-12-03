# Copyright (c) 2023, Prafful Suthar and contributors
# For license information, please see license.txt

import json
from pathlib import Path

import frappe
from frappe import _
from frappe.model.document import Document

CONFIG_FILE_PATH = "/config/virtual_data_adapters.json"


class VirtualDataAdapter(Document):
    @staticmethod
    def get_json_file_data():
        adapters_file = frappe.utils.get_bench_path() + CONFIG_FILE_PATH

        data = []

        if Path(adapters_file).is_file():
            with open(adapters_file) as json_data:
                data = json.load(json_data)

        return data

    @property
    def uri(self):
        data = VirtualDataAdapter.get_json_file_data()
        entry = next((item for item in data if item["name"] == self.name), {})
        return entry.get("uri")

    @property
    def password(self):
        data = VirtualDataAdapter.get_json_file_data()
        entry = next((item for item in data if item["name"] == self.name), {})
        return entry.get("password")

    def db_insert(self, *args, **kwargs):
        frappe.throw(_("Insert Not Allowed"))

    def load_from_db(self):
        data = VirtualDataAdapter.get_json_file_data()
        entry = next((item for item in data if item["name"] == self.name), {})
        super(Document, self).__init__(entry)

    def db_update(self):
        frappe.throw(_("Update Not Allowed"))

    @staticmethod
    def get_list(args):
        return VirtualDataAdapter.get_json_file_data()

    @staticmethod
    def get_count(args):
        return len(VirtualDataAdapter.get_json_file_data())

    @staticmethod
    def get_stats(args):
        return {}
