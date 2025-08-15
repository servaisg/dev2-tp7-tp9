import unittest
from fraction import Fraction  # assumes your class is saved as fraction.py

class TestFraction(unittest.TestCase):

    def test_constructor(self):
        f = Fraction(6, 9)
        self.assertEqual(f.numerator, 2)
        self.assertEqual(f.denominator, 3)

    def test_negative_numerator(self):
        f = Fraction(-4, 8)
        self.assertEqual(f.numerator, -1)
        self.assertEqual(f.denominator, 2)

    def test_negative_denominator(self):
        f = Fraction(3, -6)
        self.assertEqual(f.numerator, -1)
        self.assertEqual(f.denominator, 2)

    def test_double_negative(self):
        f = Fraction(-5, -10)
        self.assertEqual(f.numerator, 1)
        self.assertEqual(f.denominator, 2)

    def test_zero_numerator(self):
        f = Fraction(0, 7)
        self.assertEqual(f.numerator, 0)
        self.assertEqual(f.denominator, 1)

    def test_non_integer_input(self):
        with self.assertRaises(TypeError):
            Fraction(1.5, 2)

    def test_zero_denominator(self):
        with self.assertRaises(ZeroDivisionError):
            Fraction(1, 0)

    def test_str_representation(self):
        self.assertEqual(str(Fraction(3, 4)), "3/4")
        self.assertEqual(str(Fraction(6, 3)), "2")
        self.assertEqual(str(Fraction(-5, 10)), "-1/2")
        self.assertEqual(str(Fraction(0, 5)), "0")

    def test_as_mixed_number(self):
        self.assertEqual(Fraction(7, 3).as_mixed_number(), "2 1/3")
        self.assertEqual(Fraction(-11, 4).as_mixed_number(), "-2 3/4")
        self.assertEqual(Fraction(5, 5).as_mixed_number(), "1")
        self.assertEqual(Fraction(1, 2).as_mixed_number(), "1/2")

    def test_addition_and_division(self):
        f = Fraction(1, 2) + Fraction(1, 4)
        self.assertEqual((f.numerator, f.denominator), (3, 4))
        f = Fraction(1, 2) + 1
        self.assertEqual((f.numerator, f.denominator), (3, 2))
        f = Fraction(3, 5) / Fraction(2, 3)
        self.assertEqual((f.numerator, f.denominator), (9, 10))
        f = Fraction(3, 5) / 3
        self.assertEqual((f.numerator, f.denominator), (1, 5))
        with self.assertRaises(ZeroDivisionError):
            Fraction(1, 2) / 0

    def test_equality(self):
        self.assertTrue(Fraction(1, 2) == Fraction(2, 4))
        self.assertTrue(Fraction(4, 2) == 2)
        self.assertFalse(Fraction(1, 2) == Fraction(3, 5))

    def test_is_integer(self):
        self.assertTrue(Fraction(10, 5).is_integer())
        self.assertFalse(Fraction(5, 2).is_integer())

    def test_is_proper(self):
        self.assertTrue(Fraction(1, 2).is_proper())
        self.assertFalse(Fraction(4, 3).is_proper())

    def test_is_adjacent_to(self):
        self.assertTrue(Fraction(1, 2).is_adjacent_to(Fraction(1, 3)))
        self.assertFalse(Fraction(1, 2).is_adjacent_to(Fraction(1, 5)))
        with self.assertRaises(TypeError):
            Fraction(1, 2).is_adjacent_to(1)


if __name__ == "__main__":
    unittest.main()
