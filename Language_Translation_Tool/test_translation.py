
import unittest
from unittest.mock import patch

from translator import translate_text


class TestTranslation(unittest.TestCase):

    def test_empty_input(self):
        result = translate_text("", "en-GB", "hi-IN")
        self.assertEqual(result, "Please enter some text.")

    def test_whitespace_input(self):
        result = translate_text("   ", "en-GB", "hi-IN")
        self.assertEqual(result, "Please enter some text.")

    def test_same_language(self):
        result = translate_text("Hello", "en-GB", "en-GB")
        self.assertEqual(
            result,
            "Source and target languages cannot be the same."
        )

    @patch("translator.MyMemoryTranslator")
    def test_successful_translation(self, mock_translator):
        mock_translator.return_value.translate.return_value = "नमस्ते"

        result = translate_text("Hello", "en-GB", "hi-IN")

        self.assertEqual(result, "नमस्ते")
        mock_translator.assert_called_once_with(
            source="en-GB",
            target="hi-IN"
        )

    @patch("translator.MyMemoryTranslator")
    def test_empty_translation_result(self, mock_translator):
        mock_translator.return_value.translate.return_value = None

        result = translate_text("Hello", "en-GB", "hi-IN")

        self.assertEqual(
            result,
            "Translation Error: No translation result received."
        )

    @patch("translator.MyMemoryTranslator")
    def test_unexpected_error(self, mock_translator):
        mock_translator.return_value.translate.side_effect = Exception(
            "Network failure"
        )

        result = translate_text("Hello", "en-GB", "hi-IN")

        self.assertIn(
            "Translation Error: Something went wrong.",
            result
        )


if __name__ == "__main__":
    unittest.main()
