"""Калькулятор, разрабатываемый по методологии TDD."""


def calculate(first, operation, second):
    """Выполняет вычисление."""
    if isinstance(first, str):
        first = float(first) if "." in first else int(first)
    if isinstance(second, str):
        second = int(second)

    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if operation == "/":
        if second == 0:
            raise ZeroDivisionError("Деление на ноль")
        return first / second
    if operation == "+":
        return first + second
    raise ValueError("Неизвестная операция")
