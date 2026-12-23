"""Small manual smoke-test script for the running Flask app.

Usage:
    python try_api.py

It expects the app to be running locally on http://127.0.0.1:5000.
"""

from __future__ import annotations

import json

import requests

BASE_URL = "http://127.0.0.1:5000"


def main() -> None:
    health = requests.get(f"{BASE_URL}/health", timeout=10)
    print("GET /health:", health.status_code)
    print(json.dumps(health.json(), indent=2))

    sample_questions = [
        "What are the library timings?",
        "How do I get an exam hall ticket?",
        "What is the attendance rule?",
        "Who won the cricket world cup?",
    ]

    for question in sample_questions:
        response = requests.post(
            f"{BASE_URL}/api/ask",
            json={"question": question},
            timeout=15,
        )
        print(f"\nPOST /api/ask ({response.status_code}) -> {question}")
        print(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    main()
