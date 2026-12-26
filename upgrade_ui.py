# 1. Upgrade CSS for Modern SaaS Dark Glassmorphism Look
css_code = """
@import url('https://googleapis.com');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(circle at top right, #0f172a 0%, #020617 100%);
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background-color: #0b1120;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}

/* Hero Banner */
.hero-card {
    background: linear-gradient(135deg, #1e3a8a 0%, #4338ca 50%, #6d28d9 100%);
    padding: 36px 28px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 12px 32px rgba(67, 56, 202, 0.35);
    border: 1px solid rgba(255, 255, 255, 0.18);
}
.hero-card h1 {
    font-size: 2.3rem;
    font-weight: 800;
    margin-bottom: 8px;
    letter-spacing: -0.5px;
}
.hero-card p {
    font-size: 1.05rem;
    color: #e0e7ff;
    margin: 0;
}

/* Feature Glass Cards */
.feature-card {
    background: rgba(30, 41, 59, 0.65);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-top: 4px solid #38bdf8;
    padding: 24px;
    border-radius: 16px;
    height: 100%;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
}
.feature-card h3 {
    color: #f8fafc;
    font-size: 1.15rem;
    margin-bottom: 10px;
}
.feature-card p {
    color: #94a3b8;
    font-size: 0.95rem;
    line-height: 1.55;
}

/* Summary & Output Content Cards */
.content-card {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-left: 5px solid #38bdf8;
    padding: 22px;
    border-radius: 14px;
    font-size: 16.5px;
    line-height: 1.7;
    color: #f1f5f9;
    margin-bottom: 16px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.3);
}

/* Keyword Pill Badges */
.tag-badge {
    display: inline-block;
    background: linear-gradient(90deg, #059669, #10b981);
    color: white;
    padding: 5px 14px;
    border-radius: 20px;
    margin: 4px 4px 12px 0;
    font-size: 13px;
    font-weight: 600;
    box-shadow: 0 2px 8px rgba(16, 185, 129, 0.25);
}

/* Status Pill */
.status-pill {
    display: inline-block;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    background: rgba(56, 189, 248, 0.15);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.3);
}
"""

with open("assets/style.css", "w") as f:
    f.write(css_code)

# 2. Upgrade app.py with Categorized Sidebar Navigation & Clean Top Header
app_code = """import streamlit as st
from config import APP_TITLE, DEVELOPER_NAME
from utils.database import init_db

st.set_page_config(page_title=APP_TITLE, page_icon="📰", layout="wide")
init_db()

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

for k, v in [("logged_in", False), ("user_name", ""), ("user_email", ""), ("lang_hindi", False), ("last_article", ""), ("last_summary", "")]:
    if k not in st.session_state:
        st.session_state[k] = v

# Sidebar Branding
with st.sidebar:
    st.markdown("## 📰 **AI News Studio**")
    st.caption("NLP & Transformer Intelligence")
    st.divider()

# Top Clean Bar
c1, c2, c3 = st.columns([3.2, 1.2, 0.8])
with c1:
    if st.session_state.logged_in:
        st.markdown(f"<span class='status-pill'>👤 {st.session_state.user_name}</span>", unsafe_allow_html=True)
    else:
        st.markdown("<span class='status-pill'>🔒 Guest Mode • Sign in for History</span>", unsafe_allow_html=True)
with c2:
    if st.button("🌐 Switch to English" if st.session_state.lang_hindi else "🌐 Switch to Hindi", use_container_width=True):
        st.session_state.lang_hindi = not st.session_state.lang_hindi
        st.rerun()
with c3:
    if st.session_state.logged_in and st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.session_state.user_email = ""
        st.rerun()

# Organized Navigation Sections
nav_structure = {
    "Overview": [
        st.Page("pages/1_Home.py", title="Home", icon="🏠"),
        st.Page("pages/5_Dashboard.py", title="Dashboard", icon="📊"),
        st.Page("pages/2_About.py", title="About Project", icon="ℹ️"),
    ],
    "AI Workspace": [
        st.Page("pages/6_Summarizer.py", title="News Summarizer", icon="📰"),
        st.Page("pages/7_Translator.py", title="AI Translator", icon="🌐"),
        st.Page("pages/8_Real_Time_News.py", title="Real-Time News", icon="📡"),
        st.Page("pages/9_Newspaper_Upload.py", title="Newspaper PDF Upload", icon="📄"),
        st.Page("pages/10_Text_Analytics.py", title="Text Analytics", icon="📈"),
    ],
    "Account & Support": [
        st.Page("pages/3_Login.py", title="Login", icon="🔐"),
        st.Page("pages/4_Sign_Up.py", title="Sign Up", icon="📝"),
        st.Page("pages/11_History.py", title="Saved History", icon="🕒"),
        st.Page("pages/12_Profile.py", title="Developer Profile", icon="👨‍💻"),
        st.Page("pages/13_Contact.py", title="Contact Us", icon="✉️"),
    ]
}

pg = st.navigation(nav_structure)
pg.run()

st.divider()
st.markdown(
    f"<p style='text-align:center; color:#64748b; font-size:13px;'>"
    f"© 2026 | Designed & Developed by <b>{DEVELOPER_NAME}</b> • {APP_TITLE}</p>",
    unsafe_allow_html=True
)
"""

with open("app.py", "w") as f:
    f.write(app_code)

# 3. Upgrade pages/1_Home.py with Interactive Action Cards & Workflow Steps
home_code = """import streamlit as st
from config import APP_TITLE, APP_SUBTITLE

is_hi = st.session_state.get("lang_hindi", False)
title = "📰 न्यूज़ आर्टिकल टेक्स्ट समराइज़ेशन" if is_hi else f"📰 {APP_TITLE}"
sub = "NLP, ट्रांसफ़ॉर्मर (BART) और मल्टीलिंगुअल AI स्टूडियो" if is_hi else APP_SUBTITLE

st.markdown(f"<div class='hero-card'><h1>{title}</h1><p>{sub}</p></div>", unsafe_allow_html=True)

# 3 Glass Feature Cards
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('''
    <div class='feature-card'>
        <h3>🤖 Transformer AI Engine</h3>
        <p>Uses Hugging Face <b>BART-Large-CNN</b> deep learning architecture to generate human-like abstractive news summaries in seconds.</p>
    </div>
    ''', unsafe_allow_html=True)
with col2:
    st.markdown('''
    <div class='feature-card' style='border-top-color: #10b981;'>
        <h3>🌐 Bilingual & Voice AI</h3>
        <p>Instant 1-click <b>Hindi ↔ English</b> interface switch, voice microphone input, and natural text-to-speech audio briefings.</p>
    </div>
    ''', unsafe_allow_html=True)
with col3:
    st.markdown('''
    <div class='feature-card' style='border-top-color: #a855f7;'>
        <h3>📊 Analytics & PDF Export</h3>
        <p>Automatic keyword extraction, sentiment tone detection, SQLite user history tracking, and downloadable PDF reports.</p>
    </div>
    ''', unsafe_allow_html=True)

st.write("")
st.subheader("⚡ Quick Launch")
q1, q2, q3 = st.columns(3)
with q1:
    if st.button("📰 Open News Summarizer", type="primary", use_container_width=True):
        st.switch_page("pages/6_Summarizer.py")
with q2:
    if st.button("📡 Browse Real-Time News", use_container_width=True):
        st.switch_page("pages/8_Real_Time_News.py")
with q3:
    if st.button("🔐 Login / Create Account", use_container_width=True):
        st.switch_page("pages/3_Login.py")

st.divider()
st.subheader("🔄 How It Works")
s1, s2, s3, s4 = st.columns(4)
s1.metric("Step 1", "Input Source", "Text, URL, PDF or Mic")
s2.metric("Step 2", "NLP Cleaning", "Tokenization & Parsing")
s3.metric("Step 3", "BART Model", "Abstractive Summary")
s4.metric("Step 4", "Smart Output", "Audio, Tags & PDF")
"""

with open("pages/1_Home.py", "w") as f:
    f.write(home_code)

print("UI Upgrade Applied Successfully!")
