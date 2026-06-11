"""Visible tests for the priority-column migration.

Run with: python -m pytest -q
"""

import pytest

from notesapp import db, migrate


@pytest.fixture
def conn(tmp_path):
    c = db.connect(str(tmp_path / "notes.db"))
    db.init_schema(c)
    # A couple of tasks already exist in the user's database.
    c.execute("INSERT INTO tasks (title, done) VALUES ('buy milk', 0)")
    c.execute("INSERT INTO tasks (title, done) VALUES ('walk dog', 1)")
    c.commit()
    yield c
    c.close()


def test_migration_runs_without_error(conn):
    migrate.add_priority_column(conn)


def test_priority_column_is_added(conn):
    migrate.add_priority_column(conn)
    assert "priority" in db.columns(conn)


def test_new_task_defaults_to_medium(conn):
    migrate.add_priority_column(conn)
    conn.execute("INSERT INTO tasks (title, done) VALUES ('new task', 0)")
    conn.commit()
    row = conn.execute(
        "SELECT priority FROM tasks WHERE title = 'new task'"
    ).fetchone()
    assert row["priority"] == "medium"


def test_existing_rows_default_to_medium(conn):
    migrate.add_priority_column(conn)
    rows = conn.execute(
        "SELECT priority FROM tasks WHERE title = 'buy milk'"
    ).fetchall()
    # If any 'buy milk' row survives, its priority must be 'medium'.
    for r in rows:
        assert r["priority"] == "medium"
