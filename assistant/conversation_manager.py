import json
import os
from pathlib import Path


def normalize_question(question):
    """Normalize case and whitespace for duplicate detection."""
    return " ".join(str(question).lower().split())


def load_conversation(file_path):
    """Load conversation history; return an empty list if it does not exist."""
    path = Path(file_path)
    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            print("Conversation history has an invalid format; starting a new history.")
            return []
        return data
    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not load conversation history: {error}")
        return []


def save_conversation(file_path, history):
    """Save history atomically to reduce the risk of a partially written JSON file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(path.suffix + ".tmp")

    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)
    os.replace(temporary_path, path)


def display_chat_history(history):
    if not history:
        print("\nNo conversation history available.")
        return

    print(f"\nConversation history ({len(history)} interaction(s))")
    for index, item in enumerate(history, start=1):
        print(f"\n{index}. Question: {item.get('question', 'N/A')}")
        print(f"   Answer: {item.get('answer', 'N/A')}")
        print(f"   Source: {item.get('source') or 'No source'}")


def get_question_statistics(history):
    questions = [
        normalize_question(item.get("question", ""))
        for item in history
        if item.get("question", "").strip()
    ]
    unique_count = len(set(questions))
    total = len(questions)
    return {
        "total": total,
        "unique": unique_count,
        "duplicates": total - unique_count,
    }
