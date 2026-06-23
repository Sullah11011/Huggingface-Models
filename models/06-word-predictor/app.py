import gradio as gr
from transformers import pipeline

fill = pipeline("fill-mask", model="distilroberta-base")

def predict(text):
    if "[MASK]" not in text:
        return "Include a [MASK] token, e.g. 'Paris is the [MASK] of France.'"
    out = fill(text.replace("[MASK]", fill.tokenizer.mask_token))
    return {o["token_str"].strip(): float(o["score"]) for o in out}

demo = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(label="Sentence with [MASK]"),
    outputs=gr.Label(num_top_classes=5, label="Top predictions"),
    title="🔮 Masked Word Predictor",
    description="Type a sentence containing [MASK].",
    examples=["The capital of France is [MASK].", "I love eating [MASK] for breakfast."],
)
demo.launch()
