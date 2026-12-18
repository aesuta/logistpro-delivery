"""Входные данные для расчёта доставки."""

from dataclasses import dataclass

@dataclass(frozen=True)
class DeliveryInput:
    distance: float
    weight: float
    delivery_type: str = "standard"
    fragile: bool = False
    value: float = 0.0

    @classmethod
    def from_dict(cls, data: dict) -> "DeliveryInput":
        return cls(
            distance=data["distance"],
            weight=data["weight"],
            delivery_type=data.get("type", "standard"),
            fragile=(data.get("fragile", False) == True),
            value=data.get("value", 0) or 0,
        )