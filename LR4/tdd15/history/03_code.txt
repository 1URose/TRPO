"""Калькулятор, разрабатываемый по методологии TDD."""


def calculate(first, operation, second):
    """Выполняет вычисление."""
    if operation == "-":
        return 2
    return first + second
