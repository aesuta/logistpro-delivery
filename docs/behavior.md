#    Входные данные

Функция calc_delivery(data) принимает dict:
расстояние(км) - distance (тип: number, обязательный)
вес(кг) - weight (тип: number, обязательный)
тип(срочность) - type (тип: string, необязательный, по умолчанию: 'standard') standard / express / same_day
хрупкий груз - fragile  (тип: bool, необязательный, по умолчанию: 'False')
общая стоимость (руб) - value (тип: number, необязательный, по умолчанию: 0)

#    Правила расчёта

1. База по расстоянию:
   - 0-10 -> 200
   - 10-50 -> 350
   - 50-100 -> 500
   - >100 -> 500 + (d - 100) * 5

2. Надбавка за вес:
   - 0-1 -> 0
   - 1-5 -> 100
   - 5-20 -> 300
   - >20 -> 300 + (w - 20) * 50

3. Множитель по типу:
   - standard -> 1.0
   - express -> 1.5
   - same_day -> 2.0
   - неизвестный -> 1.0

4. Хрупкость: +150

5. Страхование: min(value * 0.01, 500)

6. Минимум: итог не меньше 300

7. Округление: round(res, 2)

#    Валидация

Возвращает None если:
- data is None или не dict
- нет ключа distance или weight
- distance < 0 или weight < 0

#    Граничные случаи

- distance = 10 -> база 200 (не 350)
- distance = 10.01 -> база 350
- weight = 1 -> надбавка 0
- weight = 1.01 -> надбавка 100
- weight = 20 -> надбавка 300
- weight = 20.01 -> надбавка 300.5
- fragile = 1 -> +150 (1 == True)
- fragile = "yes" -> +0 ("yes" != True)
- type = "unknown" -> множитель 1.0
- value < 0 -> страхование 0
- distance = 0, weight = 0 -> 300.0 (минимум)

#    Обратная совместимость

- calculate(data) — псевдоним calc_delivery(data)
- format_result(None) -> "error: invalid input"
- format_result(300.0) -> "300.0 rub"