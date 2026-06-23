import gradio as gr
from transformers import pipeline

clf = pipeline("image-classification", model="google/vit-base-patch16-224")

def classify(img):
    if img is None:
        return {}
    out = clf(img)
    return {o["label"]: float(o["score"]) for o in out}

demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil", label="Upload an image"),
    outputs=gr.Label(num_top_classes=5, label="Predictions"),
    title="🖼️ Image Classifier",
    description="Upload a photo to see the top predicted categories.",
)
demo.launch()
