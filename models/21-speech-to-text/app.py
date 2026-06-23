import gradio as gr
from transformers import pipeline

asr = pipeline("automatic-speech-recognition", model="openai/whisper-base")

def transcribe(audio):
    if audio is None:
        return "Upload or record audio."
    return asr(audio)["text"].strip()

demo = gr.Interface(
    fn=transcribe,
    inputs=gr.Audio(type="filepath", label="Audio (record or upload)"),
    outputs=gr.Textbox(label="Transcript"),
    title="🎙️ Speech to Text",
    description="Whisper-powered transcription. Works with mic or file.",
)
demo.launch()
