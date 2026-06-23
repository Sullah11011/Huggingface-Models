import gradio as gr
import math, re

COMMON = {"password", "123456", "qwerty", "admin", "letmein", "welcome", "iloveyou"}

def analyze(pw):
    if not pw:
        return "Enter a password to test."
    pool = 0
    if re.search(r"[a-z]", pw): pool += 26
    if re.search(r"[A-Z]", pw): pool += 26
    if re.search(r"[0-9]", pw): pool += 10
    if re.search(r"[^a-zA-Z0-9]", pw): pool += 32
    entropy = len(pw) * math.log2(pool) if pool else 0
    if pw.lower() in COMMON:
        verdict = "❌ Very weak — this is a commonly used password."
    elif entropy < 40:
        verdict = "🔴 Weak"
    elif entropy < 60:
        verdict = "🟠 Moderate"
    elif entropy < 80:
        verdict = "🟡 Strong"
    else:
        verdict = "🟢 Very strong"
    tips = []
    if len(pw) < 12: tips.append("use at least 12 characters")
    if not re.search(r"[A-Z]", pw): tips.append("add uppercase letters")
    if not re.search(r"[0-9]", pw): tips.append("add numbers")
    if not re.search(r"[^a-zA-Z0-9]", pw): tips.append("add symbols")
    tip_str = ("\nTips: " + ", ".join(tips)) if tips else "\nGreat — no obvious weaknesses."
    return f"{verdict}\nEstimated entropy: {entropy:.0f} bits\nLength: {len(pw)}{tip_str}"

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(label="Password to test", type="password"),
    outputs=gr.Textbox(label="Strength report"),
    title="🔐 Password Strength Analyzer",
    description="Educational, privacy-respecting password strength estimator. Nothing leaves your session.",
)
demo.launch()
