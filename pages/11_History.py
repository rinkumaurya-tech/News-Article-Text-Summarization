import streamlit as st
from utils.database import get_user_history
st.header("🕒 Summary History")
if not st.session_state.logged_in: st.warning("Please Login to view history.")
else:
    for r in get_user_history(st.session_state.user_email):
        with st.expander(f"📌 {r[1]} ({r[5]})"): st.write(r[4])
