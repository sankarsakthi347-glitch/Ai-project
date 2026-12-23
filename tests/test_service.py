"""Tests for the FAQ service logic."""

from limiter import RateLimiter
from service import FAQService, EMPTY_QUESTION_MESSAGE, TOO_LONG_MESSAGE, UNKNOWN_ANSWER


def make_service(max_requests: int = 10) -> FAQService:
    return FAQService(
        faq_path="data/faq.md",
        rate_limiter=RateLimiter(max_requests=max_requests, window_seconds=60),
    )


def test_service_answers_library_question_with_fallback_when_ai_unavailable(monkeypatch):
    """When AI returns None, the service should fall back to FAQ text."""
    monkeypatch.setattr("service.generate_answer", lambda *args, **kwargs: None)
    service = make_service()

    result = service.answer_question("What are the library timings?")

    assert result["ok"] is True
    assert result["matched"] is True
    assert result["source"] == "Library"
    assert "8:30 AM" in result["answer"]
    assert result.get("fallback") is True


def test_service_answers_with_ai_when_available(monkeypatch):
    monkeypatch.setattr(
        "service.generate_answer",
        lambda question, title, text: "The library is open from 8:30 AM to 6:00 PM, Monday to Saturday.",
    )
    service = make_service()

    result = service.answer_question("When is the library open?")

    assert result["ok"] is True
    assert result["matched"] is True
    assert result["source"] == "Library"
    assert "8:30 AM" in result["answer"]
    assert "fallback" not in result


def test_service_rejects_unknown_question_before_ai(monkeypatch):
    called = {"count": 0}

    def fake_ai(*args, **kwargs):
        called["count"] += 1
        return "Should not be called"

    monkeypatch.setattr("service.generate_answer", fake_ai)
    service = make_service()

    result = service.answer_question("Who is the prime minister?")

    assert result["ok"] is True
    assert result["matched"] is False
    assert result["answer"] == UNKNOWN_ANSWER
    assert result["source"] == "No matching FAQ section"
    assert called["count"] == 0


def test_service_rejects_empty_input():
    service = make_service()

    result = service.answer_question("   ")

    assert result["ok"] is False
    assert result["error"] == "empty_question"
    assert result["answer"] == EMPTY_QUESTION_MESSAGE


def test_service_rejects_long_input():
    service = make_service()
    long_question = "library " * 50  # > 300 chars

    result = service.answer_question(long_question)

    assert result["ok"] is False
    assert result["error"] == "question_too_long"
    assert result["answer"] == TOO_LONG_MESSAGE


def test_service_rate_limits_ai_requests(monkeypatch):
    monkeypatch.setattr("service.generate_answer", lambda *args, **kwargs: "ok")
    service = make_service(max_requests=2)

    first = service.answer_question("What are the library timings?", client_key="test-client")
    second = service.answer_question("What is the attendance rule?", client_key="test-client")
    third = service.answer_question("How do I get a bus pass?", client_key="test-client")

    assert first["ok"] is True
    assert second["ok"] is True
    assert third["ok"] is False
    assert third["error"] == "rate_limited"
    assert "Too many requests" in third["answer"]


def test_service_answers_exam_hall_ticket(monkeypatch):
    monkeypatch.setattr("service.generate_answer", lambda *args, **kwargs: None)
    service = make_service()

    result = service.answer_question("Where do I download the hall ticket?")

    assert result["matched"] is True
    assert result["source"] == "Exam Hall Ticket"


def test_service_answers_attendance(monkeypatch):
    monkeypatch.setattr("service.generate_answer", lambda *args, **kwargs: None)
    service = make_service()

    result = service.answer_question("How much attendance is required?")

    assert result["matched"] is True
    assert result["source"] == "Attendance"
