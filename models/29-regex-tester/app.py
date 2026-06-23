import gradio as gr
import re

def test(pattern, text, ignorecase, multiline):
    if not pattern:
        return [], "Enter a pattern."
    flags = 0
    if ignorecase: flags |= re.IGNORECASE
    if multiline: flags |= re.MULTILINE
    try:
        rx = re.compile(pattern, flags)
    except re.error as e:
        return [], f"Invalid regex: {e}"
    out, last, count = [], 0, 0
    for m in rx.finditer(text):
        s, en = m.span()
        if s > last:
            out.append((text[last:s], None))
        out.append((text[s:en], "match"))
        last = en
        count += 1
    out.append((text[last:], None))
    return out, f"{count} match(es) found."

demo = gr.Interface(
    fn=test,
    inputs=[gr.Textbox(label="Regex pattern", value=r"\b\w+@\w+\.\w+\b"),
            gr.Textbox(lines=6, label="Test text", value="Contact a@b.com or hello@site.org"),
            gr.Checkbox(label="Ignore case"), gr.Checkbox(label="Multiline")],
    outputs=[gr.HighlightedText(label="Matches"), gr.Textbox(label="Status")],
    title="🔍 Regex Tester",
    description="Build and debug regular expressions interactively.",
)
demo.launch()
