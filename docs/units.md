# Units (Module Breakdown)

## 1. Knowledge base (`data/faq.md`)
- Human-editable Markdown file containing approved FAQ sections.
- Source of truth for all answers.

## 2. FAQ module (`faq.py`)
- Loads and parses FAQ Markdown into structured sections.
- Performs keyword-based matching to find the best relevant section.
- Returns `None` when there is no confident match (to prevent guessing).

## 3. AI module (`ai.py`)
- Builds a strict, grounded prompt containing only the matched FAQ content.
- Calls the Gemini `generateContent` REST API.
- Returns `None` on any failure so the caller can fall back safely.
- Reads `GEMINI_API_KEY` and `GEMINI_MODEL` from environment.

## 4. Rate limiter (`limiter.py`)
- Simple in-memory per-client sliding-window limiter.
- Protects the AI endpoint from rapid repeated calls.

## 5. Service layer (`service.py`)
- Orchestrates validation, matching, rate limiting, AI call, and fallback.
- Produces a consistent response shape used by both UI and API.

## 6. Web app (`app.py`)
- Flask routes for UI, form submission, JSON API, and health check.
- Wires the service with the FAQ file and limiter.

## 7. Frontend (`templates/index.html`, `static/style.css`, `static/script.js`)
- Renders the chat-style interface.
- Provides loading state, character count, and suggestion chips.
- Displays the answer and its FAQ source heading.

## 8. Tests (`tests/`)
- Unit tests for FAQ parsing/matching and service behavior.
- Route tests for API and health endpoint.
- All tests mock AI so they run without network or secrets.

## 9. DevOps/docs
- `.env.example`, `.gitignore`, `README.md`, GitHub Actions workflow.
- Docs describing intent, requirements, design, and AI use.
