import streamlit as st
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
