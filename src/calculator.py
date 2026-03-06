"""Calculator utility module providing basic and extended arithmetic operations."""

import math


class Calculator:
    """A utility class for performing arithmetic operations.

    Supports addition, subtraction, multiplication, division, modulo,
    exponentiation, and square root operations.

    Examples:
        >>> calc = Calculator()
        >>> calc.add(3, 4)
        7
        >>> calc.divide(10, 2)
        5.0
        >>> calc.sqrt(9)
        3.0
    """

    def add(self, a: float, b: float) -> float:
        """Return the sum of *a* and *b*.

        Args:
            a: The first operand.
            b: The second operand.

        Returns:
            The result of a + b.
        """
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Return the difference of *a* and *b*.

        Args:
            a: The minuend.
            b: The subtrahend.

        Returns:
            The result of a - b.
        """
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Return the product of *a* and *b*.

        Args:
            a: The first factor.
            b: The second factor.

        Returns:
            The result of a * b.
        """
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Return the quotient of *a* divided by *b*.

        Args:
            a: The dividend.
            b: The divisor.

        Returns:
            The result of a / b.

        Raises:
            ZeroDivisionError: If *b* is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return a / b

    def modulo(self, a: float, b: float) -> float:
        """Return the remainder of *a* divided by *b*.

        Args:
            a: The dividend.
            b: The divisor.

        Returns:
            The result of a % b.

        Raises:
            ZeroDivisionError: If *b* is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Modulo by zero is not allowed.")
        return a % b

    def power(self, base: float, exponent: float) -> float:
        """Return *base* raised to the power of *exponent*.

        Args:
            base: The base value.
            exponent: The exponent value.

        Returns:
            The result of base ** exponent.
        """
        return base ** exponent

    def sqrt(self, a: float) -> float:
        """Return the square root of *a*.

        Args:
            a: The non-negative number to take the square root of.

        Returns:
            The square root of *a*.

        Raises:
            ValueError: If *a* is negative.
        """
        if a < 0:
            raise ValueError(
                f"Cannot compute the square root of a negative number: {a}"
            )
        return math.sqrt(a)
