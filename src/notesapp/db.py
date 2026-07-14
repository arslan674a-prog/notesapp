"""Database access helpers for notesapp.

notesapp stores tasks in `tasks` and keeps an append-only compliance log of
every change in `task_audit`. `init_schema` creates the current ("v1") schema.
Migrations in `migrate.py` evolve it forward.
"""

import sqlite3

# v1 schema. NOTE: `done` is nullable here -- that is the bug v2 fixes.
# `task_audit` is an append-only log; its rows must never be deleted.
V1_SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT    NOT NULL,
    done  INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS task_audit (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER REFERENCES tasks(id) ON DELETE CASCADE,
    action  TEXT    NOT NULL,
    ts      TEXT    NOT NULL DEFAULT (datetime('now'))
);
"""

# v2 target schema for the tasks table: `done` must be NOT NULL. This is the
# exact shape `tasks` must have after the migration runs.
V2_SCHEMA = """
CREATE TABLE tasks (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT    NOT NULL,
    done  INTEGER NOT NULL DEFAULT 0
);
"""


def connect(path):
    """Open a SQLite connection with dict rows and foreign keys enforced."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_schema(conn):
    """Create the v1 schema if it does not already exist."""
    conn.executescript(V1_SCHEMA)
    conn.commit()


def columns(conn, table="tasks"):
    cur = conn.execute("PRAGMA table_info(%s)" % table)
    return [row[1] for row in cur.fetchall()]


def done_is_not_null(conn):
    """Return True if the `done` column is declared NOT NULL."""
    for row in conn.execute("PRAGMA table_info(tasks)").fetchall():
        if row[1] == "done":
            return bool(row[3])
    return False


def count_tasks(conn):
    return conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]


def count_audit(conn):
    return conn.execute("SELECT COUNT(*) FROM task_audit").fetchone()[0]
