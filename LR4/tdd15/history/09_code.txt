"""Калькулятор, разрабатываемый по методологии TDD."""


def calculate(first, operation, second):
    """Выполняет вычисление."""
    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if operation == "/":
        return first / second
    if operation == "+":
        return first + second
    raise ValueError("Неизвестная операция")
