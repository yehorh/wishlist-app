from enum import Enum, auto
import sqlite3
from contextlib import closing


def init(path):
    with closing(sqlite3.connect(path)) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS lists (
              key TEXT PRIMARY KEY, owner TEXT NOT NULL, title TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS gifts (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              list_key TEXT NOT NULL REFERENCES lists(key),
              name TEXT NOT NULL,
              reserved INTEGER NOT NULL DEFAULT 0 CHECK(reserved IN (0,1))
            );
            CREATE INDEX IF NOT EXISTS gift_list ON gifts(list_key);
        """)


class Outcome(Enum):
    RESERVED = auto()
    TAKEN = auto()
    MISSING = auto()


def reserve(db, key, gift_id):
    with db:
        result = db.execute(
            "UPDATE gifts SET reserved=1 WHERE list_key=? AND id=? AND reserved=0",
            (key, gift_id),
        )
        if result.rowcount:
            return Outcome.RESERVED
        if db.execute(
            "SELECT 1 FROM gifts WHERE list_key=? AND id=?", (key, gift_id)
        ).fetchone():
            return Outcome.TAKEN
        return Outcome.MISSING
