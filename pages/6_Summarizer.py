import streamlit as st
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
