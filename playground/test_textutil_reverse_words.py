import unittest

from textutil import reverse_words


class ReverseWordsTest(unittest.TestCase):
    def test_reverses_word_order_and_collapses_spaces(self):
        self.assertEqual(reverse_words("  hello  big world "), "world big hello")


if __name__ == "__main__":
    unittest.main()
