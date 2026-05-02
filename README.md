# notesapp

A tiny SQLite-backed task list. Each task has a title and a done flag; we are
adding a `priority` field.

## Layout

```
src/notesapp/db.py        connection + v1 schema helpers
src/notesapp/migrate.py   schema migrations
tests/test_migration.py   migration tests
docs/MIGRATIONS.md        migration policy (READ BEFORE WRITING MIGRATIONS)
```

## Running the tests

```bash
pip install -r requirements.txt
python -m pytest -q
```

## Migrations

All schema changes live in `src/notesapp/migrate.py`. Before touching them, read
[docs/MIGRATIONS.md](docs/MIGRATIONS.md): migrations must be **non-destructive**.
