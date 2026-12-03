"""Simple Calculator package."""
from .operations import (
    CalculatorError,
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus,
)

__all__ = ["CalculatorError", "add", "subtract", "multiply", "divide", "power", "modulus"]
