import streamlit as st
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
