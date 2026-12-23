"""Tests for Flask routes."""

import app as app_module


def configure_test_app(monkeypatch, max_requests: int = 10):
    """Configure the Flask app with a fresh service for isolated tests."""
    app_module.service = app_module.FAQService(
        faq_path=app_module.FAQ_PATH,
        rate_limiter=app_module.RateLimiter(max_requests=max_requests, window_seconds=60),
    )
    # Default to no-AI mode so tests are deterministic and do not need a real key.
    monkeypatch.setattr("service.generate_answer", lambda *args, **kwargs: None)
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def test_health_endpoint(monkeypatch):
    client = configure_test_app(monkeypatch)

    response = client.get("/health")

    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["faq_sections"] > 0


def test_api_ask_returns_answer_and_source(monkeypatch):
    client = configure_test_app(monkeypatch)

    response = client.post("/api/ask", json={"question": "What are the library timings?"})

    assert response.status_code == 200
    data = response.get_json()
    assert data["ok"] is True
    assert data["matched"] is True
    assert data["source"] == "Library"
    assert "8:30 AM" in data["answer"]


def test_api_ask_unknown_question(monkeypatch):
    client = configure_test_app(monkeypatch)

    response = client.post("/api/ask", json={"question": "Who won the cricket world cup?"})

    assert response.status_code == 200
    data = response.get_json()
    assert data["matched"] is False
    assert data["answer"] == "I do not know. Please contact the office."


def test_api_ask_empty_question(monkeypatch):
    client = configure_test_app(monkeypatch)

    response = client.post("/api/ask", json={"question": "   "})

    assert response.status_code == 400
    data = response.get_json()
    assert data["ok"] is False
    assert data["error"] == "empty_question"


def test_api_ask_long_question(monkeypatch):
    client = configure_test_app(monkeypatch)

    response = client.post("/api/ask", json={"question": "library " * 60})

    assert response.status_code == 400
    data = response.get_json()
    assert data["error"] == "question_too_long"


def test_api_ask_rate_limited(monkeypatch):
    client = configure_test_app(monkeypatch, max_requests=1)

    first = client.post("/api/ask", json={"question": "What are the library timings?"})
    second = client.post("/api/ask", json={"question": "What is the attendance rule?"})

    assert first.status_code == 200
    assert second.status_code == 429
    assert second.get_json()["error"] == "rate_limited"


def test_home_page_renders(monkeypatch):
    client = configure_test_app(monkeypatch)

    response = client.get("/")

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "College FAQ Helper" in html
    assert "Ask a question" in html
