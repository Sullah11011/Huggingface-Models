import gradio as gr
from gtts import gTTS
import tempfile

LANGS = {"English": "en", "French": "fr", "Spanish": "es", "German": "de", "Hindi": "hi", "Arabic": "ar"}

def speak(text, lang):
    if not text.strip():
        return None
    path = tempfile.mktemp(suffix=".mp3")
    gTTS(text=text, lang=LANGS[lang]).save(path)
    return path

demo = gr.Interface(
    fn=speak,
    inputs=[gr.Textbox(lines=3, label="Text"),
            gr.Dropdown(list(LANGS.keys()), value="English", label="Voice language")],
    outputs=gr.Audio(type="filepath", label="Speech"),
    title="🔊 Text to Speech",
    description="Type text and hear it spoken aloud.",
    examples=[["Welcome to my Hugging Face Space!", "English"]],
)
demo.launch()
