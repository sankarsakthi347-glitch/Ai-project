# AI Use

## Where AI is used
The application uses the Gemini API (Google Generative Language API) to phrase answers to student questions in a clear, friendly way.

## How AI is constrained (grounding)

To prevent hallucinated or unapproved information:

1. **Retrieval first:** the question is matched against `data/faq.md` using keyword matching (`faq.py`). If there is no confident match, the AI is **not** called and the app replies: `I do not know. Please contact the office.`
2. **Strict prompt:** when a match exists, `ai.py` sends a prompt that includes only the matched FAQ section's title and text and instructs the model:
   - answer using ONLY the approved FAQ content,
   - do not add facts/guesses not present in the FAQ,
   - reply with the unknown message if the FAQ content does not contain the answer.
3. **Low temperature:** the model is called with a low temperature (0.1) to reduce creative drift.
4. **Source shown:** the UI displays the FAQ section heading used, so users can see the source.

## Fallback (no-AI mode)

The app works without an AI key. When `GEMINI_API_KEY` is missing, or the API request fails/times out/returns an unusable response, `ai.generate_answer()` returns `None` and `service.py` falls back to the original FAQ text. This guarantees a correct, approved answer is still shown.

## Configuration

- `GEMINI_API_KEY` (required for AI phrasing; optional overall)
- `GEMINI_MODEL` (optional, default: `gemini-1.5-flash`)

Secrets are loaded from environment variables / `.env` (not committed) and are never exposed to the frontend or logs.

## Data privacy

- No personal student information is collected or stored.
- Questions are processed in-memory to produce a response. The app does not use a database.
- When AI is enabled, the question and the matched FAQ snippet are sent to the Gemini API to generate a response; avoid submitting personal data.
