import sqlite3
from contextlib import contextmanager

from .config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS stories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    digest_date TEXT NOT NULL,
    lang TEXT NOT NULL,
    sector TEXT NOT NULL,
    position INTEGER NOT NULL,
    source TEXT NOT NULL,
    url TEXT NOT NULL,
    headline TEXT NOT NULL,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    published_ts INTEGER NOT NULL,
    detail TEXT
);
CREATE INDEX IF NOT EXISTS idx_stories_lookup ON stories (digest_date, lang, sector);
"""


@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with connect() as conn:
        conn.executescript(SCHEMA)


def replace_section(digest_date: str, lang: str, sector: str, rows: list[dict]):
    with connect() as conn:
        conn.execute(
            "DELETE FROM stories WHERE digest_date = ? AND lang = ? AND sector = ?",
            (digest_date, lang, sector),
        )
        conn.executemany(
            """INSERT INTO stories (digest_date, lang, sector, position, source, url, headline,
                                    summary, description, published_ts)
               VALUES (:digest_date, :lang, :sector, :position, :source, :url, :headline,
                       :summary, :description, :published_ts)""",
            rows,
        )


def list_stories(digest_date: str, lang: str, sector: str) -> list[dict]:
    with connect() as conn:
        rows = conn.execute(
            """SELECT id, source, url, headline, summary, published_ts FROM stories
               WHERE digest_date = ? AND lang = ? AND sector = ? ORDER BY position""",
            (digest_date, lang, sector),
        ).fetchall()
    return [dict(r) for r in rows]


def get_story(story_id: int) -> dict | None:
    with connect() as conn:
        row = conn.execute("SELECT * FROM stories WHERE id = ?", (story_id,)).fetchone()
    return dict(row) if row else None


def save_detail(story_id: int, detail: str):
    with connect() as conn:
        conn.execute("UPDATE stories SET detail = ? WHERE id = ?", (detail, story_id))


def latest_date() -> str | None:
    with connect() as conn:
        row = conn.execute("SELECT MAX(digest_date) AS d FROM stories").fetchone()
    return row["d"] if row else None
