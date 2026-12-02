"""Тесты калькулятора, разрабатываемого по методологии TDD."""

import unittest

from LR4.calculator import add


class CalculatorTests(unittest.TestCase):
    """Проверки арифметических операций."""

    def test_add(self):
        """Проверяет сложение двух чисел."""
        self.assertEqual(add(2, 3), 5)


if __name__ == "__main__":
    unittest.main()
