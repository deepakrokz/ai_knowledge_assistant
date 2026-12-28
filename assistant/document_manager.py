import csv
from pathlib import Path


SUPPORTED_EXTENSIONS = (".txt", ".csv")


def _read_csv(path):
    """Read CSV rows and convert them into searchable text."""
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        rows = csv.reader(file)
        return "\n".join(" | ".join(row) for row in rows)


def load_documents(folder_path):
    """Load supported TXT and CSV files from a knowledge folder."""
    folder = Path(folder_path)
    if not folder.exists():
        print(f"Knowledge folder not found: {folder}")
        return []
    if not folder.is_dir():
        print(f"Knowledge path is not a folder: {folder}")
        return []

    documents = []
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        try:
            if path.suffix.lower() == ".csv":
                content = _read_csv(path)
            else:
                content = path.read_text(encoding="utf-8")

            documents.append({
                "filename": path.name,
                "content": content,
            })
        except (OSError, UnicodeError, csv.Error) as error:
            print(f"Unable to read {path.name}: {error}")

    return documents


def list_documents(documents):
    return [document["filename"] for document in documents]


def search_documents(question, documents, top_k=3):
    """Rank documents by meaningful keyword overlap and return excerpts."""
    stop_words = {
        "a", "an", "and", "are", "as", "at", "be", "by", "can", "do",
        "for", "from", "how", "i", "in", "is", "it", "of", "on", "or",
        "the", "this", "to", "what", "when", "where", "which", "who",
        "why", "with", "please", "tell", "me", "about"
    }
    words = {
        word for word in question.lower().replace("?", " ").replace(".", " ").split()
        if word not in stop_words and len(word) > 1
    }

    if not words:
        return []

    results = []
    for document in documents:
        content = document["content"]
        lower_content = content.lower()
        matched = sorted(word for word in words if word in lower_content)
        if matched:
            # Extract the first paragraph containing a matched term.
            paragraphs = [part.strip() for part in content.split("\n\n") if part.strip()]
            excerpt = next(
                (part for part in paragraphs
                 if any(word in part.lower() for word in matched)),
                content[:500].strip()
            )
            results.append({
                "source": document["filename"],
                "excerpt": excerpt[:1000],
                "matches": len(matched),
                "matched_terms": matched,
            })

    results.sort(key=lambda item: item["matches"], reverse=True)
    return results[:top_k]
