# 🤗 30 Hugging Face Spaces — Interactive AI & Tooling Demos

A portfolio of **30 ready-to-deploy [Gradio](https://gradio.app) apps** for the
[Hugging Face Spaces](https://huggingface.co/spaces) platform. Each folder is a **complete,
self-contained Space**: `app.py`, `requirements.txt`, and a `README.md` with the correct
Spaces YAML configuration. Just create a Space and upload the three files.

The set spans NLP, computer vision, audio, data/ML, and a cybersecurity-flavoured utilities
suite. Many run instantly on the **free CPU tier** (the pure-Python tools have no model
downloads at all); the transformer-based demos use small checkpoints so they fit the free tier.

---

## 📂 The 30 Spaces

### NLP / Text

| Space | What it does |
|-------|--------------|
| `01-sentiment-analyzer/` | 😊 Sentiment Analyzer |
| `02-text-summarizer/` | 📝 Text Summarizer |
| `03-ner-highlighter/` | 🏷️ Named Entity Recognition |
| `04-emotion-detector/` | 🎭 Emotion Detector |
| `05-question-answering/` | ❓ Question Answering |
| `06-word-predictor/` | 🔮 Masked Word Predictor |
| `07-zero-shot-classifier/` | 🎯 Zero-Shot Classifier |
| `08-content-moderation/` | 🛡️ Content Moderation |
| `09-translator/` | 🌍 Text Translator |
| `10-semantic-similarity/` | 🔗 Semantic Similarity |
| `11-language-detector/` | 🗣️ Language Detector |
| `12-readability-analyzer/` | 📖 Readability Analyzer |
| `13-keyword-extractor/` | 🔑 Keyword Extractor |
| `14-text-stats/` | 📊 Text Statistics |

### Vision / Audio

| Space | What it does |
|-------|--------------|
| `15-image-classifier/` | 🖼️ Image Classifier |
| `16-image-captioning/` | 📷 Image Captioning |
| `17-background-remover/` | ✂️ Background Remover |
| `18-color-palette/` | 🎨 Color Palette Extractor |
| `19-ascii-art/` | 🔡 ASCII Art Generator |
| `20-qr-generator/` | 🔳 QR Code Generator |
| `21-speech-to-text/` | 🎙️ Speech to Text |
| `22-text-to-speech/` | 🔊 Text to Speech |

### Data / ML

| Space | What it does |
|-------|--------------|
| `23-csv-data-profiler/` | 📈 CSV Data Profiler |
| `24-automl-classifier/` | 🤖 AutoML Classifier |
| `25-regression-explorer/` | 📉 Linear Regression Explorer |
| `26-data-visualizer/` | 📊 Data Visualizer |

### Cybersecurity / Utilities

| Space | What it does |
|-------|--------------|
| `27-password-strength/` | 🔐 Password Strength Analyzer |
| `28-hash-tool/` | #️⃣ Hash Generator & Verifier |
| `29-regex-tester/` | 🔍 Regex Tester |
| `30-encoding-toolkit/` | 🧰 Encoding Toolkit |

---

## ☁️ How to deploy each one

**Option A — Web UI (easiest):**
1. Go to https://huggingface.co/new-space → choose **Gradio** as the SDK.
2. In the new Space, click **Files → Add file → Upload files**.
3. Upload that project's `app.py`, `requirements.txt`, and `README.md`.
4. The Space builds automatically and goes live.

**Option B — Git push:**
```bash
git clone https://huggingface.co/spaces/<your-username>/<space-name>
cp 01-sentiment-analyzer/* <space-name>/
cd <space-name> && git add . && git commit -m "init" && git push
```

> The `README.md` in each folder contains the YAML frontmatter (`sdk: gradio`, `sdk_version`,
> `app_file`, etc.) that Spaces reads to configure the app — keep it as the Space's README.

---

## 🧪 Run any Space locally
```bash
cd 01-sentiment-analyzer
pip install gradio -r requirements.txt
python app.py
```

---

## 🗂️ Categories at a glance
- **NLP / Text** — sentiment, summarization, NER, emotion, QA, fill-mask, zero-shot, moderation, translation, similarity, language detection, readability, keywords, text stats.
- **Vision / Audio** — image classification, captioning, background removal, color palettes, ASCII art, QR codes, speech-to-text, text-to-speech.
- **Data / ML** — CSV profiler, AutoML classifier, regression explorer, data visualizer.
- **Cybersecurity / Utilities** — password strength, hashing, regex tester, encoding toolkit.

## 🧠 Models used & credits
These Spaces are **demos built on existing open models and libraries** — no model in this repo
was trained or fine-tuned here. Credit goes to the original authors on the Hugging Face Hub.

| Space | Pretrained model / library |
|-------|----------------------------|
| `01-sentiment-analyzer` | `distilbert-base-uncased-finetuned-sst-2-english` |
| `02-text-summarizer` | `sshleifer/distilbart-cnn-12-6` |
| `03-ner-highlighter` | `dslim/bert-base-NER` |
| `04-emotion-detector` | `j-hartmann/emotion-english-distilroberta-base` |
| `05-question-answering` | `distilbert-base-cased-distilled-squad` |
| `06-word-predictor` | `distilroberta-base` |
| `07-zero-shot-classifier` | `valhalla/distilbart-mnli-12-1` |
| `08-content-moderation` | `unitary/toxic-bert` |
| `09-translator` | `Helsinki-NLP/opus-mt-en-{ar,de,es,fr,hi}` |
| `10-semantic-similarity` | `sentence-transformers/all-MiniLM-L6-v2` |
| `11-language-detector` | `langdetect` library |
| `13-keyword-extractor` | scikit-learn |
| `15-image-classifier` | `google/vit-base-patch16-224` |
| `16-image-captioning` | `nlpconnect/vit-gpt2-image-captioning` |
| `17-background-remover` | `rembg` (U²-Net) |
| `21-speech-to-text` | `openai/whisper-base` |
| `22-text-to-speech` | `gTTS` |

The remaining Spaces (readability, text stats, colour palette, ASCII art, QR codes, data/ML
tools and security utilities) are plain Python with no pretrained model.

## ⚠️ Responsible use
The cybersecurity utilities are **defensive/educational**. The content-moderation Space is a
human-in-the-loop aid, not an automatic gatekeeper. Models may carry biases from their training data.

## 📄 License
MIT — free to use, modify, and deploy.
