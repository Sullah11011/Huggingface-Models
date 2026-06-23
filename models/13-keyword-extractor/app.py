import gradio as gr
from sklearn.feature_extraction.text import TfidfVectorizer

def extract(text, n):
    if len(text.split()) < 10:
        return {}
    vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", max_features=2000)
    X = vec.fit_transform([text])
    scores = zip(vec.get_feature_names_out(), X.toarray()[0])
    top = sorted(scores, key=lambda x: -x[1])[:int(n)]
    return {k: float(v) for k, v in top if v > 0}

demo = gr.Interface(
    fn=extract,
    inputs=[gr.Textbox(lines=8, label="Text"), gr.Slider(3, 15, value=8, step=1, label="How many")],
    outputs=gr.Label(label="Keywords"),
    title="🔑 Keyword Extractor",
    description="Surfaces the key terms and phrases in a document.",
)
demo.launch()
