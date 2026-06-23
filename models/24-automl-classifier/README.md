---
title: AutoML Classifier
emoji: 🤖
colorFrom: purple
colorTo: indigo
sdk: gradio
sdk_version: 4.44.1
app_file: app.py
pinned: false
license: mit
---

# 🤖 AutoML Classifier

Upload a labelled CSV, pick the target column, and train a Random Forest with cross-validated accuracy.

**Category:** Data / ML

## ▶️ Run locally
```bash
pip install gradio pandas scikit-learn matplotlib
python app.py
```

## ☁️ Deploy to Hugging Face Spaces
1. Create a new **Space** → SDK **Gradio**.
2. Upload `app.py`, `requirements.txt`, and this `README.md`.
3. The Space builds and goes live automatically.

*Part of a 30-project Hugging Face Spaces portfolio.*
