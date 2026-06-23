import gradio as gr
import numpy as np
from sklearn.cluster import KMeans
from PIL import Image

def palette(img, k):
    if img is None:
        return None, ""
    arr = np.array(img.convert("RGB")).reshape(-1, 3)
    if len(arr) > 20000:
        idx = np.random.choice(len(arr), 20000, replace=False)
        arr = arr[idx]
    km = KMeans(n_clusters=int(k), n_init=10, random_state=0).fit(arr)
    colors = km.cluster_centers_.astype(int)
    counts = np.bincount(km.labels_)
    order = np.argsort(-counts)
    colors = colors[order]
    swatch = Image.new("RGB", (80 * len(colors), 80))
    for i, c in enumerate(colors):
        for x in range(80):
            for y in range(80):
                swatch.putpixel((i * 80 + x, y), tuple(int(v) for v in c))
    hexes = ", ".join("#%02x%02x%02x" % tuple(int(v) for v in c) for c in colors)
    return swatch, hexes

demo = gr.Interface(
    fn=palette,
    inputs=[gr.Image(type="pil", label="Image"), gr.Slider(2, 8, value=5, step=1, label="Colors")],
    outputs=[gr.Image(label="Palette"), gr.Textbox(label="Hex codes")],
    title="🎨 Color Palette Extractor",
    description="Pull the dominant colors out of any image.",
)
demo.launch()
