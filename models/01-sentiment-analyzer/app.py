import gradio as gr
from transformers import pipeline

clf = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def analyze(text):
    if not text or not text.strip():
        return {}
    out = clf(text[:512])[0]
    label = out["label"].capitalize()
    return {label: float(out["score"]), ("Negative" if label=="Positive" else "Positive"): 1-float(out["score"])}

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(lines=4, label="Your text", placeholder="Type a sentence..."),
    outputs=gr.Label(num_top_classes=2, label="Sentiment"),
    title="😊 Sentiment Analyzer",
    description="Enter text to detect positive vs negative sentiment.",
    examples=["I absolutely love this product!", "This was the worst experience ever."],
)
demo.launch()
