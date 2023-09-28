## Single App Migration

```shell
bench --site {site} migrate-app {app}
```

Note:

- replace `{site}` and `{app}` with appropriate values.
- `{app}/__init__.py` should have a flag `is_set_to_migrate` for app to be migrated.
