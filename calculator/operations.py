"""Core arithmetic functions with input validation and custom exceptions."""


class CalculatorError(Exception):
    """Base class for all calculator-specific errors."""


def _validate(a, b):
    """Raise CalculatorError if either operand is not a real number."""
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise CalculatorError(f"Invalid operand: {value!r} is not a number.")


def add(a, b):
    _validate(a, b)
    return a + b


def subtract(a, b):
    _validate(a, b)
    return a - b


def multiply(a, b):
    _validate(a, b)
    return a * b


def divide(a, b):
    _validate(a, b)
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    _validate(a, b)
    try:
        result = a ** b
    except OverflowError:
        raise CalculatorError("Result is too large to compute.")
    if isinstance(result, complex):
        raise CalculatorError("Result is not a real number.")
    return result


def modulus(a, b):
    _validate(a, b)
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus with zero.")
    return a % b
