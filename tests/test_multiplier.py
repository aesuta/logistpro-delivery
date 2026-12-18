import pytest
from logistpro.calculator import type_multiplier


@pytest.mark.parametrize("t,expected", [
    ("standard", 1.0), ("express", 1.5), ("same_day", 2.0),
    ("unknown", 1.0), ("", 1.0),
])
def test_type_multiplier(t, expected):
    assert type_multiplier(t) == expected