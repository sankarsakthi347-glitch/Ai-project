"""Core business logic for the College FAQ Helper.

This module validates user input, finds the matching FAQ entry, applies rate
limiting, and asks the AI for a grounded response. If AI is unavailable or the
question is unrelated, it returns a safe fallback response.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional

from ai import generate_answer
from faq import find_best_faq, load_faq
from limiter import RateLimiter

MAX_QUESTION_LENGTH = 300
UNKNOWN_ANSWER = "I do not know. Please contact the office."
EMPTY_QUESTION_MESSAGE = "Please enter a college-related question."
TOO_LONG_MESSAGE = f"Please keep your question under {MAX_QUESTION_LENGTH} characters."
RATE_LIMIT_MESSAGE = "Too many requests right now. Please wait a moment and try again."


@dataclass
class FAQService:
    """Service that answers questions using approved FAQ content only."""

    faq_path: Path
    rate_limiter: RateLimiter
    max_question_length: int = MAX_QUESTION_LENGTH

    def __init__(
        self,
        faq_path: str | Path,
        rate_limiter: Optional[RateLimiter] = None,
        max_question_length: int = MAX_QUESTION_LENGTH,
    ) -> None:
        self.faq_path = Path(faq_path)
        self.rate_limiter = rate_limiter or RateLimiter(max_requests=8, window_seconds=60)
        self.max_question_length = max_question_length
        self._sections = load_faq(self.faq_path)

    @property
    def sections(self) -> list[dict[str, str]]:
        """Return the loaded FAQ sections."""
        return list(self._sections)

    def reload(self) -> None:
        """Reload FAQ data from disk."""
        self._sections = load_faq(self.faq_path)

    def answer_question(self, question: str, client_key: str = "global") -> Dict[str, object]:
        """Validate, retrieve, and answer a question safely."""
        cleaned = (question or "").strip()

        if not cleaned:
            return {
                "ok": False,
                "question": "",
                "answer": EMPTY_QUESTION_MESSAGE,
                "source": "Validation",
                "matched": False,
                "error": "empty_question",
            }

        if len(cleaned) > self.max_question_length:
            return {
                "ok": False,
                "question": cleaned,
                "answer": TOO_LONG_MESSAGE,
                "source": "Validation",
                "matched": False,
                "error": "question_too_long",
            }

        match = find_best_faq(cleaned, self._sections)
        if not match:
            return {
                "ok": True,
                "question": cleaned,
                "answer": UNKNOWN_ANSWER,
                "source": "No matching FAQ section",
                "matched": False,
                "error": None,
            }

        # Only rate-limit requests that will actually use the AI.
        if not self.rate_limiter.allow(client_key):
            return {
                "ok": False,
                "question": cleaned,
                "answer": RATE_LIMIT_MESSAGE,
                "source": match["title"],
                "matched": True,
                "error": "rate_limited",
            }

        ai_answer = generate_answer(cleaned, match["title"], match["text"])
        if ai_answer:
            return {
                "ok": True,
                "question": cleaned,
                "answer": ai_answer,
                "source": match["title"],
                "matched": True,
                "error": None,
            }

        # Safe fallback when AI is unavailable or fails.
        return {
            "ok": True,
            "question": cleaned,
            "answer": match["text"],
            "source": match["title"],
            "matched": True,
            "error": None,
            "fallback": True,
        }
