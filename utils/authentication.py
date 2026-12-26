import hashlib, secrets, re
from datetime import datetime
from utils.database import get_connection, init_db

init_db()

def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000).hex()
    return f"{salt}${pwd_hash}"

def verify_password(stored, provided):
    try:
        salt, _ = stored.split('$')
        return secrets.compare_digest(stored, hash_password(provided, salt))
    except Exception:
        return False

def register_user(full_name, email, password):
    email = email.strip().lower()
    if not full_name.strip() or not email or not password:
        return False, "All fields are mandatory."
    if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", email):
        return False, "Invalid email format."
    if len(password) < 6 or not any(c.isdigit() for c in password):
        return False, "Password must be at least 6 characters with 1 number."
    conn = get_connection()
    try:
        conn.execute("INSERT INTO users (full_name, email, password_hash, created_at) VALUES (?, ?, ?, ?)", (full_name.strip(), email, hash_password(password), datetime.now().strftime("%Y-%m-%d %H:%M")))
        conn.commit()
        return True, "Account created! Go to Login."
    except Exception:
        return False, "Email already registered."
    finally:
        conn.close()

def authenticate_user(email, password):
    conn = get_connection()
    row = conn.execute("SELECT full_name, password_hash FROM users WHERE email = ?", (email.strip().lower(),)).fetchone()
    conn.close()
    if row and verify_password(row[1], password):
        return True, row[0]
    return False, "Invalid email or password."
