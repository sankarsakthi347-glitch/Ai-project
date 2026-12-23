"""FAQ loading and retrieval helpers.

This module reads the approved FAQ knowledge base from a Markdown file and
selects the most relevant section for a user's question using simple keyword
matching. It does not use AI and does not invent answers.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Optional

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "to", "of", "in", "on", "at", "for", "from", "by", "with", "about",
    "how", "what", "when", "where", "who", "whom", "which", "why",
    "can", "could", "should", "would", "will", "shall", "may", "might",
    "do", "does", "did", "have", "has", "had", "i", "you", "my", "your",
    "we", "our", "they", "their", "it", "its", "this", "that", "these",
    "those", "and", "or", "but", "if", "so", "as", "into", "out", "up",
    "down", "me", "please", "tell", "get", "need", "know",
}

# Extra keyword hints make common student questions map reliably to the right FAQ.
TOPIC_KEYWORDS = {
    "Library": {"library", "book", "books", "reading", "journal", "timing", "timings", "open", "close"},
    "Library Fines": {"fine", "fines", "late", "lost", "penalty", "overdue"},
    "Exam Hall Ticket": {"exam", "exams", "hall", "ticket", "admit", "card", "portal"},
    "Attendance": {"attendance", "percent", "percentage", "eligible", "eligibility", "semester"},
    "Bus Pass": {"bus", "transport", "pass", "route"},
    "Hostel": {"hostel", "gate", "visitor", "visitors", "room", "stay"},
    "Bonafide Certificate": {"bonafide", "certificate", "office"},
    "Fees and Scholarships": {"fee", "fees", "scholarship", "payment", "receipt", "account", "accounts"},
    "Contact": {"contact", "phone", "email", "website", "number", "address"},
}


def _tokens(text: str) -> set[str]:
    """Return meaningful lowercase tokens from text."""
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return {word for word in words if len(word) >= 2 and word not in STOP_WORDS}


def load_faq(path: str | Path) -> List[Dict[str, str]]:
    """Load FAQ sections from a Markdown file.

    Each section starts with a '## ' heading. Lines until the next heading are
    joined as the section text.
    """
    faq_path = Path(path)
    if not faq_path.exists():
        return []

    sections: List[Dict[str, str]] = []
    for raw_line in faq_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            sections.append({"title": line[3:].strip(), "text": ""})
        elif line.startswith("# "):
            # Ignore the document title.
            continue
        elif sections and line:
            current = sections[-1]
            current["text"] = f"{current['text']} {line}".strip() if current["text"] else line

    return [section for section in sections if section.get("title") and section.get("text")]


def find_best_faq(question: str, sections: List[Dict[str, str]]) -> Optional[Dict[str, str]]:
    """Return the best matching FAQ section, or None when no strong match exists."""
    cleaned = (question or "").strip().lower()
    if not cleaned or not sections:
        return None

    question_words = _tokens(cleaned)
    if not question_words:
        return None

    best_section: Optional[Dict[str, str]] = None
    best_score = 0
    second_score = 0

    for section in sections:
        title = section.get("title", "")
        text = section.get("text", "")
        title_words = _tokens(title)
        body_words = _tokens(text)
        hint_words = TOPIC_KEYWORDS.get(title, set())

        score = 0
        title_lower = title.lower()
        if title_lower and (title_lower in cleaned or cleaned in title_lower):
            score += 8

        score += len(question_words & title_words) * 4
        score += len(question_words & hint_words) * 3
        score += len(question_words & body_words) * 1

        # Small boost for direct phrase hints in common questions.
        if "hall ticket" in cleaned and "hall ticket" in title_lower:
            score += 8
        if "attendance" in cleaned and "attendance" in title_lower:
            score += 8
        if "library" in cleaned and "library" in title_lower:
            score += 4

        if score > best_score:
            second_score = best_score
            best_score = score
            best_section = section
        elif score > second_score:
            second_score = score

    # Require a confident match to avoid answering unrelated questions.
    if best_section is None or best_score < 4:
        return None

    # Avoid weak ambiguous matches.
    if best_score < 6 and (best_score - second_score) < 2:
        return None

    matched = dict(best_section)
    matched["score"] = best_score
    return matched
