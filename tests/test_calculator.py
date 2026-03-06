"""Unit tests for the Calculator utility module."""

import math
import unittest

from src.calculator import Calculator


class TestCalculatorAdd(unittest.TestCase):
    """Tests for Calculator.add."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_add_positive_numbers(self) -> None:
        self.assertEqual(self.calc.add(3, 4), 7)

    def test_add_negative_numbers(self) -> None:
        self.assertEqual(self.calc.add(-2, -5), -7)

    def test_add_mixed_sign(self) -> None:
        self.assertEqual(self.calc.add(-3, 7), 4)

    def test_add_zero(self) -> None:
        self.assertEqual(self.calc.add(0, 0), 0)

    def test_add_floats(self) -> None:
        self.assertAlmostEqual(self.calc.add(1.1, 2.2), 3.3)


class TestCalculatorSubtract(unittest.TestCase):
    """Tests for Calculator.subtract."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_subtract_positive_numbers(self) -> None:
        self.assertEqual(self.calc.subtract(10, 4), 6)

    def test_subtract_negative_numbers(self) -> None:
        self.assertEqual(self.calc.subtract(-3, -5), 2)

    def test_subtract_to_zero(self) -> None:
        self.assertEqual(self.calc.subtract(5, 5), 0)

    def test_subtract_floats(self) -> None:
        self.assertAlmostEqual(self.calc.subtract(5.5, 2.2), 3.3)


class TestCalculatorMultiply(unittest.TestCase):
    """Tests for Calculator.multiply."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_multiply_positive_numbers(self) -> None:
        self.assertEqual(self.calc.multiply(3, 4), 12)

    def test_multiply_negative_numbers(self) -> None:
        self.assertEqual(self.calc.multiply(-3, -4), 12)

    def test_multiply_mixed_sign(self) -> None:
        self.assertEqual(self.calc.multiply(-3, 4), -12)

    def test_multiply_by_zero(self) -> None:
        self.assertEqual(self.calc.multiply(100, 0), 0)

    def test_multiply_floats(self) -> None:
        self.assertAlmostEqual(self.calc.multiply(2.5, 4.0), 10.0)


class TestCalculatorDivide(unittest.TestCase):
    """Tests for Calculator.divide."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_divide_positive_numbers(self) -> None:
        self.assertEqual(self.calc.divide(10, 2), 5.0)

    def test_divide_negative_numbers(self) -> None:
        self.assertEqual(self.calc.divide(-10, -2), 5.0)

    def test_divide_mixed_sign(self) -> None:
        self.assertEqual(self.calc.divide(-10, 2), -5.0)

    def test_divide_floats(self) -> None:
        self.assertAlmostEqual(self.calc.divide(7.5, 2.5), 3.0)

    def test_divide_by_zero_raises(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(5, 0)


class TestCalculatorModulo(unittest.TestCase):
    """Tests for Calculator.modulo."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_modulo_positive_numbers(self) -> None:
        self.assertEqual(self.calc.modulo(10, 3), 1)

    def test_modulo_zero_dividend(self) -> None:
        self.assertEqual(self.calc.modulo(0, 5), 0)

    def test_modulo_by_zero_raises(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            self.calc.modulo(10, 0)


class TestCalculatorPower(unittest.TestCase):
    """Tests for Calculator.power."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_power_positive_exponent(self) -> None:
        self.assertEqual(self.calc.power(2, 10), 1024)

    def test_power_zero_exponent(self) -> None:
        self.assertEqual(self.calc.power(5, 0), 1)

    def test_power_negative_exponent(self) -> None:
        self.assertAlmostEqual(self.calc.power(2, -1), 0.5)

    def test_power_fractional_exponent(self) -> None:
        self.assertAlmostEqual(self.calc.power(9, 0.5), 3.0)


class TestCalculatorSqrt(unittest.TestCase):
    """Tests for Calculator.sqrt."""

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_sqrt_perfect_square(self) -> None:
        self.assertEqual(self.calc.sqrt(9), 3.0)

    def test_sqrt_zero(self) -> None:
        self.assertEqual(self.calc.sqrt(0), 0.0)

    def test_sqrt_float(self) -> None:
        self.assertAlmostEqual(self.calc.sqrt(2), math.sqrt(2))

    def test_sqrt_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.calc.sqrt(-4)


if __name__ == "__main__":
    unittest.main()
