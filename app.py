from pathlib import Path
from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from faq_reader import read_faq
from rules_bot import TOPICS_MENU, get_jarvis_reply

app = Flask(__name__)
app.secret_key = "jjcet-jarvis-dev-key"

FAQ_PATH = Path(__file__).resolve().parent / "data" / "faq.md"


@app.route("/", methods=["GET", "POST"])
def home():
    if "history" not in session:
        session["history"] = []

    question = ""
    answer = "Ask JARVIS anything about JJCET (admissions, departments, library, hostel, bus, fees, exams, placement)."

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        answer = get_jarvis_reply(question)
        history = list(session["history"])
        history.append({"question": question, "answer": answer})
        session["history"] = history[-10:]
        session.modified = True

    faq_sections = read_faq(FAQ_PATH) if FAQ_PATH.exists() else []

    return render_template(
        "index.html",
        question=question,
        answer=answer,
        history=session["history"],
        topics_menu=TOPICS_MENU,
        faq_sections=faq_sections,
    )


@app.route("/clear", methods=["POST"])
def clear_history():
    session.pop("history", None)
    return redirect(url_for("home"))


@app.route("/api/ask", methods=["POST"])
def api_ask():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()
    reply = get_jarvis_reply(question)
    return jsonify({"question": question, "reply": reply})


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
