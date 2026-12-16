"""Where the data is kept: a PostgreSQL database.

The connection address comes from the environment variable DATABASE_URL, for example
postgresql://user:password@db:5432/pypython. In Docker Compose it is built from the
values in the .env file, so no password is written in the code.

The tables are created the first time they are needed, so the app can start before
the database is ready and simply tries again on the next request.

The rest of the app only uses the functions below, so main.py does not need to
know how the data is stored.

The two functions at the bottom (all_entries, add_entry) belong to the "Things to
bring" example. They are still used by the start page.
"""

import os
from contextlib import contextmanager

import psycopg
from psycopg.rows import dict_row

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id         SERIAL PRIMARY KEY,
    username   TEXT NOT NULL,
    high_score INTEGER NOT NULL DEFAULT 0
);
CREATE UNIQUE INDEX IF NOT EXISTS users_username_key ON users (lower(username));
CREATE TABLE IF NOT EXISTS scores (
    id      SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id),
    score   INTEGER NOT NULL,
    mode    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS entries (
    id     SERIAL PRIMARY KEY,
    thing  TEXT NOT NULL,
    person TEXT NOT NULL
);
"""

_tables_ready = False


@contextmanager
def _db():
    """Open a connection; commit when the block ends, roll back on an error, always close."""
    global _tables_ready
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        if not _tables_ready:
            conn.execute(SCHEMA)
            conn.commit()
            _tables_ready = True
        yield conn


def init_db():
    """Create the tables if they do not exist yet."""
    with _db():
        pass


def get_user(name):
    """Return {"username", "high_score"} for this name (any spelling of upper and lower case), or None."""
    with _db() as conn:
        return conn.execute(
            "SELECT username, high_score FROM users WHERE lower(username) = lower(%s)", (name,)
        ).fetchone()


def create_user(name):
    """Create a player and return it, or return None if the name is already taken."""
    with _db() as conn:
        row = conn.execute(
            "INSERT INTO users (username) VALUES (%s) ON CONFLICT (lower(username)) DO NOTHING "
            "RETURNING username, high_score",
            (name,),
        ).fetchone()
    return row


def add_score(name, score, mode):
    """Save one finished game. Return {"high_score", "new_record"}, or None if the player does not exist."""
    with _db() as conn:
        user = conn.execute(
            "SELECT id, high_score FROM users WHERE lower(username) = lower(%s) FOR UPDATE", (name,)
        ).fetchone()
        if user is None:
            return None
        conn.execute(
            "INSERT INTO scores (user_id, score, mode) VALUES (%s, %s, %s)", (user["id"], score, mode)
        )
        record = score > user["high_score"]
        if record:
            conn.execute("UPDATE users SET high_score = %s WHERE id = %s", (score, user["id"]))
    return {"high_score": max(score, user["high_score"]), "new_record": record}


def top_scores(mode, limit=10):
    """Each player's best score in one game mode, highest first: [{"username", "score"}, ...]."""
    with _db() as conn:
        return conn.execute(
            "SELECT u.username, MAX(s.score) AS score FROM scores s JOIN users u ON u.id = s.user_id "
            "WHERE s.mode = %s GROUP BY u.username ORDER BY score DESC, u.username LIMIT %s",
            (mode, limit),
        ).fetchall()


# --- the "Things to bring" example, used by the start page ---------------------


def all_entries():
    """Return all entries, oldest first."""
    with _db() as conn:
        return conn.execute("SELECT id, thing, person FROM entries ORDER BY id").fetchall()


def add_entry(thing, person):
    """Store a new entry and return it."""
    with _db() as conn:
        return conn.execute(
            "INSERT INTO entries (thing, person) VALUES (%s, %s) RETURNING id, thing, person",
            (thing, person),
        ).fetchone()
