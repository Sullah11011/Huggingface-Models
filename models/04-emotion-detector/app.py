import gradio as gr
from transformers import pipeline

clf = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", top_k=None)

def detect(text):
    if not text.strip():
        return {}
    scores = clf(text[:512])[0]
    return {s["label"]: float(s["score"]) for s in scores}

demo = gr.Interface(
    fn=detect,
    inputs=gr.Textbox(lines=3, label="Text"),
    outputs=gr.Label(num_top_classes=7, label="Emotions"),
    title="🎭 Emotion Detector",
    description="Predicts the emotional tone of a sentence.",
    examples=["I can't believe you did that, I'm so happy!", "I'm really scared about tomorrow."],
)
demo.launch()
