import streamlit as st
from utils.database import get_user_history
st.header("📊 User Dashboard")
if not st.session_state.logged_in: st.warning("Please Login first."); st.stop()
rows = get_user_history(st.session_state.user_email)
c1, c2, c3 = st.columns(3)
c1.metric("Active User", st.session_state.user_name)
c2.metric("Summaries Generated", len(rows))
c3.metric("Words Saved", sum((r[2]-r[3]) for r in rows) if rows else 0)
