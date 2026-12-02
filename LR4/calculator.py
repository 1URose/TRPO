"""Арифметические операции калькулятора."""


def add(first, second):
    """Возвращает сумму двух чисел."""
    return first + second


def subtract(first, second):
    """Возвращает разность двух чисел."""
    return first - second


def multiply(first, second):
    """Возвращает произведение двух чисел."""
    return first * second


def _check_divisor(second):
    """Проверяет, что делитель не равен нулю."""
    if second == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")


def divide(first, second):
    """Возвращает частное двух чисел.

    Вызывает ZeroDivisionError при делении на ноль.
    """
    _check_divisor(second)
    return first / second
