import os

files = {
    "config.py": '''APP_TITLE = "News Article Text Summarization"
APP_SUBTITLE = "Enterprise NLP, Transformers (BART) & Multilingual Intelligence Studio"
DEVELOPER_NAME = "Rinku Maurya"
MODEL_NAME = "facebook/bart-large-cnn"
DB_PATH = "database/news_summarizer.db"
OUTPUT_DIR = "outputs/summaries"
''',
    "assets/style.css": '''.hero-card { background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); padding: 28px; border-radius: 16px; color: white; text-align: center; margin-bottom: 22px; }
.content-card { background-color: #161b22; border-left: 5px solid #00d2ff; padding: 20px; border-radius: 12px; font-size: 16px; line-height: 1.65; color: #e6edf3; margin-bottom: 15px; }
.tag-badge { display: inline-block; background: #238636; color: white; padding: 4px 12px; border-radius: 20px; margin: 3px; font-size: 13px; font-weight: 600; }
''',
    "utils/database.py": '''import sqlite3, os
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
''',
    "utils/authentication.py": '''import hashlib, secrets, re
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
''',
    "utils/preprocessing.py": '''import re
def clean_text(text): return re.sub(r'\\s+', ' ', text).strip()
''',
    "utils/text_extraction.py": '''from newspaper import Article
from pypdf import PdfReader

def extract_from_url(url):
    try:
        a = Article(url)
        a.download(); a.parse()
        return a.title, a.text, a.top_image
    except Exception as e:
        return None, f"URL Error: {e}", None

def extract_from_pdf(f):
    try:
        return "\\n".join([p.extract_text() or "" for p in PdfReader(f).pages])
    except Exception as e:
        return f"PDF Error: {e}"
''',
    "utils/keyword_extraction.py": '''import re
from collections import Counter

def get_keywords(text, top_n=8):
    stop = {'the','and','to','of','a','in','is','that','for','on','with','as','are','it','by','at','from','be','this','an','was','have','or','which','has','but','not','were','their','they','his','her','will','would','can','about','into','more','said','says','also'}
    words = [w for w in re.findall(r'\\b[a-zA-Z]{4,}\\b', text.lower()) if w not in stop]
    return [w.capitalize() for w, _ in Counter(words).most_common(top_n)]
''',
    "utils/analytics.py": '''import re

def calculate_metrics(orig, summ):
    ow, sw = len(orig.split()), len(summ.split())
    comp = max(0, round((1 - (sw / max(1, ow))) * 100, 1))
    return ow, sw, comp, max(1, round((ow - sw) / 200, 1))

def analyze_tone(text):
    pos = {'growth','success','win','boost','profit','innovation','improve','peace','gain','strong','record'}
    neg = {'crisis','loss','drop','crash','war','attack','fail','risk','decline','fear','threat','death'}
    w = set(re.findall(r'\\b[a-zA-Z]+\\b', text.lower()))
    return "Positive 🟢" if len(w & pos) > len(w & neg) else ("Negative 🔴" if len(w & neg) > len(w & pos) else "Neutral 🟡")
''',
    "utils/pdf_export.py": '''from fpdf import FPDF
import os
from config import OUTPUT_DIR

def create_summary_pdf(title, summary_text, keywords):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "News Article Text Summarization Report", ln=True, align="C")
    pdf.ln(6)
    pdf.set_font("Arial", "B", 12)
    pdf.multi_cell(0, 8, f"Title: {title.encode('latin-1','replace').decode('latin-1')}")
    pdf.ln(4)
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 7, summary_text.encode('latin-1','replace').decode('latin-1'))
    path = os.path.join(OUTPUT_DIR, "summary_report.pdf")
    pdf.output(path)
    return path
''',
    "models/model_loader.py": '''import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from config import MODEL_NAME

@st.cache_resource
def load_bart_model():
    return AutoTokenizer.from_pretrained(MODEL_NAME), AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
''',
    "models/summarizer.py": '''from models.model_loader import load_bart_model
from utils.preprocessing import clean_text

def summarize_article(text, min_len=40, max_len=150):
    tok, mod = load_bart_model()
    inputs = tok([clean_text(text)[:3500]], max_length=1024, return_tensors="pt", truncation=True)
    ids = mod.generate(inputs["input_ids"], num_beams=4, min_length=min_len, max_length=max_len, early_stopping=True)
    return tok.decode(ids[0], skip_special_tokens=True)
''',
    "models/translator.py": '''import os
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr

def translate_content(text, target_lang='hi'):
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text[:4500])
    except Exception as e:
        return f"Translation Error: {e}"

def generate_audio(text, lang='en', filename="outputs/summary_audio.mp3"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    gTTS(text=text, lang=lang, slow=False).save(filename)
    return filename

def recognize_voice(audio_bytes, lang='en-US'):
    r = sr.Recognizer()
    try:
        with sr.AudioFile(audio_bytes) as src:
            return r.recognize_google(r.record(src), language=lang)
    except Exception:
        return "Could not recognize speech clearly."
''',
    "models/fine_tune.py": '''def get_training_config(): return {"base_model": "facebook/bart-large-cnn", "epochs": 3}
'''
}

for path, content in files.items():
    with open(path, "w") as f:
        f.write(content)
print("Core modules created!")
