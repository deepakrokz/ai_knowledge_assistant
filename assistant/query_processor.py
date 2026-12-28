import re


def clean_prompt(question):
    """Normalize whitespace and remove leading/trailing spaces."""
    if not isinstance(question, str):
        return ""
    return re.sub(r"\s+", " ", question).strip()


def detect_intent(question):
    """Perform simple keyword-based intent detection."""
    normalized = clean_prompt(question).lower()

    if not normalized:
        return "invalid"
    if normalized in {"exit", "quit", "goodbye"}:
        return "exit"
    if "history" in normalized or "previous questions" in normalized:
        return "history"
    if normalized.startswith(("summarize ", "summary of ", "give me a summary")):
        return "summary"
    return "search"
