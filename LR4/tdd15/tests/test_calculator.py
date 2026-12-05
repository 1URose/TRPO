"""Автоматические тесты калькулятора по TDD."""

import unittest

from LR4.tdd15 import calculator


class CalculatorTDDTests(unittest.TestCase):
    """Тестирование калькулятора."""

    def test_01_add_two_numbers(self):
        """Первое сложение: 2 + 3 = 5."""
        self.assertEqual(
            calculator.calculate(2, "+", 3),
            5
        )


    def test_02_add_other_numbers(self):
        """Сложение других чисел: 4 + 7 = 11."""
        self.assertEqual(
            calculator.calculate(4, "+", 7),
            11
        )

if __name__ == "__main__":
    unittest.main()
