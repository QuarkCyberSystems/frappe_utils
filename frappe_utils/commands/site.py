import sys

import click
from frappe import get_module
from frappe.commands import pass_context
from frappe.exceptions import SiteNotSpecifiedError


@click.command("migrate-app")
@click.argument("app")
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
@pass_context
def migrate_app(context, app, skip_failing=False, skip_search_index=False):
    "Run migrate for single app"
    from frappe_utils.migrate import PartialSiteMigration

    app_module = None
    try:
        app_module = get_module(app)
    except ModuleNotFoundError:
        click.secho(f"App {app} does not exist", fg="red")
        sys.exit(1)

    if not getattr(app_module, "is_set_to_migrate", None):
        click.secho(f"App {app} not set to migrate", fg="yellow")
        sys.exit()

    click.secho(f"Migrating {app}", fg="green")
    for site in context.sites:
        click.secho(f"Migrating {site}", fg="green")
        try:
            PartialSiteMigration(
                skip_failing=skip_failing,
                skip_search_index=skip_search_index,
            ).run_app(site=site, app=app)
        finally:
            print()  # noqa: T201, T001
    if not context.sites:
        raise SiteNotSpecifiedError
