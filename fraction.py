from math import gcd


class Fraction:
    """Class representing a fraction and operations on it

    Author : V. Van den Schrieck
    Date : October 2021
    This class allows fraction manipulations through several operations.
    """

    def __init__(self, num=0, den=1):
        """
        This builds a fraction based on some numerator and denominator.

        PRE: /
        POST: Stores the fraction in reduced form.
              Denominator is always positive.
        RAISES: ZeroDivisionError: if `den` is 0.
                TypeError: if `num` or `den` is not an int.
        """
        if not isinstance(num, int) or not isinstance(den, int):
            raise TypeError("Numerator and denominator must be integers.")
        if den == 0:
            raise ZeroDivisionError("Denominator cannot be zero.")

        if den < 0:
            num = -num
            den = -den

        divisor = gcd(num, den)
        self._num = num // divisor
        self._den = den // divisor

    @property
    def numerator(self):
        return self._num

    @property
    def denominator(self):
        return self._den

# ------------------ Textual representations ------------------

    def __str__(self):
        """Return a textual representation of the reduced form of the fraction.

        PRE: /
        POST:
              Returns 'n' if denominator is 1.
              Returns 'n/d' otherwise.
        """
        if self._den == 1:
            return str(self._num)
        return f"{self._num}/{self._den}"

    def as_mixed_number(self):
        """Return a textual representation of the reduced form of the fraction as a mixed number.

        A mixed number is the sum of an integer and a proper fraction.

        PRE: /
        POST: Returns 'a b/c' if fraction is improper and not integer.
              Returns just the integer part if no fractional part.
              Returns 'n/d' if |fraction| < 1.
        """
        if abs(self._num) < self._den:
            return str(self)
        integer_part = int(self._num / self._den)
        remainder = abs(self._num) - abs(integer_part) * self._den
        if remainder == 0:
            return str(integer_part)
        return f"{integer_part} {remainder}/{self._den}"

# ------------------ Operators overloading ------------------

    def __add__(self, other):
        """Overloading of the + operator for fractions.

        PRE: /
        POST: Returns a new Fraction as sum.
        RAISES: TypeError: if `other` is not Fraction or int.
        """
        if isinstance(other, int):
            other = Fraction(other)
        if not isinstance(other, Fraction):
            raise TypeError("Operand must be a Fraction or int.")
        return Fraction(self._num * other._den + other._num * self._den,
                        self._den * other._den)

    def __sub__(self, other):
        """Overloading of the - operator for fractions.

        PRE: /
        POST: Returns a new Fraction as difference.
        RAISES: TypeError: if `other` is not Fraction or int.
        """
        if isinstance(other, int):
            other = Fraction(other)
        if not isinstance(other, Fraction):
            raise TypeError("Operand must be a Fraction or int.")
        return Fraction(self._num * other._den - other._num * self._den,
                        self._den * other._den)

    def __mul__(self, other):
        """Overloading of the * operator for fractions.

        PRE: /
        POST: Returns a new Fraction as product.
        RAISES: TypeError: if `other` is not Fraction or int.
        """
        if isinstance(other, int):
            other = Fraction(other)
        if not isinstance(other, Fraction):
            raise TypeError("Operand must be a Fraction or int.")
        return Fraction(self._num * other._num, self._den * other._den)

    def __truediv__(self, other):
        """Overloading of the / operator for fractions.

        PRE: /
        POST: Returns a new Fraction as division result.
        RAISES: ZeroDivisionError if `other` is zero.
                TypeError: if `other` is not Fraction or int.
        """
        if isinstance(other, int):
            other = Fraction(other)
        if not isinstance(other, Fraction):
            raise TypeError("Operand must be a Fraction or int.")
        if other.is_zero():
            raise ZeroDivisionError("Cannot divide by zero fraction.")
        return Fraction(self._num * other._den, self._den * other._num)

    def __pow__(self, other):
        """Overloading of the ** operator for fractions.

        PRE: /
        POST: Returns new Fraction raised to the integer power.
        RAISES: TypeError: if `other` is not int.
        """
        if not isinstance(other, int):
            raise TypeError("Exponent must be an integer.")
        if other >= 0:
            return Fraction(self._num ** other, self._den ** other)
        else:
            return Fraction(self._den ** abs(other), self._num ** abs(other))

    def __eq__(self, other):
        """Overloading of the == operator for fractions.

        PRE: /
        POST: Returns True if numerators and denominators match after reduction.
        RAISES: TypeError: if `other` is not Fraction or int.
        """
        if isinstance(other, int):
            other = Fraction(other)
        if not isinstance(other, Fraction):
            raise TypeError("Operand must be a Fraction or int.")
        return self._num == other._num and self._den == other._den

    def __float__(self):
        """Returns the decimal value of the fraction.

        PRE : /
        POST: Returns a float.
        """
        return self._num / self._den

# ------------------ Properties checking ------------------

    def is_zero(self):
        """Check if a fraction's value is 0.

        PRE: /
        POST: Returns True if numerator == 0, else False.
        """
        return self._num == 0

    def is_integer(self):
        """Check if a fraction is integer (ex : 8/4, 3, 2/2, ...).

        PRE: /
        POST: Returns True if denominator == 1.
        """
        return self._den == 1

    def is_proper(self):
        """Check if the absolute value of the fraction is < 1.

        PRE: /
        POST: Returns True if abs(numerator) < denominator.
        """
        return abs(self._num) < self._den

    def is_unit(self):
        """Check if a fraction's numerator is 1 in its reduced form.

        PRE: /
        POST: Returns True if |numerator| == 1 and denominator > 0.
        """
        return abs(self._num) == 1 and self._den > 0

    def is_adjacent_to(self, other):
        """Check if two fractions differ by a unit fraction.

        Two fractions are adjacent if the absolute value of the difference between them is a unit fraction.

        PRE: /
        POST: Returns True if |self - other| is a unit fraction.
        RAISES: TypeError if `other` is not a Fraction.
        """
        if not isinstance(other, Fraction):
            raise TypeError("Argument must be a Fraction.")
        diff = self - other
        return diff.is_unit()
