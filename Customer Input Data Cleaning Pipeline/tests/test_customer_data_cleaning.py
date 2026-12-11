
import sys
import os
import unittest

PROJECT_PATH = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, PROJECT_PATH)

from customer_data_cleaning import clean_text


class TestCustomerDataCleaning(unittest.TestCase):

    def test_emoji_removal(self):
        result = clean_text("I LOVED this product!!! 😍😍")
        self.assertEqual(result, "loved product")

    def test_html_removal(self):
        result = clean_text(
            "<p>The delivery was <b>very late</b></p>"
        )
        self.assertEqual(result, "delivery late")

    def test_contraction_expansion(self):
        result = clean_text(
            "I didn't like the customer support."
        )
        self.assertEqual(result, "not like customer support")

    def test_url_removal(self):
        result = clean_text(
            "Visit our website at https://example.com"
        )
        self.assertEqual(result, "visit website")

    def test_negation_preservation(self):
        result = clean_text(
            "Not happy with the service at all."
        )
        self.assertEqual(result, "not happy service")

    def test_repeated_character_normalization(self):
        result = clean_text(
            "This service is soooo gooood!"
        )
        self.assertEqual(result, "service soo good")

    def test_empty_input(self):
        self.assertEqual(clean_text(""), "")

    def test_none_input(self):
        self.assertEqual(clean_text(None), "")


if __name__ == "__main__":
    unittest.main()
