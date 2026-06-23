import gradio as gr
from transformers import pipeline

clf = pipeline("zero-shot-classification", model="valhalla/distilbart-mnli-12-1")

def classify(text, labels):
    cats = [l.strip() for l in labels.split(",") if l.strip()]
    if not text.strip() or not cats:
        return {}
    out = clf(text, cats)
    return {l: float(s) for l, s in zip(out["labels"], out["scores"])}

demo = gr.Interface(
    fn=classify,
    inputs=[gr.Textbox(lines=3, label="Text"),
            gr.Textbox(label="Candidate labels (comma-separated)", value="technology, sports, politics, food")],
    outputs=gr.Label(label="Scores"),
    title="🎯 Zero-Shot Classifier",
    description="Define any labels and classify text without training.",
    examples=[["The new GPU doubles inference speed.", "technology, sports, politics, food"]],
)
demo.launch()
