import unittest
from add_numbers import add_numbers

class TestAddNumbers(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add_numbers(3,5), 8)
    def test_negative(self):
        self.assertEqual(add_numbers(-2,-4), -6)

if __name__ == '__main__':
    unittest.main()