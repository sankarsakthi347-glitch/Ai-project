"""Gemini AI integration.

This module sends a grounded prompt to the Gemini API. It returns None when the
API key is missing, the request fails, or the response is unusable, so the caller
can safely fall back to the approved FAQ text.
"""

from __future__ import annotations

import os
from typing import Any, Optional

import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
DEFAULT_MODEL = "gemini-1.5-flash"
UNKNOWN_REPLY = "I do not know. Please contact the office."


def _extract_text(payload: dict[str, Any]) -> Optional[str]:
    """Extract the first text part from a Gemini generateContent response."""
    candidates = payload.get("candidates") or []
    for candidate in candidates:
        content = candidate.get("content") or {}
        for part in content.get("parts") or []:
            text = part.get("text")
            if isinstance(text, str) and text.strip():
                return text.strip()
    return None


def build_prompt(question: str, faq_title: str, faq_text: str) -> str:
    """Build a strict prompt that forbids using information outside the FAQ."""
    return (
        "You are a college FAQ assistant. Answer the student's question using ONLY "
        "the approved FAQ content below. "
        "Do not add facts, guesses, dates, contacts, or policies that are not present. "
        "If the FAQ content does not contain the answer, reply exactly with: "
        f"{UNKNOWN_REPLY}\n\n"
        f"FAQ section: {faq_title}\n"
        f"FAQ content: {faq_text}\n\n"
        f"Student question: {question}\n\n"
        "Reply in 1 to 3 short sentences. Keep the answer clear and factual."
    )


def generate_answer(
    question: str,
    faq_title: str,
    faq_text: str,
    *,
    timeout: int = 15,
    session: requests.Session | None = None,
) -> Optional[str]:
    """Generate a grounded answer from Gemini.

    Returns:
        A cleaned answer string, or None if the API is unavailable/misconfigured.
    """
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    if not api_key:
        return None

    model = (os.getenv("GEMINI_MODEL") or DEFAULT_MODEL).strip() or DEFAULT_MODEL
    url = GEMINI_API_URL.format(model=model)
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": build_prompt(question, faq_title, faq_text)}],
            }
        ],
        "generationConfig": {
            "temperature": 0.1,
            "maxOutputTokens": 200,
        },
    }

    http = session or requests
    try:
        response = http.post(
            url,
            params={"key": api_key},
            json=payload,
            timeout=timeout,
        )
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    try:
        data = response.json()
    except ValueError:
        return None

    text = _extract_text(data)
    if not text:
        return None

    # Normalize whitespace for display.
    cleaned = " ".join(text.split())
    return cleaned[:1000]
