import unittest

from calc import add


class AddTests(unittest.TestCase):
    def test_add_negative_and_positive_numbers(self):
        self.assertEqual(add(-2, 3), 1)


if __name__ == "__main__":
    unittest.main()
