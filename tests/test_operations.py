import unittest

from calculator import (
    CalculatorError, add, subtract, multiply, divide, power, modulus,
)


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 8), -3)

    def test_multiply(self):
        self.assertEqual(multiply(4, 2.5), 10)

    def test_divide(self):
        self.assertEqual(divide(9, 3), 3)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)

    def test_power_complex_result(self):
        with self.assertRaises(CalculatorError):
            power(-8, 0.5)

    def test_modulus(self):
        self.assertEqual(modulus(10, 3), 1)

    def test_modulus_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            modulus(10, 0)

    def test_invalid_operand(self):
        with self.assertRaises(CalculatorError):
            add("a", 2)
        with self.assertRaises(CalculatorError):
            multiply(None, 2)


if __name__ == "__main__":
    unittest.main()
