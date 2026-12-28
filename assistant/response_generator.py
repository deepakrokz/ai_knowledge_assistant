def calculate_token_usage(*text_parts):
    """Return a rough token estimate; this is not provider-reported usage."""
    combined = " ".join(str(part) for part in text_parts if part is not None)
    # A rough English-language estimate. Actual tokenization varies by model.
    return max(1, round(len(combined.split()) * 1.3)) if combined.strip() else 0


def generate_response(request, retrieved_context):
    """Generate a clearly labelled simulated response from retrieved excerpts."""
    question = request.get("question", "").strip()

    if not retrieved_context:
        return {
            "status": "no_match",
            "answer": (
                "I could not find relevant information in the local knowledge base. "
                "Please rephrase the question or check the available documents."
            ),
            "source": None,
            "excerpt": None,
            "tokens_used": calculate_token_usage(question),
            "simulated": True,
        }

    best_match = retrieved_context[0]
    answer = (
        "[SIMULATED RESPONSE] Based on the retrieved document, the relevant "
        f"information is: {best_match['excerpt']}"
    )
    return {
        "status": "success",
        "answer": answer,
        "source": best_match["source"],
        "excerpt": best_match["excerpt"],
        "tokens_used": calculate_token_usage(question, best_match["excerpt"]),
        "simulated": True,
    }
