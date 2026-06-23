import gradio as gr
from transformers import pipeline

qa = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

def answer(context, question):
    if not context.strip() or not question.strip():
        return "Provide both a context and a question."
    out = qa(question=question, context=context)
    return f"{out['answer']}  (confidence {out['score']:.1%})"

demo = gr.Interface(
    fn=answer,
    inputs=[gr.Textbox(lines=8, label="Context"), gr.Textbox(label="Question")],
    outputs=gr.Textbox(label="Answer"),
    title="❓ Question Answering",
    description="Extractive QA over a passage you provide.",
    examples=[["The Eiffel Tower was completed in 1889 in Paris.", "When was the Eiffel Tower completed?"]],
)
demo.launch()
