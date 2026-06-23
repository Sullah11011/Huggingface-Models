import gradio as gr
import hashlib

ALGOS = ["md5", "sha1", "sha256", "sha512"]

def hash_text(text, algo):
    if not text:
        return ""
    h = hashlib.new(algo)
    h.update(text.encode("utf-8"))
    return h.hexdigest()

def verify(text, algo, expected):
    actual = hash_text(text, algo)
    if not expected.strip():
        return "Enter a hash to compare."
    return "✅ Match" if actual.lower() == expected.strip().lower() else "❌ No match"

with gr.Blocks(title="Hash Tool") as demo:
    gr.Markdown("# #️⃣ Hash Generator & Verifier")
    with gr.Tab("Generate"):
        t = gr.Textbox(label="Text")
        a = gr.Dropdown(ALGOS, value="sha256", label="Algorithm")
        o = gr.Textbox(label="Hash")
        gr.Button("Generate").click(hash_text, [t, a], o)
    with gr.Tab("Verify"):
        t2 = gr.Textbox(label="Text")
        a2 = gr.Dropdown(ALGOS, value="sha256", label="Algorithm")
        e = gr.Textbox(label="Expected hash")
        o2 = gr.Textbox(label="Result")
        gr.Button("Verify").click(verify, [t2, a2, e], o2)

demo.launch()
