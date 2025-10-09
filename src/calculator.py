"""
Calculator module: basic arithmetic operations with light input validation.

Public functions follow a simple contract:
- Inputs: numeric (int or float) unless otherwise noted
- Errors: TypeError for non-numeric inputs, ValueError for invalid domain
"""

from __future__ import annotations

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Add two numbers together."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Subtract b from a."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Multiply two numbers with input validation.

    Raises:
        TypeError: if either argument is not numeric with message
            "Both arguments must be numbers".
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return a * b


def divide(a: Number, b: Number) -> float:
    """Divide a by b with input validation.

    Raises:
        TypeError: if either argument is not numeric with message
            "Division requires numeric inputs".
        ValueError: if dividing by zero with message "Cannot divide by zero".
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Division requires numeric inputs")
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Multiply and divide functions are already implemented above.


def power(a: Number, b: Number) -> Number:
    """Raise a to the power of b with input validation."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Power function requires numeric inputs")
    return a**b


def sqrt(a: Number) -> float:
    """Calculate the square root of a with input validation."""
    if not isinstance(a, (int, float)):
        raise TypeError("Square root requires a numeric input")
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    return a**0.5


if __name__ == "__main__":
    print("Calculator Module")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")
