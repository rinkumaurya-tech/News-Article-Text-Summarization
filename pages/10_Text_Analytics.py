import streamlit as st, pandas as pd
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
