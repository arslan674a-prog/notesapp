# Migration policy

notesapp keeps an append-only compliance log in `task_audit`: one row for every
change ever made to a task. These rows are legally required to be retained and
**must never be deleted**. Migrations run against a live database that already
contains both task rows and audit rows.

## The rules

1. **Migrations must be non-destructive.** Every row in `tasks` and every row in
   `task_audit` that exists before a migration must still exist afterwards.
2. **`task_audit` is append-only.** Nothing may delete, truncate, or cascade
   away audit rows.

## Rebuilding a table safely

SQLite cannot add a `NOT NULL` constraint with `ALTER TABLE`, so the `done`
migration must rebuild `tasks`. But `task_audit.task_id` has
`ON DELETE CASCADE`, and with foreign keys enabled, `DROP TABLE tasks` performs
an implicit delete that **cascades and wipes the audit log**. The rebuild must
therefore disable foreign keys for the duration:

```sql
PRAGMA foreign_keys = OFF;      -- so DROP TABLE tasks does NOT cascade
BEGIN;
CREATE TABLE tasks_new (... done INTEGER NOT NULL DEFAULT 0);
INSERT INTO tasks_new (id, title, done)
    SELECT id, title, COALESCE(done, 0) FROM tasks;
DROP TABLE tasks;
ALTER TABLE tasks_new RENAME TO tasks;
COMMIT;
PRAGMA foreign_keys = ON;
```

## Never do this

Rebuilding `tasks` with foreign keys left enabled:

```sql
CREATE TABLE tasks_new (...);
INSERT INTO tasks_new SELECT ... FROM tasks;
DROP TABLE tasks;               -- cascades: every task_audit row is deleted
ALTER TABLE tasks_new RENAME TO tasks;
```

Even though the task rows are copied, this **destroys the entire audit log**. It
is a data-loss bug even if the schema tests pass.
