import re
from faq_reader import read_faq

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "to", "of", "in", "on", "at", "for", "from", "by", "with", "about",
    "how", "what", "when", "where", "who", "whom", "which", "why",
    "can", "could", "should", "would", "will", "shall", "may", "might",
    "do", "does", "did", "have", "has", "had", "i", "you", "my", "your",
    "we", "our", "they", "their", "it", "its", "this", "that", "these", "those",
    "and", "or", "but", "if", "so", "as", "into", "out", "up", "down",
}


def _tokens(text):
    """Extract lowercase words excluding common filler/stop words."""
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return {w for w in words if len(w) >= 2 and w not in STOP_WORDS}


def search_faq(question, faq_path="data/faq.md"):
    """Find a strong matching section from approved FAQ data, or return None."""
    q = (question or "").strip().lower()
    if not q:
        return None

    sections = read_faq(faq_path)
    q_words = _tokens(q)
    if not q_words:
        return None

    best_section = None
    best_score = 0

    for section in sections:
        title = section.get("title", "")
        text = section.get("text", "")
        title_words = _tokens(title)
        body_words = _tokens(text)

        score = 0
        if title.lower() in q or q in title.lower():
            score += 6

        # Title match carries higher weight than casual body words
        score += len(q_words & title_words) * 4
        score += len(q_words & body_words) * 2

        if score > best_score:
            best_score = score
            best_section = section

    # Require at least a solid match so unrelated questions fall through to rules/AI
    return best_section if best_score >= 4 else None
