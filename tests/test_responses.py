import unittest
from assistant.response_generator import generate_response, calculate_token_usage


class ResponseTests(unittest.TestCase):
    def test_no_match(self):
        response = generate_response({"question": "unknown"}, [])
        self.assertEqual(response["status"], "no_match")
        self.assertTrue(response["simulated"])

    def test_match(self):
        context = [{
            "source": "HR_Policy.txt",
            "excerpt": "Employees are entitled to annual leave."
        }]
        response = generate_response({"question": "leave"}, context)
        self.assertEqual(response["status"], "success")
        self.assertEqual(response["source"], "HR_Policy.txt")

    def test_token_estimate_empty(self):
        self.assertEqual(calculate_token_usage(""), 0)


if __name__ == "__main__":
    unittest.main()
