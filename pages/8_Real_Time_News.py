import streamlit as st, feedparser
from models.summarizer import summarize_article
st.header("📡 Real-Time Live News")
topic = st.selectbox("Category:", ["TECHNOLOGY", "WORLD", "BUSINESS", "SCIENCE", "SPORTS"])
feed = feedparser.parse(f"https://google.com{topic}?hl=en-IN&gl=IN&ceid=IN:en")
for i, e in enumerate(feed.entries[:5]):
    with st.expander(f"📰 {e.title}"):
        st.markdown(f"[Read Full Story]({e.link})")
        if st.button("Summarize", key=f"n_{i}"): st.info(summarize_article(e.title, 15, 60))
