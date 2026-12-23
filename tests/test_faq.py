"""Tests for FAQ loading and matching."""

from pathlib import Path

from faq import find_best_faq, load_faq


def test_load_faq_reads_sections():
    sections = load_faq(Path("data/faq.md"))

    assert len(sections) >= 5
    titles = [section["title"] for section in sections]
    assert "Library" in titles
    assert "Exam Hall Ticket" in titles
    assert "Attendance" in titles
    assert all(section["text"].strip() for section in sections)


def test_find_best_faq_library_question():
    sections = load_faq("data/faq.md")
    match = find_best_faq("What are the library timings?", sections)

    assert match is not None
    assert match["title"] == "Library"
    assert "8:30 AM" in match["text"]


def test_find_best_faq_exam_hall_ticket_question():
    sections = load_faq("data/faq.md")
    match = find_best_faq("How can I get my exam hall ticket?", sections)

    assert match is not None
    assert match["title"] == "Exam Hall Ticket"
    assert "student portal" in match["text"].lower()


def test_find_best_faq_attendance_question():
    sections = load_faq("data/faq.md")
    match = find_best_faq("What is the attendance rule?", sections)

    assert match is not None
    assert match["title"] == "Attendance"
    assert "75 percent" in match["text"]


def test_find_best_faq_returns_none_for_unknown_question():
    sections = load_faq("data/faq.md")
    match = find_best_faq("Who won the cricket world cup?", sections)

    assert match is None


def test_find_best_faq_returns_none_for_empty_question():
    sections = load_faq("data/faq.md")

    assert find_best_faq("", sections) is None
    assert find_best_faq("   ", sections) is None
