"""Тесты калькулятора, разрабатываемого по методологии TDD."""

import unittest

from LR4.calculator import add, subtract, multiply, divide


class CalculatorTests(unittest.TestCase):
    """Проверки арифметических операций."""

    def test_add(self):
        """Проверяет сложение двух чисел."""
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        """Проверяет вычитание двух чисел."""
        self.assertEqual(subtract(8, 3), 5)

    def test_multiply(self):
        """Проверяет умножение двух чисел."""
        self.assertEqual(multiply(4, 3), 12)

    def test_divide(self):
        """Проверяет деление двух чисел."""
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        """Проверяет исключение при делении на ноль."""
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
