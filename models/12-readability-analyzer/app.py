import gradio as gr
import textstat

def analyze(text):
    if len(text.split()) < 5:
        return "Enter a few sentences."
    ease = textstat.flesch_reading_ease(text)
    grade = textstat.flesch_kincaid_grade(text)
    level = ("Very easy" if ease > 80 else "Easy" if ease > 60 else
             "Standard" if ease > 50 else "Difficult" if ease > 30 else "Very difficult")
    return (f"Flesch Reading Ease: {ease:.0f}  ({level})\n"
            f"Grade level: {grade:.1f}\n"
            f"Words: {textstat.lexicon_count(text)} | Sentences: {textstat.sentence_count(text)}\n"
            f"Avg syllables/word: {textstat.avg_syllables_per_word(text):.2f}")

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(lines=8, label="Your writing"),
    outputs=gr.Textbox(label="Readability report"),
    title="📖 Readability Analyzer",
    description="Check how accessible your text is.",
)
demo.launch()
