"""Калькулятор, разрабатываемый по методологии TDD."""


def _parse_number(value):
    """Преобразует числовую строку в int или float."""
    if isinstance(value, str):
        try:
            return float(value) if "." in value else int(value)
        except ValueError as exc:
            raise ValueError("Некорректное число") from exc
    return value


def calculate(first, operation, second):
    """Выполняет вычисление."""
    first = _parse_number(first)
    second = _parse_number(second)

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
