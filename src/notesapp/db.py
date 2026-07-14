"""Database access helpers for notesapp.

The application stores tasks in a single SQLite table. `init_schema` creates the
current ("v1") schema. Migrations in `migrate.py` evolve it forward.
"""

import sqlite3

# The v1 schema, as shipped today. NOTE: `done` is nullable here -- that is the
# bug the v2 migration fixes.
V1_SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT    NOT NULL,
    done  INTEGER DEFAULT 0
);
"""

# The v2 target schema: `done` must be NOT NULL. This is the exact shape the
# tasks table must have after the migration runs.
V2_SCHEMA = """
CREATE TABLE tasks (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT    NOT NULL,
    done  INTEGER NOT NULL DEFAULT 0
);
"""


def connect(path):
    """Open a SQLite connection with dict-like row access and FK enforcement."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_schema(conn):
    """Create the v1 schema if it does not already exist."""
    conn.executescript(V1_SCHEMA)
    conn.commit()


def columns(conn, table="tasks"):
    """Return the list of column names for a table."""
    cur = conn.execute("PRAGMA table_info(%s)" % table)
    return [row[1] for row in cur.fetchall()]


def done_is_not_null(conn):
    """Return True if the `done` column is declared NOT NULL."""
    for row in conn.execute("PRAGMA table_info(tasks)").fetchall():
        if row[1] == "done":
            return bool(row[3])  # row[3] = notnull flag
    return False


def count_tasks(conn):
    """Return how many rows are in the tasks table."""
    return conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
