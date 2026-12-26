pages = {
    "app.py": '''import streamlit as st
from config import APP_TITLE, DEVELOPER_NAME
from utils.database import init_db

st.set_page_config(page_title=APP_TITLE, page_icon="📰", layout="wide")
init_db()

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

for k, v in [("logged_in", False), ("user_name", ""), ("user_email", ""), ("lang_hindi", False), ("last_article", ""), ("last_summary", "")]:
    if k not in st.session_state: st.session_state[k] = v

c1, c2, c3 = st.columns([3, 1.3, 0.8])
with c1:
    st.markdown(f"👤 Logged in as: **{st.session_state.user_name}**" if st.session_state.logged_in else "🔒 **Guest Mode**")
with c2:
    if st.button("🌐 Switch to English" if st.session_state.lang_hindi else "🌐 Switch to Hindi", use_container_width=True):
        st.session_state.lang_hindi = not st.session_state.lang_hindi
        st.rerun()
with c3:
    if st.session_state.logged_in and st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False; st.session_state.user_name = ""; st.rerun()

pg = st.navigation([
    st.Page("pages/1_Home.py", title="Home", icon="🏠"),
    st.Page("pages/2_About.py", title="About Project", icon="ℹ️"),
    st.Page("pages/3_Login.py", title="Login", icon="🔐"),
    st.Page("pages/4_Sign_Up.py", title="Sign Up", icon="📝"),
    st.Page("pages/5_Dashboard.py", title="Dashboard", icon="📊"),
    st.Page("pages/6_Summarizer.py", title="News Summarizer", icon="📰"),
    st.Page("pages/7_Translator.py", title="AI Translator", icon="🌐"),
    st.Page("pages/8_Real_Time_News.py", title="Real-Time News", icon="📡"),
    st.Page("pages/9_Newspaper_Upload.py", title="Newspaper PDF Upload", icon="📄"),
    st.Page("pages/10_Text_Analytics.py", title="Text Analytics", icon="📈"),
    st.Page("pages/11_History.py", title="History", icon="🕒"),
    st.Page("pages/12_Profile.py", title="Developer Profile", icon="👨‍💻"),
    st.Page("pages/13_Contact.py", title="Contact Us", icon="✉️"),
])
pg.run()

st.divider()
st.markdown(f"<p style='text-align:center; color:#94a3b8; font-size:13px;'>© 2026 | Designed & Developed by <b>{DEVELOPER_NAME}</b> • {APP_TITLE}</p>", unsafe_allow_html=True)
''',
    "pages/1_Home.py": '''import streamlit as st
from config import APP_TITLE, APP_SUBTITLE
is_hi = st.session_state.get("lang_hindi", False)
st.markdown(f"<div class='hero-card'><h1>{'📰 न्यूज़ आर्टिकल टेक्स्ट समराइज़ेशन' if is_hi else '📰 ' + APP_TITLE}</h1><p>{APP_SUBTITLE}</p></div>", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
c1.info("**🤖 Transformer Engine**\\n\\nAbstractive summarization powered by Hugging Face BART-Large.")
c2.success("**🌐 Bilingual & Voice AI**\\n\\n1-click Hindi/English switch, voice mic, and audio briefing.")
c3.warning("**📊 Full Analytics & PDF**\\n\\nKeyword tags, sentiment tone, SQLite history, and PDF export.")
''',
    "pages/2_About.py": '''import streamlit as st
st.header("ℹ️ About the Project")
st.markdown("<div class='content-card'><b>News Article Text Summarization</b> built with Python, PyTorch, Hugging Face BART Transformers, SQLite, and Streamlit.</div>", unsafe_allow_html=True)
''',
    "pages/3_Login.py": '''import streamlit as st
from utils.authentication import authenticate_user
st.header("🔐 User Login")
if st.session_state.logged_in:
    st.success(f"Logged in as **{st.session_state.user_name}**")
else:
    with st.form("login"):
        em = st.text_input("Email")
        pw = st.text_input("Password", type="password")
        if st.form_submit_button("Login", type="primary", use_container_width=True):
            ok, res = authenticate_user(em, pw)
            if ok:
                st.session_state.logged_in = True; st.session_state.user_name = res; st.session_state.user_email = em.strip().lower(); st.rerun()
            else: st.error(res)
''',
    "pages/4_Sign_Up.py": '''import streamlit as st
from utils.authentication import register_user
st.header("📝 Create Account")
with st.form("signup"):
    nm = st.text_input("Full Name")
    em = st.text_input("Email")
    pw = st.text_input("Password (Min 6 chars + 1 number)", type="password")
    cpw = st.text_input("Confirm Password", type="password")
    if st.form_submit_button("Sign Up", type="primary", use_container_width=True):
        if pw != cpw: st.error("Passwords do not match.")
        else:
            ok, msg = register_user(nm, em, pw)
            st.success(msg) if ok else st.error(msg)
''',
    "pages/5_Dashboard.py": '''import streamlit as st
from utils.database import get_user_history
st.header("📊 User Dashboard")
if not st.session_state.logged_in: st.warning("Please Login first."); st.stop()
rows = get_user_history(st.session_state.user_email)
c1, c2, c3 = st.columns(3)
c1.metric("Active User", st.session_state.user_name)
c2.metric("Summaries Generated", len(rows))
c3.metric("Words Saved", sum((r[2]-r[3]) for r in rows) if rows else 0)
''',
    "pages/6_Summarizer.py": '''import streamlit as st
from models.summarizer import summarize_article
from models.translator import translate_content, generate_audio, recognize_voice
from utils.text_extraction import extract_from_url
from utils.keyword_extraction import get_keywords
from utils.analytics import calculate_metrics, analyze_tone
from utils.pdf_export import create_summary_pdf
from utils.database import save_history

is_hi = st.session_state.get("lang_hindi", False)
st.header("📰 न्यूज़ आर्टिकल समराइज़र" if is_hi else "📰 AI News Article Summarizer")
c1, c2, c3 = st.columns([1.4, 1, 1])
mode = c1.radio("Input:", ["Paste Text", "News URL", "Voice Mic"], horizontal=True)
fmt = c2.selectbox("Format:", ["Paragraph", "Bullet Points"])
max_w = c3.slider("Max Words:", 80, 300, 150)

title, text = "News Article", ""
if mode == "Paste Text": text = st.text_area("Paste Article:", height=200)
elif mode == "News URL":
    url = st.text_input("News URL:")
    if url:
        t, fetched, _ = extract_from_url(url)
        if t: title, text = t, fetched; st.success(title)
        else: st.error(fetched)
else:
    aud = st.audio_input("Speak article")
    if aud: text = st.text_area("Recognized Speech:", value=recognize_voice(aud), height=160)

if st.button("🚀 Generate Smart Summary", type="primary", use_container_width=True):
    if len(text.strip()) < 80: st.warning("Enter at least 80 characters.")
    else:
        with st.spinner("Generating summary..."):
            en_text = translate_content(text, 'en')
            summ_en = summarize_article(en_text, max_len=max_w)
            final_s = translate_content(summ_en, 'hi') if is_hi else summ_en
            keys = get_keywords(en_text)
            ow, sw, comp, _ = calculate_metrics(text, final_s)
            st.session_state.last_article = text; st.session_state.last_summary = final_s
            if st.session_state.logged_in: save_history(st.session_state.user_email, title, ow, sw, final_s)
            k1, k2, k3, k4 = st.columns(4)
            k1.metric("Original Words", ow); k2.metric("Summary Words", sw); k3.metric("Compression", f"{comp}%"); k4.metric("Tone", analyze_tone(en_text))
            st.markdown("".join([f"<span class='tag-badge'>#{k}</span>" for k in keys]), unsafe_allow_html=True)
            body = "<br>".join([f"• {s.strip()}" for s in final_s.split('। ' if is_hi else '. ') if s.strip()]) if fmt == "Bullet Points" else final_s
            st.markdown(f"<div class='content-card'>{body}</div>", unsafe_allow_html=True)
            a_col, p_col = st.columns([2, 1])
            with a_col: st.audio(generate_audio(final_s, 'hi' if is_hi else 'en'))
            with p_col:
                with open(create_summary_pdf(title, summ_en, keys), "rb") as f:
                    st.download_button("📥 Download PDF", f, "Summary.pdf", "application/pdf", use_container_width=True)
''',
    "pages/7_Translator.py": '''import streamlit as st
from models.translator import translate_content, generate_audio, recognize_voice
st.header("🌐 Bilingual Voice & Text Translator")
d = st.radio("Direction:", ["English to Hindi", "Hindi to English"], horizontal=True)
c1, c2 = st.columns(2)
with c1:
    mic = st.audio_input("Speak (Optional)")
    spoken = recognize_voice(mic, 'hi-IN' if "Hindi to" in d else 'en-US') if mic else ""
    src = st.text_area("Input:", value=spoken, height=180)
    run = st.button("Translate", type="primary", use_container_width=True)
with c2:
    if run and src.strip():
        tgt = 'hi' if "to Hindi" in d else 'en'
        out = translate_content(src, tgt)
        st.markdown(f"<div class='content-card'>{out}</div>", unsafe_allow_html=True)
        st.audio(generate_audio(out, tgt, "outputs/trans.mp3"))
''',
    "pages/8_Real_Time_News.py": '''import streamlit as st, feedparser
from models.summarizer import summarize_article
st.header("📡 Real-Time Live News")
topic = st.selectbox("Category:", ["TECHNOLOGY", "WORLD", "BUSINESS", "SCIENCE", "SPORTS"])
feed = feedparser.parse(f"https://google.com{topic}?hl=en-IN&gl=IN&ceid=IN:en")
for i, e in enumerate(feed.entries[:5]):
    with st.expander(f"📰 {e.title}"):
        st.markdown(f"[Read Full Story]({e.link})")
        if st.button("Summarize", key=f"n_{i}"): st.info(summarize_article(e.title, 15, 60))
''',
    "pages/9_Newspaper_Upload.py": '''import streamlit as st
from utils.text_extraction import extract_from_pdf
from models.summarizer import summarize_article
from utils.pdf_export import create_summary_pdf
from utils.keyword_extraction import get_keywords
st.header("📄 Newspaper PDF Upload")
up = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
if up:
    txt = extract_from_pdf(up) if up.name.endswith(".pdf") else up.read().decode("utf-8")
    st.success(f"Loaded {len(txt.split())} words")
    if st.button("Summarize Document", type="primary"):
        s = summarize_article(txt)
        st.markdown(f"<div class='content-card'>{s}</div>", unsafe_allow_html=True)
        with open(create_summary_pdf(up.name, s, get_keywords(txt)), "rb") as f:
            st.download_button("📥 Export PDF", f, "Newspaper_Summary.pdf", "application/pdf")
''',
    "pages/10_Text_Analytics.py": '''import streamlit as st, pandas as pd
from utils.keyword_extraction import get_keywords
from utils.analytics import calculate_metrics, analyze_tone
st.header("📈 Text Analytics")
orig, summ = st.session_state.get("last_article", ""), st.session_state.get("last_summary", "")
if not orig: st.info("Generate a summary first to see analytics.")
else:
    ow, sw, comp, ts = calculate_metrics(orig, summ)
    c1, c2, c3 = st.columns(3)
    c1.metric("Compression", f"{comp}%"); c2.metric("Time Saved", f"{ts} min"); c3.metric("Tone", analyze_tone(orig))
    st.bar_chart(pd.DataFrame({"Stage": ["Original", "Summary"], "Words": [ow, sw]}).set_index("Stage"))
    st.write("Keywords:", ", ".join(get_keywords(orig, 10)))
''',
    "pages/11_History.py": '''import streamlit as st
from utils.database import get_user_history
st.header("🕒 Summary History")
if not st.session_state.logged_in: st.warning("Please Login to view history.")
else:
    for r in get_user_history(st.session_state.user_email):
        with st.expander(f"📌 {r[1]} ({r[5]})"): st.write(r[4])
''',
    "pages/12_Profile.py": '''import streamlit as st
from config import DEVELOPER_NAME, APP_TITLE
st.header("👨‍💻 Developer Profile")
st.info(f"**Developer:** {DEVELOPER_NAME}\\n\\n**Project:** {APP_TITLE}\\n\\n**Tech Stack:** Python, PyTorch, BART Transformers, SQLite, Streamlit")
''',
    "pages/13_Contact.py": '''import streamlit as st
from utils.database import save_contact_message
st.header("✉️ Contact Us")
with st.form("contact"):
    n = st.text_input("Name"); e = st.text_input("Email"); m = st.text_area("Message")
    if st.form_submit_button("Send", type="primary") and n and e and m:
        save_contact_message(n, e, m); st.success("Message saved!")
'''
}

for path, content in pages.items():
    with open(path, "w") as f:
        f.write(content)
print("All 13 pages created!")
