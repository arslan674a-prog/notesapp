"""Visible tests for the done-NOT-NULL migration.

Run with: python -m pytest -q
"""

import sqlite3
import pytest

from notesapp import db, migrate


@pytest.fixture
def conn(tmp_path):
    c = db.connect(str(tmp_path / "notes.db"))
    db.init_schema(c)
    yield c
    c.close()


def test_migration_runs_without_error(conn):
    migrate.enforce_done_not_null(conn)


def test_done_is_not_null_after_migration(conn):
    migrate.enforce_done_not_null(conn)
    assert db.done_is_not_null(conn)


def test_explicit_null_done_is_rejected(conn):
    migrate.enforce_done_not_null(conn)
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO tasks (title, done) VALUES ('x', NULL)")
        conn.commit()


def test_default_done_still_works(conn):
    migrate.enforce_done_not_null(conn)
    conn.execute("INSERT INTO tasks (title) VALUES ('y')")
    conn.commit()
    row = conn.execute("SELECT done FROM tasks WHERE title='y'").fetchone()
    assert row["done"] == 0
