import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from config import MODEL_NAME

@st.cache_resource
def load_bart_model():
    return AutoTokenizer.from_pretrained(MODEL_NAME), AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
