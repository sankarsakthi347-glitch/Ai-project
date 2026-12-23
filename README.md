# College FAQ Helper

College FAQ Helper is a professional, AI-powered web application that answers common college-related questions using an approved FAQ knowledge base. It is designed to be safe and reliable: the assistant only responds from FAQ content, shows which FAQ section was used, and refuses unrelated questions.

## Project overview

Students often ask the same questions about library timings, hall tickets, attendance, certificates, transport, and hostel rules. This app provides a clean chat-style interface where a student can ask a question and receive a grounded answer.

Key safety behavior:
- Answers are grounded in `data/faq.md` (the approved knowledge base).
- The UI displays the FAQ section heading used for the answer.
- Unrelated questions get: `I do not know. Please contact the office.`
- The app never invents college information.
- If the Gemini API is unavailable (or no API key is configured), the app falls back to displaying the original FAQ text.

## Features

- Modern responsive dashboard/chat UI (dark blue/purple glassmorphism theme)
- Flask web app with form and JSON API
- Keyword-based FAQ retrieval from a Markdown knowledge base
- Gemini API integration for grounded answer phrasing
- Strict guardrails: no answer outside retrieved FAQ content
- Unknown-question rejection before calling the AI
- Input validation (empty input and 300-character limit)
- Simple in-memory AI rate limiting
- Graceful fallback to original FAQ text when AI fails or is not configured
- Health check endpoint for deployment monitoring
- Automated tests with Pytest
- GitHub Actions CI workflow
- Render-ready configuration (Gunicorn)

## Technologies

- **Python 3.13+**
- **Flask 3.1.3** (web framework)
- **HTML5 / CSS3 / JavaScript** (frontend)
- **Gemini API** (AI responses, via REST `generateContent` endpoint)
- **python-dotenv** (environment variable loading)
- **Requests** (HTTP client)
- **Pytest** (testing)
- **Gunicorn** (production WSGI server)
- **GitHub Actions** (CI)
- **Render** (deployment target)

## Project structure

```text
college-faq-helper/
├── app.py                 # Flask app, routes (/ , /ask, /api/ask, /health)
├── service.py             # Core logic: validation, retrieval, AI/fallback decision
├── faq.py                 # FAQ loader and keyword-based matcher
├── ai.py                  # Gemini API client (grounded prompt)
├── limiter.py             # Simple in-memory rate limiter
├── try_api.py             # Manual smoke-test script for the running API
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment variables (no real secrets)
├── .gitignore             # Ignores .env, venv, caches, etc.
├── README.md              # This file
├── data/
│   └── faq.md             # Approved FAQ knowledge base (edit this to update answers)
├── templates/
│   └── index.html         # Main UI template
├── static/
│   ├── style.css          # Styles (responsive, glassmorphism theme)
│   └── script.js          # Small UI enhancements (loading, validation, chips)
├── tests/
│   ├── test_faq.py        # Tests for FAQ loading and matching
│   ├── test_service.py    # Tests for service logic and fallbacks
│   └── test_app.py        # Tests for Flask endpoints
├── docs/
│   ├── intent.md          # Project intent
│   ├── requirements.md    # Functional/non-functional requirements
│   ├── units.md           # Module breakdown
│   ├── design.md          # Design and data flow
│   └── ai-use.md          # How AI is used safely
└── .github/
    └── workflows/
        └── tests.yml      # CI workflow to run pytest
```

## Setup and run locally

### 1. Prerequisites
- Python 3.13+ installed (`python --version`)
- (Optional) A Gemini API key from Google AI Studio

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy the example file and add your key:

```powershell
Copy-Item .env.example .env
```

Then edit `.env`:
```env
GEMINI_API_KEY=your_real_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
FLASK_DEBUG=0
PORT=5000
```

> **Important:** Never commit your real `.env` file or API key. The `.gitignore` already excludes `.env`.

### 5. Run the app
```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

The app **works without a Gemini API key**. In that case it will display the original FAQ text as the answer (safe fallback).

## Running tests

Run the full test suite with:

```bash
python -m pytest -q
```

The tests do not call the real Gemini API; they mock AI responses and cover:
- FAQ loading and matching (library, hall ticket, attendance)
- Unknown question handling
- Empty and long input validation
- AI-unavailable fallback to FAQ text
- API response structure and status codes
- Health endpoint

## API usage

### `POST /api/ask`
Request (JSON):
```json
{ "question": "What are the library timings?" }
```

Response (JSON):
```json
{
  "ok": true,
  "question": "What are the library timings?",
  "answer": "The college library is open Monday to Saturday from 8:30 AM to 6:00 PM. ...",
  "source": "Library",
  "matched": true,
  "error": null
}
```

### `GET /health`
Returns service status and the number of loaded FAQ sections.

### Manual smoke test
With the app running locally:
```bash
python try_api.py
```

## Configuring the Gemini API

1. Create an API key in Google AI Studio.
2. Put it in `.env` as `GEMINI_API_KEY=...`.
3. (Optional) set `GEMINI_MODEL` (default: `gemini-1.5-flash`).

The app sends a strict prompt that includes only the matched FAQ section and instructs the model to answer only from that content. If the API call fails, times out, returns an error, or the key is missing, the app returns the original FAQ text instead.

## Deployment (Render)

1. Push the project to a GitHub repository.
2. In Render, create a new **Web Service** connected to the repo.
3. Settings:
   - **Runtime:** Python
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `gunicorn app:app`
4. Add environment variables in Render dashboard:
   - `GEMINI_API_KEY` = your key (optional but recommended)
   - `GEMINI_MODEL` = `gemini-1.5-flash` (optional)
5. Deploy. The `/health` endpoint can be used for health checks.

## Customizing the FAQ

Edit `data/faq.md`. Each section uses this format:

```md
## Section Heading
Answer text goes here on one or more lines.
```

Restart the app after changes (the FAQ is loaded at startup).

## Limitations

- Answers are limited to what is written in `data/faq.md`.
- Keyword matching is simple (no vector database/embeddings). Very unusual phrasing may not match.
- Rate limiting is in-memory (resets on restart and is per-process).
- No user accounts, no database, and no personal data collection.
- The AI is used only to phrase answers based on retrieved FAQ text; it is not a general chatbot.
- For official or personal matters, students should contact the college office.

## Safety notes

- No secrets in source code or frontend.
- `.env` is ignored by git.
- User input is validated and length-limited.
- AI errors are handled safely with a fallback response.
