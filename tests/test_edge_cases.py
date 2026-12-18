from logistpro import calc_delivery

def test_min_cost_applied():
    assert calc_delivery({"distance": 0, "weight": 0, "type": "standard"}) == 300.0

def test_known_examples():
    assert calc_delivery({"distance": 5, "weight": 0.5, "type": "standard"}) == 300.0
    assert calc_delivery({"distance": 25, "weight": 3, "type": "express"}) == 675.0
    assert calc_delivery({
        "distance": 150, "weight": 25, "type": "same_day",
        "fragile": True, "value": 10000,
    }) == 2850.0
    assert calc_delivery({"distance": 10, "weight": 1, "type": "standard"}) == 300.0
    assert calc_delivery({"distance": 50, "weight": 5, "type": "standard"}) == 450.0
    assert calc_delivery({"distance": 100, "weight": 20, "type": "standard"}) == 800.0


def test_invalid_returns_none():
    assert calc_delivery(None) is None
    assert calc_delivery({}) is None