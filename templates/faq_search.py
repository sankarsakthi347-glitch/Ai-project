@'
import re
from faq_reader import read_faq


def _tokens(text):
    """Extract lowercase words of length 2 or more."""
    return set(re.findall(r"[a-z0-9]+", (text or "").lower()))


def search_faq(question, faq_path="data/faq.md"):
    """Find the best matching section from approved FAQ data."""
    q = (question or "").strip().lower()
    if not q:
        return None

    sections = read_faq(faq_path)
    q_words = {w for w in _tokens(q) if len(w) >= 3}
    if not q_words:
        q_words = _tokens(q)

    best_section = None
    best_score = 0

    for section in sections:
        title = section.get("title", "")
        text = section.get("text", "")
        title_words = _tokens(title)
        body_words = _tokens(text)

        score = 0
        if title.lower() in q or q in title.lower():
            score += 5

        score += len(q_words & title_words) * 3
        score += len(q_words & body_words) * 1

        if score > best_score:
            best_score = score
            best_section = section

    return best_section if best_score > 0 else None
'@ | Set-Content -Path .\faq_search.py -Encoding utf8
