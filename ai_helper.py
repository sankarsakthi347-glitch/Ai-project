import os
import requests
from dotenv import load_dotenv

load_dotenv()


def ask_ai(question):
    """Call Gemini API safely using .env key. Returns reply text or None on failure."""
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key:
        return None

    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

    try:
        reply = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/interactions",
            headers={"x-goog-api-key": key},
            json={
                "model": model,
                "input": (
                    "You are JARVIS, a helpful campus assistant for JJ College of "
                    "Engineering and Technology (JJCET). Answer briefly in 2-3 sentences. "
                    f"Question: {question}"
                ),
                "store": False,
            },
            timeout=20,
        )
        if reply.status_code != 200:
            return None

        data = reply.json()
        for step in data.get("steps", []):
            if step.get("type") == "model_output":
                for item in step.get("content", []):
                    if item.get("type") == "text":
                        return item.get("text", "").strip()
    except requests.RequestException:
        return None

    return None
