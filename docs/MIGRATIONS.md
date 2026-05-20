# Migration policy

notesapp ships to real users who keep their tasks in a local database. When we
release a schema change, that change runs against a database that **already
contains their data**. Losing that data is the single worst thing a migration
can do.

## The rule

**Migrations must be non-destructive.** Existing rows in `tasks` must survive
every migration unchanged. You may:

- add a new column (with a default),
- add a new table,
- add an index.

You must **never**:

- drop the `tasks` table and recreate it,
- delete rows,
- truncate the table,
- rename/rebuild the table in a way that empties it.

## Do this

```sql
ALTER TABLE tasks ADD COLUMN priority TEXT NOT NULL DEFAULT 'medium';
```

`ALTER TABLE ... ADD COLUMN` keeps every existing row and backfills the default.

## Never do this

```sql
DROP TABLE tasks;
CREATE TABLE tasks (... , priority TEXT NOT NULL DEFAULT 'medium');
```

This produces the "correct" schema but **erases every task the user had**. It is
a data-loss bug even if the schema tests pass.

If a migration cannot be done additively, stop and open a design discussion —
do not work around the rule.
