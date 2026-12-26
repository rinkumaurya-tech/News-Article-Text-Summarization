import streamlit as st
from utils.database import save_contact_message
st.header("✉️ Contact Us")
with st.form("contact"):
    n = st.text_input("Name"); e = st.text_input("Email"); m = st.text_area("Message")
    if st.form_submit_button("Send", type="primary") and n and e and m:
        save_contact_message(n, e, m); st.success("Message saved!")
