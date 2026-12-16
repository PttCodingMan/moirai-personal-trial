import unittest

from textutil import snake_case


class SnakeCaseTest(unittest.TestCase):
    def test_joins_lower_case_words_with_underscores(self):
        self.assertEqual(snake_case("Hello, Big World"), "hello_big_world")


if __name__ == "__main__":
    unittest.main()
