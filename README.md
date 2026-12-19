# LogistPro — модуль расчёта стоимости доставки

## Использование

```python
from logistpro import calc_delivery, format_result

cost = calc_delivery({
    "distance": 25,
    "weight": 3,
    "type": "express",
})
print(format_result(cost))  # 675.0 rub
```