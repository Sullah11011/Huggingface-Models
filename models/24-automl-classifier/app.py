import gradio as gr
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def train(file, target):
    if file is None or not target.strip():
        return "Upload a CSV and enter the target column name.", None
    df = pd.read_csv(file)
    if target not in df.columns:
        return f"Column '{target}' not found. Available: {list(df.columns)}", None
    X = pd.get_dummies(df.drop(columns=[target]).fillna(0))
    y = df[target]
    model = RandomForestClassifier(n_estimators=200, random_state=0)
    scores = cross_val_score(model, X, y, cv=5)
    model.fit(X, y)
    imp = pd.Series(model.feature_importances_, index=X.columns).nlargest(10)
    fig, ax = plt.subplots(figsize=(7, 4))
    imp[::-1].plot.barh(ax=ax, color="#8b5cf6")
    ax.set_title("Top feature importances")
    fig.tight_layout()
    return f"5-fold CV accuracy: {scores.mean():.3f} (±{scores.std():.3f})", fig

demo = gr.Interface(
    fn=train,
    inputs=[gr.File(type="filepath", label="Labelled CSV", file_types=[".csv"]),
            gr.Textbox(label="Target column name")],
    outputs=[gr.Textbox(label="Result"), gr.Plot(label="Feature importance")],
    title="🤖 AutoML Classifier",
    description="Train a baseline classifier on your own data in seconds.",
)
demo.launch()
