from assistant.conversation_manager import (
    load_conversation, save_conversation, display_chat_history,
    normalize_question, get_question_statistics
)
from assistant.document_manager import load_documents, search_documents, list_documents
from assistant.query_processor import clean_prompt, detect_intent
from assistant.response_generator import generate_response, calculate_token_usage
from assistant.summarizer import summarize_document
from assistant.intent_router import route_request
from assistant.config_manager import load_configuration, display_configuration


def print_menu():
    print("\n" + "=" * 48)
    print("             AI KNOWLEDGE ASSISTANT")
    print("=" * 48)
    print("1. Ask a question")
    print("2. Summarize a document")
    print("3. View conversation history")
    print("4. View application configuration")
    print("5. View unique question statistics")
    print("6. Exit")
    print("=" * 48)


def ask_question(config, documents, history):
    question = clean_prompt(input("\nEnter your question: "))
    if not question:
        print("Please enter a non-empty question.")
        return

    intent = detect_intent(question)
    request = {
        "user_id": config["user_name"],
        "model": config["model_name"],
        "question": question,
        "settings": {
            "temperature": config["temperature"],
            "max_tokens": config["max_tokens"],
        },
    }

    results = search_documents(question, documents)
    response = generate_response(request, results)
    print(f"\nAnswer ({'SIMULATED' if response.get('simulated') else 'LLM'}):")
    print(response["answer"])
    if response.get("source"):
        print(f"Source: {response['source']}")
    if response.get("excerpt"):
        print(f"Evidence: {response['excerpt']}")
    print(f"Token estimate: {response['tokens_used']}")

    history.append({
        "question": question,
        "intent": intent,
        "answer": response["answer"],
        "source": response.get("source"),
        "tokens_used": response["tokens_used"],
        "status": response["status"],
    })


def choose_document(documents):
    if not documents:
        print("No supported knowledge documents are available.")
        return None

    print("\nAvailable documents:")
    for index, document in enumerate(documents, start=1):
        print(f"{index}. {document['filename']}")

    selection = input("Select document number (or press Enter to cancel): ").strip()
    if not selection:
        return None
    if not selection.isdigit() or not (1 <= int(selection) <= len(documents)):
        print("Invalid document selection.")
        return None
    return documents[int(selection) - 1]


def main():
    try:
        config = load_configuration()
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Unable to load application configuration: {error}")
        return

    documents = load_documents(config["knowledge_folder"])
    history = load_conversation(config["history_file"])

    print(f"\nWelcome to {config['app_name']}, {config['user_name']}!")
    print(f"Loaded {len(documents)} knowledge document(s).")

    while True:
        print_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            ask_question(config, documents, history)

        elif choice == "2":
            document = choose_document(documents)
            if document:
                summary = summarize_document(document["content"])
                print(f"\nSummary of {document['filename']}:\n{summary}")
                history.append({
                    "question": f"Summarize {document['filename']}",
                    "intent": "summary",
                    "answer": summary,
                    "source": document["filename"],
                    "tokens_used": calculate_token_usage(summary),
                    "status": "success",
                })

        elif choice == "3":
            display_chat_history(history)

        elif choice == "4":
            display_configuration(config)

        elif choice == "5":
            stats = get_question_statistics(history)
            print("\nQuestion statistics")
            print(f"Total questions: {stats['total']}")
            print(f"Unique questions: {stats['unique']}")
            print(f"Duplicate questions: {stats['duplicates']}")

        elif choice == "6":
            try:
                save_conversation(config["history_file"], history)
                print("Conversation saved. Goodbye!")
            except OSError as error:
                print(f"Could not save conversation: {error}")
            break

        else:
            print("Invalid selection. Please choose an option from 1 to 6.")

        # Persist after each operation so work is not lost on an unexpected exit.
        try:
            save_conversation(config["history_file"], history)
        except OSError as error:
            print(f"Warning: conversation could not be saved: {error}")


if __name__ == "__main__":
    main()
