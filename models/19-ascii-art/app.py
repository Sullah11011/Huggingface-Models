import gradio as gr

CHARS = "@%#*+=-:. "

def to_ascii(img, width):
    if img is None:
        return ""
    img = img.convert("L")
    w, h = img.size
    ratio = h / w
    new_w = int(width)
    new_h = max(1, int(new_w * ratio * 0.5))
    img = img.resize((new_w, new_h))
    px = list(img.getdata())
    lines = []
    for row in range(new_h):
        line = ""
        for col in range(new_w):
            p = px[row * new_w + col]
            line += CHARS[min(len(CHARS) - 1, p * len(CHARS) // 256)]
        lines.append(line)
    return "\n".join(lines)

demo = gr.Interface(
    fn=to_ascii,
    inputs=[gr.Image(type="pil", label="Image"), gr.Slider(40, 150, value=90, step=5, label="Width")],
    outputs=gr.Textbox(label="ASCII art", lines=25),
    title="🔡 ASCII Art Generator",
    description="Convert any image to text art. Use a monospace font to view.",
)
demo.launch()
