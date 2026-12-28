from assistant.query_processor import detect_intent


def route_request(question):
    """Return the detected intent; execution remains with the calling layer."""
    intent = detect_intent(question)
    allowed_intents = {"search", "summary", "history", "exit", "invalid"}
    return intent if intent in allowed_intents else "invalid"
