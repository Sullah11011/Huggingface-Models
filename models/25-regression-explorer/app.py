import gradio as gr
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def explore(slope, intercept, noise, n):
    rng = np.random.default_rng(0)
    x = np.linspace(0, 10, int(n))
    y = slope * x + intercept + rng.normal(0, noise, int(n))
    model = LinearRegression().fit(x.reshape(-1, 1), y)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(x, y, alpha=0.5, color="#14b8a6")
    ax.plot(x, model.predict(x.reshape(-1, 1)), color="#ef4444", lw=2)
    ax.set_title(f"Fit: y = {model.coef_[0]:.2f}x + {model.intercept_:.2f}  |  R² = {model.score(x.reshape(-1,1), y):.3f}")
    fig.tight_layout()
    return fig

demo = gr.Interface(
    fn=explore,
    inputs=[gr.Slider(-5, 5, value=2, label="True slope"),
            gr.Slider(-10, 10, value=1, label="True intercept"),
            gr.Slider(0, 10, value=2, label="Noise"),
            gr.Slider(20, 500, value=100, step=10, label="Sample size")],
    outputs=gr.Plot(label="Regression fit"),
    title="📉 Linear Regression Explorer",
    description="See how data and noise shape a least-squares fit.",
)
demo.launch()
