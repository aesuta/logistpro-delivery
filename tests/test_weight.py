import pytest
from logistpro.calculator import weight_surcharge

@pytest.mark.parametrize("weight,expected", [
    (0, 0), (1, 0),
    (1.01, 100), (5, 100),
    (5.01, 300), (20, 300),
    (20.01, 300.5), (25, 550),
])
def test_weight_surcharge(weight, expected):
    assert weight_surcharge(weight) == pytest.approx(expected)
