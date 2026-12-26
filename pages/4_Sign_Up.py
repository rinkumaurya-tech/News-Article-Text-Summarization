import streamlit as st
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
