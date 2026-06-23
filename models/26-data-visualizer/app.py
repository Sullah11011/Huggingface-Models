import gradio as gr
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def visualize(file, chart, xcol, ycol):
    if file is None:
        return None, "Upload a CSV."
    df = pd.read_csv(file)
    if xcol not in df.columns:
        return None, f"Columns available: {list(df.columns)}"
    fig, ax = plt.subplots(figsize=(7, 4))
    try:
        if chart == "Histogram":
            df[xcol].plot.hist(ax=ax, bins=20, color="#6366f1")
        elif chart == "Bar":
            df.groupby(xcol)[ycol].mean().plot.bar(ax=ax, color="#6366f1")
        elif chart == "Line":
            ax.plot(df[xcol], df[ycol], color="#6366f1")
        elif chart == "Scatter":
            ax.scatter(df[xcol], df[ycol], alpha=0.6, color="#6366f1")
        ax.set_xlabel(xcol); ax.set_ylabel(ycol)
        fig.tight_layout()
        return fig, "Rendered."
    except Exception as e:
        return None, f"Error: {e}"

demo = gr.Interface(
    fn=visualize,
    inputs=[gr.File(type="filepath", label="CSV", file_types=[".csv"]),
            gr.Dropdown(["Histogram", "Bar", "Line", "Scatter"], value="Scatter", label="Chart type"),
            gr.Textbox(label="X column"), gr.Textbox(label="Y column (not needed for Histogram)")],
    outputs=[gr.Plot(label="Chart"), gr.Textbox(label="Status")],
    title="📊 Data Visualizer",
    description="Flexible charting for your own CSV data.",
)
demo.launch()
