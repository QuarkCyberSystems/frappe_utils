import sys

import click
import frappe
from frappe import get_module
from frappe.commands import pass_context
from frappe.exceptions import SiteNotSpecifiedError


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
