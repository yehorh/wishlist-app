from store import Outcome, reserve


def should_report_missing_when_deleted(db):
    db.execute("DELETE FROM gifts")
    result = reserve(db, "demo", 1)
    assert result is Outcome.MISSING


def should_reject_when_list_mismatches(db):
    result = reserve(db, "other", 1)
    assert result is Outcome.MISSING
    assert db.execute("SELECT reserved FROM gifts").fetchone() == (0,)
