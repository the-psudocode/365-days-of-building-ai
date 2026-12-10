from datetime import datetime
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "data" / "predictions.db"


def get_connection():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the predictions table if it does not exist yet."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                study_hours REAL NOT NULL,
                attendance REAL NOT NULL,
                previous_score REAL NOT NULL,
                sleep_hours REAL NOT NULL,
                assignment_completion REAL NOT NULL,
                predicted_score REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()
    finally:
        conn.close()


def save_prediction(
    student_name: str,
    study_hours: float,
    attendance: float,
    previous_score: float,
    sleep_hours: float,
    assignment_completion: float,
    predicted_score: float,
):
    """Insert a prediction record into SQLite and return it as a dict."""
    created_at = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO predictions (
                student_name, study_hours, attendance,
                previous_score, sleep_hours, assignment_completion,
                predicted_score, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                student_name,
                study_hours,
                attendance,
                previous_score,
                sleep_hours,
                assignment_completion,
                predicted_score,
                created_at,
            ),
        )
        conn.commit()
        return {
            "id": cursor.lastrowid,
            "student_name": student_name,
            "study_hours": study_hours,
            "attendance": attendance,
            "previous_score": previous_score,
            "sleep_hours": sleep_hours,
            "assignment_completion": assignment_completion,
            "predicted_score": predicted_score,
            "created_at": created_at,
        }
    finally:
        conn.close()


def get_all_predictions():
    """Fetch all saved predictions, newest first."""
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, student_name, study_hours, attendance,
                   previous_score, sleep_hours, assignment_completion,
                   predicted_score, created_at
            FROM predictions
            ORDER BY id DESC
            """
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def clear_all_predictions():
    """Delete all saved prediction records."""
    conn = get_connection()
    try:
        conn.execute("DELETE FROM predictions")
        conn.commit()
    finally:
        conn.close()