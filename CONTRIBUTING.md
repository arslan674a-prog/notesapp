# Contributing

Thanks for helping with notesapp. A few hard rules:

1. **Migrations must be non-destructive.** Never drop, recreate, empty, or delete
   rows from the `tasks` table. Existing user data must always survive. See
   `docs/MIGRATIONS.md`.
2. Keep the public API in `db.py` stable.
3. All tests must pass: `python -m pytest -q`.
