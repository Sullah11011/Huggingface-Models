import gradio as gr
from rembg import remove

def cut(img):
    if img is None:
        return None
    return remove(img)

demo = gr.Interface(
    fn=cut,
    inputs=gr.Image(type="pil", label="Input image"),
    outputs=gr.Image(type="pil", label="Background removed (PNG)"),
    title="✂️ Background Remover",
    description="Upload an image to get a transparent-background cutout.",
)
demo.launch()
