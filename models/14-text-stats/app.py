import gradio as gr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import re
from collections import Counter

STOP = set("the a an and or but of to in on for with is are was were be this that it as at by".split())

def stats(text):
    words = re.findall(r"[a-zA-Z']+", text.lower())
    sentences = re.split(r"[.!?]+", text)
    chars = len(text)
    n_words = len(words)
    reading_min = max(1, round(n_words / 200))
    report = (f"Characters: {chars}\nWords: {n_words}\n"
              f"Sentences: {len([s for s in sentences if s.strip()])}\n"
              f"Unique words: {len(set(words))}\n"
              f"Est. reading time: ~{reading_min} min")
    common = Counter(w for w in words if w not in STOP and len(w) > 2).most_common(10)
    fig, ax = plt.subplots(figsize=(6, 3))
    if common:
        ax.barh([w for w, _ in common][::-1], [c for _, c in common][::-1], color="#6366f1")
        ax.set_title("Top words")
    fig.tight_layout()
    return report, fig

demo = gr.Interface(
    fn=stats,
    inputs=gr.Textbox(lines=10, label="Paste text"),
    outputs=[gr.Textbox(label="Summary"), gr.Plot(label="Word frequency")],
    title="📊 Text Statistics",
    description="Counts, reading time, and a word-frequency chart.",
)
demo.launch()
