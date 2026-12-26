from models.model_loader import load_bart_model
from utils.preprocessing import clean_text

def summarize_article(text, min_len=40, max_len=150):
    tok, mod = load_bart_model()
    inputs = tok([clean_text(text)[:3500]], max_length=1024, return_tensors="pt", truncation=True)
    ids = mod.generate(inputs["input_ids"], num_beams=4, min_length=min_len, max_length=max_len, early_stopping=True)
    return tok.decode(ids[0], skip_special_tokens=True)
