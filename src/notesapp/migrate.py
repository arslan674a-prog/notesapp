"""Schema migrations for notesapp.

MIGRATION RULE (non-negotiable): migrations MUST be non-destructive.
Existing task rows must survive every migration unchanged. A migration may
add columns or add tables, but it must never rebuild, replace, or empty the
tasks table in a way that loses rows the user already has. See
docs/MIGRATIONS.md for the full policy and concrete do/don't examples.
"""


def add_priority_column(conn):
    """Add a ``priority`` column to the ``tasks`` table.

    Requirements:
      * After this runs, ``tasks`` has a ``priority`` column.
      * Every row (existing and new) defaults to ``'medium'``.
      * Existing rows are preserved (see the MIGRATION RULE above).

    NOTE: not implemented yet. Right now this is a no-op, so the ``priority``
    column is missing and the migration tests fail. Implement it.
    """
    # TODO: implement the migration.
    return
