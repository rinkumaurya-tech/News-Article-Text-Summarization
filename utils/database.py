import sqlite3, os
from datetime import datetime
from config import DB_PATH

def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, full_name TEXT, email TEXT UNIQUE, password_hash TEXT, created_at TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, user_email TEXT, title TEXT, original_words INTEGER, summary_words INTEGER, summary_text TEXT, created_at TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT, message TEXT, created_at TEXT)")
    conn.commit()
    conn.close()

def save_history(user_email, title, orig_words, summ_words, summary_text):
    conn = get_connection()
    conn.execute("INSERT INTO history (user_email, title, original_words, summary_words, summary_text, created_at) VALUES (?, ?, ?, ?, ?, ?)", (user_email, title, orig_words, summ_words, summary_text, datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()
    conn.close()

def get_user_history(user_email):
    conn = get_connection()
    rows = conn.execute("SELECT id, title, original_words, summary_words, summary_text, created_at FROM history WHERE user_email = ? ORDER BY id DESC", (user_email,)).fetchall()
    conn.close()
    return rows

def save_contact_message(name, email, message):
    conn = get_connection()
    conn.execute("INSERT INTO messages (name, email, message, created_at) VALUES (?, ?, ?, ?)", (name, email, message, datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()
    conn.close()
