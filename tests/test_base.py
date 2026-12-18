import pytest
from logistpro.calculator import base_cost

@pytest.mark.parametrize("distance,expected", [
    (0, 200), (10, 200),
    (10.01, 350), (50, 350),
    (50.01, 500), (100, 500),
    (100.01, 500.05), (150, 750), (200, 1000),
])
def test_base_cost(distance, expected):
    assert base_cost(distance) == pytest.approx(expected)
