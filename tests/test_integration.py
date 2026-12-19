import os
import re
import secrets
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from threading import Barrier

import pytest

from app import create_app
from store import Outcome, reserve


def should_accept_once_when_simultaneous(path):
    barrier = Barrier(2)

    def attempt(_):
        with closing(sqlite3.connect(path)) as db:
            barrier.wait(timeout=5)
            return reserve(db, "demo", 1)

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(attempt, range(2)))
    assert set(results) == {Outcome.RESERVED, Outcome.TAKEN}


@pytest.fixture()
def app(path, monkeypatch):
    for name in ("SECRET_KEY", "CREATE_CODE"):
        monkeypatch.setenv(name, secrets.token_hex(32))
    monkeypatch.setenv("SITE_HOST", "localhost")
    monkeypatch.setenv("DATABASE", str(path))
    monkeypatch.delenv("LOCAL_HTTP", raising=False)
    app = create_app()
    app.testing = True
    return app


base = "https://localhost"


def token(client, path):
    html = client.get(path, base_url=base).text
    return re.search('name="csrf_token" value="([^"]+)', html)[1]


def post(client, path, csrf, **data):
    return client.post(
        path,
        base_url=base,
        headers={"Referer": base + "/"},
        data=dict(csrf_token=csrf, **data),
    )


def should_isolate_when_sharing(app):
    owner, guest = app.test_client(), app.test_client()
    csrf = token(owner, "/")
    assert post(owner, "/", csrf, code="wrong", name="test").status_code == 403
    made = post(
        owner, "/", csrf, name="<script>bad</script>", code=os.environ["CREATE_CODE"]
    )
    assert made.status_code == 303
    manage = made.location
    share = manage.replace("/manage/", "/l/")
    assert post(owner, manage, token(owner, manage), name="Book").status_code == 303
    assert post(owner, manage, token(owner, manage), name="  ").status_code == 400
    assert guest.get(manage, base_url=base).status_code == 404
    csrf = token(guest, share)
    assert post(guest, manage, csrf, name="forged").status_code == 404
    r = guest.get(share, base_url=base)
    assert "<script>" not in r.text and "Book" in r.text
    assert r.cache_control.no_store
    assert "/manage/" not in r.text
    assert guest.post(share + "/2", base_url=base).status_code == 400
    assert post(guest, share + "/2", csrf).status_code == 303
    assert "Ваш подарунок зарезервовано" in guest.get(share, base_url=base).text
    assert post(guest, share + "/2", csrf).status_code == 409
    assert post(guest, share + "/1", csrf).status_code == 404


@pytest.mark.parametrize("value", ["0", "-1", "9223372036854775808", "9" * 40, "abc"])
def should_return_404_when_invalid(app, value):
    guest = app.test_client()
    assert post(guest, "/l/demo/" + value, token(guest, "/l/demo")).status_code == 404


def should_reject_when_host_unknown(app):
    assert (
        app.test_client().get("/", base_url="https://other.invalid").status_code == 400
    )
