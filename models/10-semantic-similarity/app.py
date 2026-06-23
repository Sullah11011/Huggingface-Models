import gradio as gr
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def similarity(a, b):
    if not a.strip() or not b.strip():
        return "Enter two sentences."
    emb = model.encode([a, b], convert_to_tensor=True)
    score = float(util.cos_sim(emb[0], emb[1]))
    verdict = "very similar" if score > 0.7 else "somewhat similar" if score > 0.4 else "different"
    return f"Cosine similarity: {score:.3f}  →  {verdict}"

demo = gr.Interface(
    fn=similarity,
    inputs=[gr.Textbox(label="Sentence A"), gr.Textbox(label="Sentence B")],
    outputs=gr.Textbox(label="Result"),
    title="🔗 Semantic Similarity",
    description="How close in meaning are two sentences?",
    examples=[["A man is eating food.", "A person is having a meal."]],
)
demo.launch()
