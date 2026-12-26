import streamlit as st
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
