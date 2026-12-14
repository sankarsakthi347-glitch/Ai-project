from pathlib import Path
from flask import Flask, render_template, request
from faq_reader import read_faq
from rules_bot import get_jarvis_reply

app = Flask(__name__)

FAQ_PATH = Path(__file__).resolve().parent / "data" / "faq.md"


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = "Ask JARVIS anything about JJCET (admissions, departments, library, hostel, bus, fees, exams, placement)."

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        answer = get_jarvis_reply(question)

    faq_sections = read_faq(FAQ_PATH) if FAQ_PATH.exists() else []

    return render_template(
        "index.html",
        question=question,
        answer=answer,
        faq_sections=faq_sections,
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)