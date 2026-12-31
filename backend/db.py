from datetime import datetime
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent.parent / "studymate.db"


def _get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create studymate.db with attempts and weak_topics tables."""
    with _get_conn() as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pdf_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS weak_topics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                attempt_id INTEGER NOT NULL,
                topic TEXT NOT NULL,
                FOREIGN KEY (attempt_id) REFERENCES attempts(id)
            )
            """
        )
        conn.commit()


def save_quiz_attempt(pdf_name: str, results: list[dict]) -> int:
    """
    Save quiz attempt and wrongly answered question topics using parameterised queries.
    Each item in results: {'topic': str, 'is_correct': bool, ...}.
    """
    init_db()
    total = len(results)
    score = sum(1 for r in results if r["is_correct"])
    now_local = datetime.now().strftime("%Y-%m-%d %I:%M %p")
    wrong_topics = [
        (r.get("topic") or "General").strip() or "General"
        for r in results
        if not r["is_correct"]
    ]

    with _get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO attempts (pdf_name, score, total, created_at) VALUES (?, ?, ?, ?)",
            (pdf_name, score, total, now_local),
        )
        attempt_id = int(cur.lastrowid)
        if wrong_topics:
            conn.executemany(
                "INSERT INTO weak_topics (attempt_id, topic) VALUES (?, ?)",
                [(attempt_id, topic) for topic in wrong_topics],
            )
        conn.commit()
    return attempt_id


def get_progress_summary() -> dict:
    """Return total attempts, average score, best score, weak topics, and recent attempts."""
    init_db()
    with _get_conn() as conn:
        stats_row = conn.execute(
            """
            SELECT
                COUNT(*) AS total_quizzes,
                COALESCE(ROUND(AVG(CASE WHEN total > 0 THEN score * 100.0 / total ELSE 0 END), 1), 0.0) AS avg_score,
                COALESCE(ROUND(MAX(CASE WHEN total > 0 THEN score * 100.0 / total ELSE 0 END), 1), 0.0) AS best_score
            FROM attempts
            """
        ).fetchone()

        weak_rows = conn.execute(
            """
            SELECT
                topic,
                COUNT(*) AS frequency
            FROM weak_topics
            GROUP BY topic
            ORDER BY frequency DESC, topic ASC
            LIMIT 8
            """
        ).fetchall()

        recent_rows = conn.execute(
            """
            SELECT
                id,
                pdf_name AS filename,
                score,
                total,
                ROUND(CASE WHEN total > 0 THEN score * 100.0 / total ELSE 0 END, 1) AS percentage,
                created_at
            FROM attempts
            ORDER BY id DESC
            LIMIT 10
            """
        ).fetchall()

    return {
        "total_quizzes": int(stats_row["total_quizzes"]),
        "avg_score": float(stats_row["avg_score"]),
        "best_score": float(stats_row["best_score"]),
        "weak_topics": [dict(r) for r in weak_rows],
        "recent_attempts": [dict(r) for r in recent_rows],
    }


__all__ = ["DB_PATH", "init_db", "save_quiz_attempt", "get_progress_summary"]
