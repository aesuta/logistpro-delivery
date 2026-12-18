"""Валидация входных данных."""

def validate(data: object) -> bool:
    
    if data is None or not isinstance(data, dict):
        return False
    if "distance" not in data or "weight" not in data:
        return False
    if data["distance"] < 0 or data["weight"] < 0:
        return False
    return True
