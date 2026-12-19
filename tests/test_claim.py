from store import Outcome, reserve


def should_confirm_when_available(db):
    result = reserve(db, "demo", 1)
    assert result is Outcome.RESERVED


def should_mark_when_confirmed(db):
    reserve(db, "demo", 1)
    assert db.execute("SELECT reserved FROM gifts").fetchone() == (1,)


def should_keep_reservation_when_repeated(db):
    reserve(db, "demo", 1)
    result = reserve(db, "demo", 1)
    assert result is Outcome.TAKEN
    assert db.execute("SELECT reserved FROM gifts").fetchall() == [(1,)]
