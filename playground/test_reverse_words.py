import unittest

from textutil import reverse_words


class ReverseWordsTest(unittest.TestCase):
    def test_reverses_the_word_order(self):
        self.assertEqual(reverse_words("one two three"), "three two one")


if __name__ == "__main__":
    unittest.main()
