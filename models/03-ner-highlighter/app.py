import gradio as gr
from transformers import pipeline

ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

def tag(text):
    if not text.strip():
        return []
    ents = ner(text)
    out, last = [], 0
    for e in ents:
        s, en = e["start"], e["end"]
        if s > last:
            out.append((text[last:s], None))
        out.append((text[s:en], e["entity_group"]))
        last = en
    out.append((text[last:], None))
    return out

demo = gr.Interface(
    fn=tag,
    inputs=gr.Textbox(lines=4, label="Text"),
    outputs=gr.HighlightedText(label="Entities"),
    title="🏷️ Named Entity Recognition",
    description="Detects PER (person), ORG (organization), LOC (location), MISC.",
    examples=["Sundar Pichai is the CEO of Google, based in California."],
)
demo.launch()
