from logistpro.validation import validate

def test_invalid_inputs():
    assert not validate(None)
    assert not validate([])
    assert not validate({})
    assert not validate({"distance": 5})
    assert not validate({"weight": 5})
    assert not validate({"distance": -1, "weight": 1})
    assert not validate({"distance": 1, "weight": -1})

def test_valid_input():
    assert validate({"distance": 0, "weight": 0})
    assert validate({"distance": 100, "weight": 20})