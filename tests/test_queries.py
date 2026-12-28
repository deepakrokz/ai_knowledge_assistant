import unittest
from assistant.query_processor import clean_prompt, detect_intent


class QueryTests(unittest.TestCase):
    def test_clean_prompt(self):
        self.assertEqual(clean_prompt("  annual   leave  "), "annual leave")

    def test_blank_prompt(self):
        self.assertEqual(detect_intent("   "), "invalid")

    def test_summary_intent(self):
        self.assertEqual(detect_intent("Summarize HR policy"), "summary")


if __name__ == "__main__":
    unittest.main()
