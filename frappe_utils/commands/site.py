import json
import os
import sys

import click
import frappe
from frappe import get_module
from frappe.api.v1 import get_request_form_data
from frappe.commands import pass_context
from frappe.core.doctype.language.language import sync_languages
from frappe.core.doctype.scheduled_job_type.scheduled_job_type import sync_jobs
from frappe.deferred_insert import save_to_db as flush_deferred_inserts
from frappe.exceptions import SiteNotSpecifiedError
from frappe.modules.import_file import import_file_by_path


@click.command("migrate-app")
@click.argument("apps", nargs=-1)
@click.option(
    "--skip-failing",
    is_flag=True,
    help="Skip patches that fail to run",
)
@click.option(
    "--skip-search-index",
    is_flag=True,
    help="Skip search indexing for web documents",
)
@click.option(
    "--force",
    is_flag=True,
    help="Force migration even if is_set_to_migrate unset",
)
@pass_context
def migrate_app(
    context,
    apps,
    skip_failing=False,
    skip_search_index=False,
    force=False,
):
    "Run migrate for single app"
    from frappe_utils.migrate import PartialSiteMigration

    for site in context.sites:
        if site:
            frappe.init(site=site)
            frappe.connect()

            # Run once per site
            sync_jobs()
            sync_languages()
            flush_deferred_inserts()

        click.secho(f"Migrating {site}", fg="green")
        for app in apps:
            app_module = None
            try:
                app_module = get_module(app)
            except ModuleNotFoundError:
                click.secho(f"App {app} does not exist", fg="red")
                sys.exit(1)

            if (
                not getattr(app_module, "is_set_to_migrate", None)
                and not force  # noqa: E501
            ):  # noqa: E501
                click.secho(f"App {app} not set to migrate", fg="yellow")
                sys.exit()

            click.secho(f"Migrating {app}", fg="green")
            try:
                PartialSiteMigration(
                    skip_failing=skip_failing,
                    skip_search_index=True,
                ).run_app(site=site, app=app)

            finally:
                print()  # noqa: T201, T001

        if not skip_search_index:
            print(  # noqa: T201, T001
                f"Queued rebuilding of search index for {frappe.local.site}"
            )
        #     frappe.enqueue(build_index_for_all_routes, queue="long")
        frappe.destroy()

        if not context.sites:
            raise SiteNotSpecifiedError


@frappe.whitelist(methods=["POST"])
def sync_masters_api():
    frappe.only_for("System Manager")
    context = get_request_form_data()
    frappe.enqueue(execute_sync_masters, context=context)
    return


@click.command("sync-masters")
@pass_context
def sync_masters(context):
    execute_sync_masters(context)


def execute_sync_masters(context):
    sites = context.get("sites")
    if not sites:
        sites = [frappe.local.site]
    for site in sites:
        frappe.init(site=site)
        frappe.connect()

        click.secho(f"Syncing Masters on {site}", fg="green")

        for app in frappe.get_installed_apps():
            masters_path = frappe.get_app_path(app, "masters")

            if not os.path.exists(masters_path):
                continue

            masters_files = os.listdir(masters_path)

            for fname in masters_files:
                doctype_folder_name = frappe.get_app_path(
                    app, "masters", fname
                )  # noqa: 501
                process_doctype_folder(doctype_folder_name)


def process_doctype_folder(doctype_folder_name):
    data_json_path = os.path.join(doctype_folder_name, "data.json")
    meta_json_path = os.path.join(doctype_folder_name, "meta.json")

    if not os.path.exists(data_json_path):
        return

    data_json = load_json_file(data_json_path)
    meta_json = load_json_file(meta_json_path)

    exclude_update = meta_json.get("exclude_update", [])

    exclude_import = meta_json.get("exclude_import", [])

    for entry in data_json:
        # Check if the document exists in the database
        # If not then consider dict from json dump
        if frappe.db.exists(entry.get("doctype"), entry.get("name")):
            doc = frappe.get_cached_doc(
                entry.get("doctype"), entry.get("name")
            ).as_dict()
        else:
            doc = entry

        # copied from frappe.core.doctype.data_import.data_import
        def post_process(out):
            # Note on Tree DocTypes:
            # The tree structure is maintained in the database via the fields
            # "lft" and "rgt".
            # They are automatically set and kept up-to-date.
            # Importing them would destroy any existing tree structure.
            # For this reason they are not exported as well.
            del_keys = (
                "modified_by",
                "creation",
                "owner",
                "idx",
                "lft",
                "rgt",
            )  # noqa: 501
            for doc in out:
                for key in del_keys:
                    if key in doc:
                        del doc[key]
                for k, v in doc.items():
                    if isinstance(v, list):
                        for child in v:
                            for key in del_keys + (
                                "docstatus",
                                "doctype",
                                "modified",
                                "name",
                            ):
                                if key in child:
                                    del child[key]

        post_process([doc])

        # take excluded update fields values from db
        for ex in exclude_update:
            entry[ex] = doc.get(ex)

        # exclude import fields only if the document is fromdoc
        for im in exclude_import:
            if frappe.db.exists(entry.get("doctype"), entry.get("name")):
                entry[im] = doc.get(im)
            else:
                entry[im] = None

    temp_path = "/tmp/meta_data.json"

    with open(temp_path, "w") as outfile:
        outfile.write(frappe.as_json(data_json))

    is_imported = import_file_by_path(
        temp_path, data_import=True, force=True, reset_permissions=True
    )

    if is_imported:
        frappe.db.commit()

    os.remove(temp_path)


def load_json_file(path):
    if os.path.exists(path):
        with open(path) as file:
            return json.load(file)
    return {}
