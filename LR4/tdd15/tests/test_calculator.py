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

    def test_03_subtract_first(self):
        """Первое вычитание: 5 - 3 = 2."""
        self.assertEqual(
            calculator.calculate(5, "-", 3),
            2
        )

    def test_04_subtract_other_numbers(self):
        """Вычитание с отрицательным результатом: 4 - 10 = -6."""
        self.assertEqual(
            calculator.calculate(4, "-", 10),
            -6
        )

    def test_05_multiply_first(self):
        """Первое умножение: 2 * 3 = 6."""
        self.assertEqual(
            calculator.calculate(2, "*", 3),
            6
        )

    def test_06_multiply_other_numbers(self):
        """Умножение других чисел: 4 * 5 = 20."""
        self.assertEqual(
            calculator.calculate(4, "*", 5),
            20
        )

    def test_07_divide_first(self):
        """Первое деление: 6 / 3 = 2."""
        self.assertEqual(
            calculator.calculate(6, "/", 3),
            2
        )

    def test_08_divide_fractional(self):
        """Деление с дробным результатом: 7 / 2 = 3.5."""
        self.assertEqual(
            calculator.calculate(7, "/", 2),
            3.5
        )

    def test_09_unknown_operation(self):
        """Неизвестная операция должна вызывать ValueError."""
        with self.assertRaises(ValueError):
            calculator.calculate(5, "%", 2)

    def test_10_division_by_zero(self):
        """Деление на ноль должно вызывать понятную ошибку."""
        with self.assertRaisesRegex(
            ZeroDivisionError, "Деление на ноль"
        ):
            calculator.calculate(10, "/", 0)

    def test_11_first_number_as_string(self):
        """Первый аргумент задан строкой: "7" + 2 = 9."""
        self.assertEqual(
            calculator.calculate("7", "+", 2),
            9
        )

    def test_12_second_number_as_string(self):
        """Второй аргумент задан строкой: 7 + "2" = 9."""
        self.assertEqual(
            calculator.calculate(7, "+", "2"),
            9
        )

    def test_13_first_fractional_string(self):
        """Первый аргумент задан дробной строкой: 2.5 + 1 = 3.5."""
        self.assertEqual(
            calculator.calculate("2.5", "+", 1),
            3.5
        )

    def test_14_second_fractional_string(self):
        """Второй аргумент задан дробной строкой: 2 + 1.5 = 3.5."""
        self.assertEqual(
            calculator.calculate(2, "+", "1.5"),
            3.5
        )

    def test_15_invalid_number(self):
        """Некорректная числовая строка должна вызывать ValueError."""
        with self.assertRaisesRegex(
            ValueError, "Некорректное число"
        ):
            calculator.calculate("abc", "+", 2)

if __name__ == "__main__":
    unittest.main()
