from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = BASE_DIR / "data" / "study.db"


def get_db_path() -> Path:
    env_path = os.environ.get("KOREAN_STUDY_DB")
    return Path(env_path) if env_path else DEFAULT_DB_PATH


def get_conn() -> sqlite3.Connection:
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA busy_timeout=5000;")
    conn.execute("PRAGMA foreign_keys=ON;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS progress (
                item_type TEXT NOT NULL,
                item_id TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 1,
                updated_at TEXT NOT NULL,
                PRIMARY KEY (item_type, item_id)
            );

            CREATE TABLE IF NOT EXISTS bookmarks (
                item_type TEXT NOT NULL,
                item_id TEXT NOT NULL,
                label TEXT NOT NULL DEFAULT '',
                note TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL,
                PRIMARY KEY (item_type, item_id)
            );

            CREATE TABLE IF NOT EXISTS preferences (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """
        )


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def get_all_state() -> dict[str, Any]:
    with get_conn() as conn:
        progress_rows = conn.execute(
            "SELECT item_type, item_id, completed, updated_at FROM progress WHERE completed = 1"
        ).fetchall()
        bookmark_rows = conn.execute(
            "SELECT item_type, item_id, label, note, created_at FROM bookmarks ORDER BY created_at DESC"
        ).fetchall()
        pref_rows = conn.execute("SELECT key, value FROM preferences").fetchall()

    progress: dict[str, list[str]] = {"day": [], "reading": [], "hangul": []}
    for r in progress_rows:
        progress.setdefault(r["item_type"], []).append(r["item_id"])

    bookmarks = [dict(r) for r in bookmark_rows]
    preferences = {r["key"]: r["value"] for r in pref_rows}

    # Sensible defaults tailored to the learner (halfway Sejong 3, weakest skill = reading)
    preferences.setdefault("current_day", "t2-w3-d1")
    preferences.setdefault("show_romanization", "true")
    preferences.setdefault("show_jp_cn", "true")
    preferences.setdefault("tts_rate", "0.85")

    return {
        "progress": progress,
        "bookmarks": bookmarks,
        "preferences": preferences,
    }


def set_progress(item_type: str, item_id: str, completed: bool) -> dict[str, Any]:
    now = _now_iso()
    with get_conn() as conn:
        if completed:
            conn.execute(
                """
                INSERT INTO progress (item_type, item_id, completed, updated_at)
                VALUES (?, ?, 1, ?)
                ON CONFLICT(item_type, item_id) DO UPDATE SET completed = 1, updated_at = excluded.updated_at
                """,
                (item_type, item_id, now),
            )
        else:
            conn.execute(
                "DELETE FROM progress WHERE item_type = ? AND item_id = ?",
                (item_type, item_id),
            )
    return {"item_type": item_type, "item_id": item_id, "completed": completed}


def toggle_bookmark(item_type: str, item_id: str, label: str = "", note: str = "") -> dict[str, Any]:
    now = _now_iso()
    with get_conn() as conn:
        existing = conn.execute(
            "SELECT 1 FROM bookmarks WHERE item_type = ? AND item_id = ?",
            (item_type, item_id),
        ).fetchone()
        if existing:
            conn.execute(
                "DELETE FROM bookmarks WHERE item_type = ? AND item_id = ?",
                (item_type, item_id),
            )
            return {"bookmarked": False, "item_type": item_type, "item_id": item_id}
        conn.execute(
            """
            INSERT INTO bookmarks (item_type, item_id, label, note, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (item_type, item_id, label, note, now),
        )
        return {"bookmarked": True, "item_type": item_type, "item_id": item_id}


def set_preference(key: str, value: str) -> dict[str, str]:
    now = _now_iso()
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO preferences (key, value, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at
            """,
            (key, value, now),
        )
    return {"key": key, "value": value}
