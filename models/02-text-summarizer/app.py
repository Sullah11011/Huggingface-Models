import gradio as gr
from transformers import pipeline

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

def summarize(text, max_len, min_len):
    if len(text.split()) < 30:
        return "Please paste a longer passage (30+ words)."
    out = summarizer(text[:3000], max_length=int(max_len), min_length=int(min_len), do_sample=False)
    return out[0]["summary_text"]

demo = gr.Interface(
    fn=summarize,
    inputs=[gr.Textbox(lines=10, label="Long text"),
            gr.Slider(40, 200, value=120, label="Max length"),
            gr.Slider(10, 80, value=30, label="Min length")],
    outputs=gr.Textbox(label="Summary"),
    title="📝 Text Summarizer",
    description="Paste an article and get a concise summary.",
)
demo.launch()
