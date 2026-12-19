import contextlib
import importlib.util
import io
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import MagicMock, patch

spec = importlib.util.spec_from_file_location("lesson_main", Path(__file__).with_name("main.py"))
assert spec is not None and spec.loader is not None
lesson = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lesson)


class LessonTests(unittest.TestCase):
    def test_requires_endpoint(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(sys, "argv", ["main.py", "hello"]):
            with contextlib.redirect_stderr(io.StringIO()) as errors:
                self.assertEqual(lesson.main(), 2)
        self.assertIn("AZURE_LANGUAGE_ENDPOINT", errors.getvalue())

    def test_document_error_is_reported(self):
        result = MagicMock(is_error=True)
        result.error.code = "InvalidDocument"
        result.error.message = "Invalid text"
        with patch.dict(os.environ, {"AZURE_LANGUAGE_ENDPOINT": "https://example.test"}):
            with patch.object(sys, "argv", ["main.py", "hello"]):
                with patch.object(lesson, "DefaultAzureCredential"):
                    with patch.object(lesson, "TextAnalyticsClient") as client:
                        client.return_value.analyze_sentiment.return_value = [result]
                        with contextlib.redirect_stderr(io.StringIO()) as errors:
                            self.assertEqual(lesson.main(), 1)
        self.assertIn("InvalidDocument", errors.getvalue())

    def test_success_reports_sentiment_and_scores(self):
        result = MagicMock(is_error=False, sentiment="positive")
        result.confidence_scores.positive = 0.9
        result.confidence_scores.neutral = 0.08
        result.confidence_scores.negative = 0.02
        with patch.dict(os.environ, {"AZURE_LANGUAGE_ENDPOINT": "https://example.test"}):
            with patch.object(sys, "argv", ["main.py", "great service"]):
                with patch.object(lesson, "DefaultAzureCredential"):
                    with patch.object(lesson, "TextAnalyticsClient") as client:
                        client.return_value.analyze_sentiment.return_value = [result]
                        with contextlib.redirect_stdout(io.StringIO()) as output:
                            self.assertEqual(lesson.main(), 0)
        self.assertIn("Sentiment: positive", output.getvalue())
        self.assertIn("positive=0.900", output.getvalue())


if __name__ == "__main__":
    unittest.main()
