import gradio as gr
from langdetect import detect_langs

NAMES = {"en":"English","fr":"French","de":"German","es":"Spanish","ar":"Arabic",
         "hi":"Hindi","ur":"Urdu","zh-cn":"Chinese","ja":"Japanese","ru":"Russian","it":"Italian"}

def detect(text):
    if not text.strip():
        return {}
    try:
        langs = detect_langs(text)
        return {NAMES.get(l.lang, l.lang): float(l.prob) for l in langs}
    except Exception:
        return {"unknown": 1.0}

demo = gr.Interface(
    fn=detect,
    inputs=gr.Textbox(lines=3, label="Text"),
    outputs=gr.Label(label="Detected language"),
    title="🗣️ Language Detector",
    description="Identifies the language of your input.",
    examples=["Bonjour tout le monde", "Hola, ¿cómo estás?", "Guten Tag"],
)
demo.launch()
