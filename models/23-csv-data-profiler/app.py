import gradio as gr
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def profile(file):
    if file is None:
        return None, None, "Upload a CSV file."
    df = pd.read_csv(file)
    desc = df.describe(include="all").T.reset_index().rename(columns={"index": "column"})
    desc = desc.fillna("").astype(str)
    miss = df.isna().sum()
    fig, ax = plt.subplots(figsize=(7, 3))
    num = df.select_dtypes("number")
    if num.shape[1] > 0:
        num.iloc[:, 0].dropna().hist(ax=ax, bins=20, color="#0ea5e9")
        ax.set_title(f"Distribution of '{num.columns[0]}'")
    else:
        ax.text(0.5, 0.5, "No numeric columns", ha="center")
    fig.tight_layout()
    info = (f"Rows: {len(df)} | Columns: {df.shape[1]}\n"
            f"Total missing values: {int(miss.sum())}\n"
            f"Numeric columns: {num.shape[1]}")
    return desc, fig, info

demo = gr.Interface(
    fn=profile,
    inputs=gr.File(type="filepath", label="CSV file", file_types=[".csv"]),
    outputs=[gr.Dataframe(label="Summary statistics"), gr.Plot(label="Distribution"), gr.Textbox(label="Overview")],
    title="📈 CSV Data Profiler",
    description="Quick exploratory data analysis for any CSV.",
)
demo.launch()
