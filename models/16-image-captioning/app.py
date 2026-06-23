import gradio as gr
from transformers import pipeline

cap = pipeline("image-to-text", model="nlpconnect/vit-gpt2-image-captioning")

def caption(img):
    if img is None:
        return "Upload an image."
    return cap(img)[0]["generated_text"].strip().capitalize()

demo = gr.Interface(
    fn=caption,
    inputs=gr.Image(type="pil", label="Image"),
    outputs=gr.Textbox(label="Caption"),
    title="🖼️ Image Captioning",
    description="Describe an image in words automatically.",
)
demo.launch()
