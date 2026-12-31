import unittest
from chatbot import FALLBACK, load_bot


class ChatbotTest(unittest.TestCase):
    def setUp(self):
        self.bot = load_bot()

    def test_known_question(self):
        self.assertIn("patterns from data", self.bot.reply("What is machine learning?"))

    def test_unknown_question(self):
        self.assertEqual(self.bot.reply("price of mangoes"), FALLBACK)

    def test_empty_message(self):
        self.assertEqual(self.bot.reply(""), FALLBACK)


if __name__ == "__main__":
    unittest.main()
