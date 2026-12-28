import tempfile
import unittest
from pathlib import Path

from assistant.conversation_manager import (
    load_conversation, save_conversation, get_question_statistics
)


class HistoryTests(unittest.TestCase):
    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "history.json"
            history = [{"question": "What is leave?", "answer": "See HR policy"}]
            save_conversation(path, history)
            self.assertEqual(load_conversation(path), history)

    def test_duplicate_statistics(self):
        history = [
            {"question": "What is leave?"},
            {"question": " what   is LEAVE? "},
            {"question": "How do I contact IT?"},
        ]
        stats = get_question_statistics(history)
        self.assertEqual(stats, {"total": 3, "unique": 2, "duplicates": 1})


if __name__ == "__main__":
    unittest.main()
