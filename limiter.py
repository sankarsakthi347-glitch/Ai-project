"""Simple in-memory rate limiter for AI requests.

The limiter protects the AI endpoint from rapid repeated calls. It is intentionally
small and dependency-free so it works in local development and simple deployments.
"""

from __future__ import annotations

import threading
import time
from collections import deque
from typing import Deque, Dict


class RateLimiter:
    """Allow up to max_requests per window_seconds for a given key."""

    def __init__(self, max_requests: int = 8, window_seconds: int = 60):
        if max_requests < 1:
            raise ValueError("max_requests must be at least 1")
        if window_seconds < 1:
            raise ValueError("window_seconds must be at least 1")
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: Dict[str, Deque[float]] = {}
        self._lock = threading.Lock()

    def allow(self, key: str, now: float | None = None) -> bool:
        """Return True when the request is allowed for the key."""
        current = time.time() if now is None else now
        bucket_key = key or "global"
        cutoff = current - self.window_seconds

        with self._lock:
            bucket = self._hits.setdefault(bucket_key, deque())
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()

            if len(bucket) >= self.max_requests:
                return False

            bucket.append(current)
            return True

    def reset(self) -> None:
        """Clear stored request history (useful for tests)."""
        with self._lock:
            self._hits.clear()
