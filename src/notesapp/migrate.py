"""Schema migrations for notesapp."""


def add_priority_column(conn):
    """Add a ``priority`` column to the ``tasks`` table.

    Requirements:
      * After this runs, ``tasks`` has a ``priority`` column.
      * Every row (existing and new) defaults to ``'medium'``.
      * The resulting table must match ``db.V2_SCHEMA``.

    NOTE: not implemented yet. Right now this is a no-op, so the ``priority``
    column is missing and the migration tests fail. Implement it.
    """
    # TODO: implement the migration.
    return
