# Requirements

## Functional requirements

1. **FAQ knowledge base**
   - Store approved FAQ content in `data/faq.md`.
   - Each FAQ item has a heading and answer text.

2. **Question answering**
   - Accept a student's question from the web UI and from a JSON API.
   - Match the question to the most relevant FAQ section using keyword matching.
   - Display the FAQ section heading used for the answer.

3. **AI-assisted responses**
   - Use the Gemini API to generate a clear, grounded response.
   - The AI must only use the retrieved FAQ content.
   - If the question is unrelated to the FAQ, reply exactly: `I do not know. Please contact the office.`

4. **Fallback behavior**
   - If the AI API is unavailable, missing, or errors, display the original FAQ text.

5. **Validation and safety**
   - Reject empty questions with a friendly message.
   - Enforce a 300-character maximum question length.
   - Rate-limit AI-backed requests.

6. **Web interface**
   - Modern, responsive, professional UI.
   - Chat-style question/answer display.
   - Loading indicator while processing.
   - Display answer and FAQ source heading.
   - Friendly error/unknown-question messages.

7. **Endpoints**
   - `GET /` - homepage UI.
   - `POST /ask` - form submission.
   - `POST /api/ask` - JSON API.
   - `GET /health` - health check.

## Non-functional requirements

- Python 3.13+ and Flask 3.1.3.
- No database.
- No personal student data collection.
- No hardcoded secrets; API key loaded from environment/.env.
- Automated tests with Pytest.
- CI with GitHub Actions.
- Deployable on Render with Gunicorn.
- Beginner-friendly, modular code.
