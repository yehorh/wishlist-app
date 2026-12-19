import sqlite3
from contextlib import closing

import pytest

import store


@pytest.fixture()
def path(tmp_path):
    path = tmp_path / "test.db"
    store.init(path)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("INSERT INTO lists VALUES ('demo','private','test')")
        db.execute("INSERT INTO gifts(list_key,name) VALUES ('demo','Book')")
    return path


@pytest.fixture()
def db(path):
    with closing(sqlite3.connect(path)) as db:
        yield db
