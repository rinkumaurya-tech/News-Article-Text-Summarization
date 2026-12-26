import streamlit as st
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
