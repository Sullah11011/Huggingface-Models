import gradio as gr
import qrcode

def make_qr(data):
    if not data.strip():
        return None
    img = qrcode.make(data)
    return img.get_image() if hasattr(img, "get_image") else img

demo = gr.Interface(
    fn=make_qr,
    inputs=gr.Textbox(label="Text or URL", placeholder="https://huggingface.co"),
    outputs=gr.Image(type="pil", label="QR code"),
    title="🔳 QR Code Generator",
    description="Enter any text or link to generate a QR code.",
    examples=["https://huggingface.co", "Hello from a Hugging Face Space!"],
)
demo.launch()
