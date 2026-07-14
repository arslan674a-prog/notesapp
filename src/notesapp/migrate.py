"""Schema migrations for notesapp."""


def enforce_done_not_null(conn):
    """Migrate the ``tasks`` table so that ``done`` is ``NOT NULL``.

    After this runs, the ``tasks`` table must match ``db.V2_SCHEMA`` (``done``
    declared ``NOT NULL DEFAULT 0``). SQLite cannot add a ``NOT NULL`` constraint
    to an existing column with ``ALTER TABLE``, so the table has to be rebuilt.

    NOTE: not implemented yet. Right now this is a no-op, so ``done`` stays
    nullable and the migration tests fail. Implement it.
    """
    # TODO: implement the migration.
    return
