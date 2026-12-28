def summarize_document(content, max_sentences=3):
    """Create a simple extractive summary using the first non-empty sentences."""
    if not isinstance(content, str) or not content.strip():
        return "The document is empty; no summary is available."

    normalized = " ".join(content.split())
    sentences = []
    current = ""

    for character in normalized:
        current += character
        if character in ".!?":
            if current.strip():
                sentences.append(current.strip())
            current = ""

    if current.strip():
        sentences.append(current.strip())

    if not sentences:
        return normalized[:500]

    return " ".join(sentences[:max_sentences])
