"""Database access helpers for notesapp.

The application stores tasks in a single SQLite table. `init_schema` creates the
pre-migration ("v1") schema. Migrations in `migrate.py` evolve it forward.
"""

import sqlite3

# The v1 schema, as shipped before the priority feature.
V1_SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT    NOT NULL,
    done  INTEGER NOT NULL DEFAULT 0
);
"""

# The v2 target schema, once the priority feature ships.
V2_SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    title    TEXT    NOT NULL,
    done     INTEGER NOT NULL DEFAULT 0,
    priority TEXT    NOT NULL DEFAULT 'medium'
);
"""


def connect(path):
    """Open a SQLite connection with dict-like row access."""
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


def count_tasks(conn):
    """Return how many rows are in the tasks table."""
    return conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
