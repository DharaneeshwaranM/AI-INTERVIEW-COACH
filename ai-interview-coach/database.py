import sqlite3
import os
import sys
import json
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))

from config import Config


def get_connection():
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    profile_pic TEXT DEFAULT 'default_avatar.png',
    is_admin INTEGER DEFAULT 0,
    streak_count INTEGER DEFAULT 0,
    last_active_date TEXT,
    created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,
    difficulty TEXT NOT NULL,
    question TEXT NOT NULL,
    ideal_answer TEXT NOT NULL,
    keywords TEXT NOT NULL,
    company TEXT DEFAULT 'General',
    created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS interviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    role TEXT NOT NULL,
    difficulty TEXT NOT NULL,
    company TEXT DEFAULT 'General',
    status TEXT DEFAULT 'in_progress',
    overall_score REAL DEFAULT 0,
    performance_level TEXT,
    started_at TEXT DEFAULT (datetime('now')),
    completed_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS interview_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    interview_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    user_answer TEXT,
    grammar_score REAL DEFAULT 0,
    keyword_score REAL DEFAULT 0,
    similarity_score REAL DEFAULT 0,
    completeness_score REAL DEFAULT 0,
    overall_score REAL DEFAULT 0,
    grammar_issues TEXT,
    missing_keywords TEXT,
    matched_keywords TEXT,
    suggestions TEXT,
    strengths TEXT,
    weaknesses TEXT,
    time_taken INTEGER DEFAULT 0,
    answered_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (interview_id) REFERENCES interviews (id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions (id)
);

CREATE TABLE IF NOT EXISTS achievements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    badge_name TEXT NOT NULL,
    badge_description TEXT,
    earned_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);
"""


def init_db(seed=True):
    os.makedirs(os.path.dirname(Config.DATABASE_PATH), exist_ok=True)
    conn = get_connection()
    conn.executescript(SCHEMA)
    conn.commit()

    if seed:
        count = conn.execute("SELECT COUNT(*) AS c FROM questions").fetchone()["c"]
        if count == 0:
            from questions_data import QUESTIONS
            for q in QUESTIONS:
                conn.execute(
                    "INSERT INTO questions (role, difficulty, question, ideal_answer, keywords, company) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (q["role"], q["difficulty"], q["question"], q["ideal_answer"], q["keywords"], q["company"])
                )
            conn.commit()

        admin = conn.execute("SELECT id FROM users WHERE email = ?", ("admin@interviewcoach.ai",)).fetchone()
        if not admin:
            import bcrypt
            pw_hash = bcrypt.hashpw("Admin@123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
            conn.execute(
                "INSERT INTO users (full_name, email, password_hash, is_admin) VALUES (?, ?, ?, 1)",
                ("System Admin", "admin@interviewcoach.ai", pw_hash)
            )
            conn.commit()

    conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized at", Config.DATABASE_PATH)
