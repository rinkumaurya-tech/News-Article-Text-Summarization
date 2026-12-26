import os
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr

def translate_content(text, target_lang='hi'):
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text[:4500])
    except Exception as e:
        return f"Translation Error: {e}"

def generate_audio(text, lang='en', filename="outputs/summary_audio.mp3"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    gTTS(text=text, lang=lang, slow=False).save(filename)
    return filename

def recognize_voice(audio_bytes, lang='en-US'):
    r = sr.Recognizer()
    try:
        with sr.AudioFile(audio_bytes) as src:
            return r.recognize_google(r.record(src), language=lang)
    except Exception:
        return "Could not recognize speech clearly."
