from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from newspaper import Article
from gtts import gTTS
from collections import Counter
from deep_translator import GoogleTranslator
import speech_recognition as sr
import re

tokenizer = None
model = None

def load_model():
    global tokenizer, model
    if tokenizer is None or model is None:
        model_name = "facebook/bart-large-cnn"
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

def extract_text_from_url(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        return article.title, article.text, article.top_image
    except Exception as e:
        return None, f"Error extracting article from URL: {str(e)}", None

def translate_text(text, target_lang='en'):
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text[:4500])
    except Exception as e:
        return f"Translation Error: {str(e)}"

def generate_summary(text, min_len=50, max_len=150):
    tok, mod = load_model()
    inputs = tok([text[:3500]], max_length=1024, return_tensors="pt", truncation=True)
    summary_ids = mod.generate(
        inputs["input_ids"],
        num_beams=4,
        min_length=min_len,
        max_length=max_len,
        early_stopping=True
    )
    return tok.decode(summary_ids[0], skip_special_tokens=True)

def extract_keywords(text, top_n=6):
    stop_words = {
        'the', 'and', 'to', 'of', 'a', 'in', 'is', 'that', 'for', 'on', 'with',
        'as', 'are', 'it', 'by', 'at', 'from', 'be', 'this', 'an', 'was', 'have',
        'or', 'which', 'has', 'but', 'not', 'were', 'their', 'they', 'his', 'her',
        'will', 'would', 'can', 'about', 'into', 'more', 'said', 'says'
    }
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    filtered_words = [w for w in words if w not in stop_words]
    most_common = Counter(filtered_words).most_common(top_n)
    return [word.capitalize() for word, count in most_common]

def text_to_audio(text, lang='en', filename="summary_audio.mp3"):
    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(filename)
    return filename

def speech_to_text(audio_bytes, lang='en-US'):
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(audio_bytes) as source:
            audio_data = recognizer.record(source)
            return recognizer.recognize_google(audio_data, language=lang)
    except sr.UnknownValueError:
        return "Could not understand audio. Please speak clearly."
    except Exception as e:
        return f"Voice Recognition Error: {str(e)}"