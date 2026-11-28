"""
Unit tests for SpeechRecognizer and Multi-lingual TTS Narrator.
"""

import unittest
from speech_recognizer import render_voice_query_button


class TestVisionEnhancements(unittest.TestCase):
    def test_voice_query_button_generation_english(self):
        html = render_voice_query_button("Ask Question", "en-US")
        self.assertIn("webkitSpeechRecognition", html)
        self.assertIn("en-US", html)
        self.assertIn("Ask Question", html)

    def test_voice_query_button_generation_hindi(self):
        html = render_voice_query_button("सवाल पूछें", "hi-IN")
        self.assertIn("hi-IN", html)
        self.assertIn("सवाल पूछें", html)


if __name__ == "__main__":
    unittest.main()
