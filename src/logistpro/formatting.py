"""Преобразовать стоимость в строку для пользователя."""

def format_result(cost: float | None) -> str:
    if cost is None:
        return "error: invalid input"
    return f"{cost} rub"
