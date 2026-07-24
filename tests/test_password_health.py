import unittest

from password_health import assess


class PasswordHealthTests(unittest.TestCase):
    def test_common_short_password_needs_improvement(self):
        result = assess("Password123")
        self.assertEqual(result["rating"], "needs improvement")
        self.assertTrue(result["warnings"])

    def test_long_diverse_passphrase_is_strong(self):
        result = assess("Coffee-River-47!Moon")
        self.assertEqual(result["rating"], "strong")
        self.assertGreater(result["estimated_bits"], 100)


if __name__ == "__main__":
    unittest.main()
