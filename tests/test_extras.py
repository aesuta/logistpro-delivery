import pytest
from logistpro.calculator import fragile_extra, insurance_cost

def test_fragile():
    assert fragile_extra(True) == 150
    assert fragile_extra(False) == 0

@pytest.mark.parametrize("value,expected", [
    (0, 0), (-100, 0), (100, 1), (10000, 100), (100000, 500),
])
def test_insurance(value, expected):
    assert insurance_cost(value) == pytest.approx(expected)