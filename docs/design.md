# Design

## Architecture

The app is a small modular Flask application:

```
Browser (HTML/CSS/JS)
        |
        |  POST /ask (form)  or  POST /api/ask (JSON)
        v
     app.py  (routes, request parsing, HTTP status codes)
        |
        v
    service.py  (validation -> retrieval -> rate limit -> AI/fallback)
        |                 \
        v                  v
     faq.py              ai.py
 (load/match FAQ)    (Gemini API, grounded prompt)
        |
        v
    data/faq.md
```

## Request flow

1. User submits a question (UI form or JSON).
2. `app.py` extracts the question and a client key (IP) and calls `FAQService.answer_question()`.
3. `service.py`:
   - trims and validates input (non-empty, <= 300 chars),
   - finds the best matching FAQ section via `faq.find_best_faq()`,
   - if no confident match: returns the fixed unknown response (no AI call),
   - if matched: checks the rate limiter, then calls `ai.generate_answer()`,
   - if AI returns a usable answer: returns it with the FAQ source heading,
   - if AI is unavailable/fails: returns the original FAQ text as a safe fallback.
4. `app.py` renders the result in the UI or returns JSON.

## Grounding & safety

- The AI prompt includes **only** the matched FAQ title and text and explicitly instructs the model not to use outside knowledge.
- Unrelated questions are rejected before the AI call.
- The response always includes the `source` (FAQ section heading) when matched.
- API keys are read from environment variables (`GEMINI_API_KEY`); never hardcoded or logged.

## Error handling

- Empty input -> 400 with a friendly message.
- Too-long input -> 400 with a friendly message.
- Rate limit exceeded -> 429 with a friendly message.
- AI failure/missing key -> 200 with original FAQ text fallback (when matched).
- Unknown question -> 200 with the fixed "I do not know..." message.

## Frontend

- Server-rendered page (`index.html`) with progressive enhancement via `script.js`.
- Suggestion chips fill common questions.
- JS shows a loading indicator and performs basic client-side validation.
- Responsive layout: sidebar + main chat panel on desktop, stacked on mobile.

## Deployment

- Production server: `gunicorn app:app` (Render start command).
- Binds to `0.0.0.0` and respects `PORT` env var for platform compatibility.
- `/health` endpoint for health checks.
