"""Тарифные правила и константы модуля расчёта доставки."""

from dataclasses import dataclass

@dataclass(frozen=True)
class DistanceTier:
    """Порог расстояния и базовая стоимость"""
    max_distance: float
    base_cost: float

@dataclass(frozen=True)
class WeightTier:
    """Порог веса и надбавка"""
    max_weight: float
    surcharge: float


DISTANCE_TIERS: tuple[DistanceTier, ...] = (
    DistanceTier(max_distance=10, base_cost=200),
    DistanceTier(max_distance=50, base_cost=350),
    DistanceTier(max_distance=100, base_cost=500),
)
BASE_OVER_100 = 500
PER_KM_OVER_100 = 5

WEIGHT_TIERS: tuple[WeightTier, ...] = (
    WeightTier(max_weight=1, surcharge=0),
    WeightTier(max_weight=5, surcharge=100),
    WeightTier(max_weight=20, surcharge=300),
)
BASE_OVER_20_KG = 300
PER_KG_OVER_20 = 50

TYPE_MULTIPLIERS: dict[str, float] = {
    "standard": 1.0,
    "express": 1.5,
    "same_day": 2.0,
}
DEFAULT_TYPE = "standard"

FRAGILE_EXTRA = 150
INSURANCE_PERCENT = 0.01
INSURANCE_MAX = 500
MIN_COST = 300
