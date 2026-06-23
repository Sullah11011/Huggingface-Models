import gradio as gr
from transformers import pipeline

clf = pipeline("text-classification", model="unitary/toxic-bert", top_k=None)

def moderate(text):
    if not text.strip():
        return {}, "Enter text to screen."
    scores = clf(text[:512])[0]
    d = {s["label"]: float(s["score"]) for s in scores}
    flag = "⚠️ Flagged for review" if max(d.values()) > 0.5 else "✅ Looks clean"
    return d, flag

demo = gr.Interface(
    fn=moderate,
    inputs=gr.Textbox(lines=3, label="Text to screen"),
    outputs=[gr.Label(label="Toxicity signals"), gr.Textbox(label="Verdict")],
    title="🛡️ Content Moderation",
    description="A defensive helper to surface potentially harmful content for human review.",
)
demo.launch()
