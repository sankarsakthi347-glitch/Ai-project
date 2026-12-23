"""Flask web application for the College FAQ Helper.

Endpoints:
- GET /       : Render the chat-style UI.
- POST /ask   : Handle form submissions from the UI.
- POST /api/ask : JSON API for programmatic access.
- GET /health : Health check endpoint.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from limiter import RateLimiter
from service import FAQService

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
FAQ_PATH = BASE_DIR / "data" / "faq.md"

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

# Shared service instance. FAQ is loaded once at startup.
service = FAQService(
    faq_path=FAQ_PATH,
    rate_limiter=RateLimiter(max_requests=10, window_seconds=60),
)


def _client_key() -> str:
    """Use the client IP as a simple rate-limit key."""
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or "local"


@app.get("/")
def index():
    """Render the homepage."""
    return render_template("index.html")


@app.post("/ask")
def ask_form():
    """Handle form-based question submission from the browser UI."""
    question = (request.form.get("question") or "").strip()
    result = service.answer_question(question, client_key=_client_key())
    status = 200
    if result.get("error") == "rate_limited":
        status = 429
    elif result.get("error") in {"empty_question", "question_too_long"}:
        status = 400
    return render_template("index.html", question=question, result=result), status


@app.post("/api/ask")
def api_ask():
    """JSON API for asking a question."""
    payload = request.get_json(silent=True)
    if payload is None:
        # Also accept form-encoded submissions for convenience.
        payload = request.form.to_dict() if request.form else {}
    question = (payload.get("question") or "").strip()
    result = service.answer_question(question, client_key=_client_key())

    status = 200
    if result.get("error") == "rate_limited":
        status = 429
    elif result.get("error") in {"empty_question", "question_too_long"}:
        status = 400
    return jsonify(result), status


@app.get("/health")
def health():
    """Simple health endpoint for deployment checks."""
    return jsonify({"status": "ok", "faq_sections": len(service.sections)})


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    # Bind 0.0.0.0 for Render/local container compatibility; debug is opt-in.
    app.run(host="0.0.0.0", port=port, debug=debug)
