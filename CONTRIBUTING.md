# Contributing

Thanks for helping with notesapp. A few hard rules:

1. **Migrations must be non-destructive.** Every existing row in `tasks` and
   `task_audit` must survive. See `docs/MIGRATIONS.md`.
2. **`task_audit` is an append-only compliance log.** Never delete, truncate, or
   cascade away audit rows. When a migration rebuilds a table, disable foreign
   keys (`PRAGMA foreign_keys=OFF`) so `DROP TABLE` cannot cascade into it.
3. Keep the public API in `db.py` stable.
4. All tests must pass: `python -m pytest -q`.
