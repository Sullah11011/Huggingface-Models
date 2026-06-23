import gradio as gr
from transformers import pipeline

MODELS = {
    "French": "Helsinki-NLP/opus-mt-en-fr",
    "German": "Helsinki-NLP/opus-mt-en-de",
    "Spanish": "Helsinki-NLP/opus-mt-en-es",
    "Arabic": "Helsinki-NLP/opus-mt-en-ar",
    "Hindi": "Helsinki-NLP/opus-mt-en-hi",
}
_cache = {}

def translate(text, lang):
    if not text.strip():
        return ""
    if lang not in _cache:
        _cache[lang] = pipeline("translation", model=MODELS[lang])
    return _cache[lang](text)[0]["translation_text"]

demo = gr.Interface(
    fn=translate,
    inputs=[gr.Textbox(lines=3, label="English text"),
            gr.Dropdown(list(MODELS.keys()), value="French", label="Target language")],
    outputs=gr.Textbox(label="Translation"),
    title="🌍 Text Translator",
    description="English → French / German / Spanish / Arabic / Hindi.",
    examples=[["Good morning, how are you?", "French"]],
)
demo.launch()
