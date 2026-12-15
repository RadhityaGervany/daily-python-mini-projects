
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_FILE = BASE_DIR / "notes.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def get_all_notes():
    with get_connection() as connection:
        return connection.execute("""
            SELECT * FROM notes
            ORDER BY created_at DESC
        """).fetchall()


def get_note(note_id):
    with get_connection() as connection:
        return connection.execute("""
            SELECT * FROM notes
            WHERE id = ?
        """, (note_id,)).fetchone()


def create_note(title, content):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO notes (title, content)
            VALUES (?, ?)
        """, (title, content))


def update_note(note_id, title, content):
    with get_connection() as connection:
        connection.execute("""
            UPDATE notes
            SET title = ?, content = ?
            WHERE id = ?
        """, (title, content, note_id))


def delete_note(note_id):
    with get_connection() as connection:
        connection.execute("""
            DELETE FROM notes
            WHERE id = ?
        """, (note_id,))
