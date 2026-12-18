
"""Расчёт стоимости доставки."""

from . import config
from .models import DeliveryInput
from .validation import validate


def base_cost(distance: float) -> float:
    """Базовая стоимость по расстоянию."""
    for tier in config.DISTANCE_TIERS:
        if distance <= tier.max_distance:
            return tier.base_cost
    return config.BASE_OVER_100 + (distance - 100) * config.PER_KM_OVER_100


def weight_surcharge(weight: float) -> float:
    """Надбавка за вес."""
    for tier in config.WEIGHT_TIERS:
        if weight <= tier.max_weight:
            return tier.surcharge
    return config.BASE_OVER_20_KG + (weight - 20) * config.PER_KG_OVER_20


def type_multiplier(delivery_type: str) -> float:
    """Множитель по типу доставки."""
    return config.TYPE_MULTIPLIERS.get(
        delivery_type,
        config.TYPE_MULTIPLIERS[config.DEFAULT_TYPE],
    )


def fragile_extra(fragile: bool) -> float:
    """Надбавка за хрупкость."""
    return config.FRAGILE_EXTRA if fragile else 0.0


def insurance_cost(value: float) -> float:
    """Стоимость страхования."""
    if value <= 0:
        return 0.0
    return min(value * config.INSURANCE_PERCENT, config.INSURANCE_MAX)


def calc_delivery(data: dict | None) -> float | None:
    """Рассчитать стоимость доставки."""
    if not validate(data):
        return None

    payload = DeliveryInput.from_dict(data)

    total = base_cost(payload.distance)
    total += weight_surcharge(payload.weight)
    total *= type_multiplier(payload.delivery_type)
    total += fragile_extra(payload.fragile)
    total += insurance_cost(payload.value)
    total = max(total, config.MIN_COST)
    return round(total, 2)


def calculate(data: dict | None) -> float | None:
    """Вызов calc_delivery() для совместимости со старым кодом."""
    return calc_delivery(data)
