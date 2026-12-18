from logistpro import calc_delivery, calculate, format_result


def test_calculate_alias():
    data = {"distance": 25, "weight": 3, "type": "express"}
    assert calculate(data) == calc_delivery(data)


def test_format_result():
    assert format_result(None) == "error: invalid input"
    assert format_result(300.0) == "300.0 rub"