from unittest.mock import MagicMock

from store import Outcome, reserve


def should_confirm_when_row_updated():
    db = MagicMock()
    db.execute.return_value.rowcount = 1

    result = reserve(db, "demo", 1)

    assert result is Outcome.RESERVED
    db.execute.assert_called_once()


def should_conflict_when_existing_row_unchanged():
    db = MagicMock()
    db.execute.return_value.rowcount = 0
    db.execute.return_value.fetchone.return_value = (1,)

    result = reserve(db, "demo", 1)

    assert result is Outcome.TAKEN
