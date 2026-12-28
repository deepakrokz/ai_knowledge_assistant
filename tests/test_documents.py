import tempfile
import unittest
from pathlib import Path

from assistant.document_manager import load_documents, search_documents


class DocumentTests(unittest.TestCase):
    def test_load_and_search_txt(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "HR_Policy.txt").write_text(
                "Employees can request annual leave.", encoding="utf-8"
            )
            documents = load_documents(folder)
            results = search_documents("annual leave", documents)
            self.assertEqual(len(documents), 1)
            self.assertEqual(results[0]["source"], "HR_Policy.txt")


if __name__ == "__main__":
    unittest.main()
