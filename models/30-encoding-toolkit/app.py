import gradio as gr
import base64, urllib.parse, binascii

def convert(text, mode):
    if not text:
        return ""
    try:
        if mode == "Base64 encode":
            return base64.b64encode(text.encode()).decode()
        if mode == "Base64 decode":
            return base64.b64decode(text.encode()).decode("utf-8", "replace")
        if mode == "URL encode":
            return urllib.parse.quote(text)
        if mode == "URL decode":
            return urllib.parse.unquote(text)
        if mode == "Hex encode":
            return text.encode().hex()
        if mode == "Hex decode":
            return bytes.fromhex(text).decode("utf-8", "replace")
    except (binascii.Error, ValueError) as e:
        return f"Error: {e}"
    return ""

demo = gr.Interface(
    fn=convert,
    inputs=[gr.Textbox(lines=4, label="Input"),
            gr.Dropdown(["Base64 encode", "Base64 decode", "URL encode", "URL decode", "Hex encode", "Hex decode"],
                        value="Base64 encode", label="Operation")],
    outputs=gr.Textbox(lines=4, label="Output"),
    title="🧰 Encoding Toolkit",
    description="Quick Base64 / URL / hex conversions.",
    examples=[["Hello World", "Base64 encode"], ["SGVsbG8gV29ybGQ=", "Base64 decode"]],
)
demo.launch()
