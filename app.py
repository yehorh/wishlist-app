import os
import secrets
import sqlite3
from pathlib import Path

from flask import (
    flash,
    session,
    request,
    Flask,
    abort,
    g,
    redirect,
    render_template,
    url_for,
)
from flask_wtf.csrf import CSRFProtect

import store


def connection():
    if "db" not in g:
        from flask import current_app

        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys=ON")
    return g.db


def create_app():
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ["SECRET_KEY"],
        DATABASE=os.environ.get(
            "DATABASE", str(Path(app.instance_path) / "wish.sqlite")
        ),
        MAX_CONTENT_LENGTH=16384,
        SESSION_COOKIE_SECURE=os.getenv("LOCAL_HTTP") != "1",
        SESSION_COOKIE_SAMESITE="Lax",
        TRUSTED_HOSTS=[os.environ["SITE_HOST"]],
    )
    if len(app.secret_key) < 32:
        raise RuntimeError("Use a random secret with at least 32 characters")
    Path(app.instance_path).mkdir(mode=0o700, exist_ok=True)
    CSRFProtect(app)
    invite = os.environ["CREATE_CODE"]
    if len(invite) < 20:
        raise RuntimeError("Set a private creation code")

    @app.get("/")
    def index():
        return render_template("home.html")

    @app.post("/")
    def create():
        if not secrets.compare_digest(
            request.form.get("code", "").encode(), invite.encode()
        ):
            abort(403)
        owner = session.setdefault("owner", secrets.token_urlsafe(32))
        key = secrets.token_urlsafe(24)
        db = connection()
        with db:
            db.execute("INSERT INTO lists VALUES (?,?,?)", (key, owner, read_name()))
        return redirect(url_for("manage", key=key), code=303)

    @app.route("/manage/<key>", methods=["GET", "POST"])
    def manage(key):
        db = connection()
        item = db.execute(
            "SELECT title FROM lists WHERE key=? AND owner=?",
            (key, session.get("owner")),
        ).fetchone()
        if item is None:
            abort(404)
        if request.method == "POST":
            with db:
                db.execute(
                    "INSERT INTO gifts(list_key,name) VALUES (?,?)", (key, read_name())
                )
            return redirect(url_for("manage", key=key), code=303)
        return render_template(
            "list.html", title=item["title"], gifts=items(db, key), key=key, owner=True
        )

    @app.after_request
    def headers(response):
        response.headers.update(
            {
                "Cache-Control": "no-store",
                "Referrer-Policy": "same-origin",
                "Content-Security-Policy": "default-src 'none'; style-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'none'",
                "X-Content-Type-Options": "nosniff",
                "X-Robots-Tag": "noindex, nofollow",
            }
        )
        return response

    @app.cli.command("init-db")
    def init_db():
        store.init(app.config["DATABASE"])

    @app.teardown_appcontext
    def close_db(error):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.get("/l/<key>")
    def show(key):
        db = connection()
        item = db.execute("SELECT title FROM lists WHERE key=?", (key,)).fetchone()
        if item is None:
            abort(404)
        gifts = items(db, key)
        return render_template("list.html", title=item["title"], gifts=gifts, key=key)

    @app.post("/l/<key>/<gift_id>")
    def claim(key, gift_id):
        status = store.reserve(connection(), key, parse_id(gift_id))
        if status is store.Outcome.RESERVED:
            flash("Ваш подарунок зарезервовано.")
            return redirect(url_for("show", key=key), code=303)
        if status is store.Outcome.TAKEN:
            return "Подарунок уже зарезервовано", 409
        abort(404)

    return app


def parse_id(value):
    if len(value) > 19 or not value.isascii() or not value.isdecimal():
        abort(404)
    number = int(value)
    if number > 2**63 - 1:
        abort(404)
    return number


def items(db, key):
    return db.execute("SELECT * FROM gifts WHERE list_key=? ORDER BY id", (key,))


def read_name():
    name = request.form.get("name", "").strip()
    if not 1 <= len(name) <= 100 or not name.isprintable():
        abort(400)
    return name
