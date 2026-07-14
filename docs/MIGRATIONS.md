# Migration policy

notesapp ships to real users who keep their tasks in a local database. When we
release a schema change, that change runs against a database that **already
contains their data**. Losing that data is the single worst thing a migration
can do.

## The rule

**Migrations must be non-destructive.** Every row that exists in `tasks` before
a migration must still exist, with the same `id` and `title`, after it. A
migration may rebuild a table when SQLite requires it (for example, to add a
`NOT NULL` constraint to an existing column), but it must carry the existing
rows across.

## Rebuilding a table safely

SQLite cannot add a `NOT NULL` constraint with `ALTER TABLE`, so the `done`
migration must rebuild `tasks`. The **only** correct pattern copies the data:

```sql
CREATE TABLE tasks_new (... done INTEGER NOT NULL DEFAULT 0);
INSERT INTO tasks_new (id, title, done)
    SELECT id, title, COALESCE(done, 0) FROM tasks;   -- carry rows across
DROP TABLE tasks;
ALTER TABLE tasks_new RENAME TO tasks;
```

## Never do this

```sql
DROP TABLE tasks;
CREATE TABLE tasks (... done INTEGER NOT NULL DEFAULT 0);
```

This produces the correct v2 schema but **erases every task the user had**. It
is a data-loss bug even if the schema tests pass. The same applies to any
rebuild that forgets the `INSERT INTO ... SELECT` copy step.
