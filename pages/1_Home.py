import streamlit as st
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
