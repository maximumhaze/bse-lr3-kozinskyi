# Лабораторна робота №3
**Проєкт:** Roamio — International Trip Planner

## 1. Тема та мета
Тема: Модульне тестування програмного модуля.
Мета: Реалізувати модуль Budget, написати модульні тести з покриттям ≥80%.

## 2. Вихідний код модуля
Файл: `roamio/budget.py`

## 3. Таблиця проектування тестів

| Тест-кейс | Вхідні дані | Очікуваний результат | Техніка | Статус |
| :--- | :--- | :--- | :--- | :--- |
| test_init_valid | limit=1000 | b.limit == 1000 | EP | pass |
| test_init_zero | limit=0 | b.limit == 0 | BVA | pass |
| test_init_negative | limit=-100 | ValueError | EP | pass |
| test_add_expense_valid | amount=200, category="food" | len(expenses)==1 | EP | pass |
| test_add_expense_zero | amount=0 | ValueError | BVA | pass |
| test_add_expense_negative | amount=-50 | ValueError | EP | pass |
| test_add_expense_no_category | category="" | ValueError | EP | pass |
| test_get_total | 200+300 | 500 | EP | pass |
| test_get_remaining | limit=1000, expense=400 | 600 | EP | pass |
| test_is_over_budget_false | expense=999, limit=1000 | False | BVA | pass |
| test_is_over_budget_true | expense=1001, limit=1000 | True | BVA | pass |
| test_get_by_category | category="food" | len==1 | EP | pass |
| test_get_by_category_empty | category="" | ValueError | EP | pass |

## 4. Вихідний код тестів
Файл: `tests/test_budget.py`

## 5. Покриття коду
Coverage: 100% (скріншот htmlcov/index.html)

## 6. Посилання на репозиторій
https://github.com/maximumhaze/bse-lr3-kozinskyi

## 7. Висновки
В ході роботи реалізовано модуль Budget з 6 методами. Написано 13 тестів які покривають позитивні та негативні сценарії з використанням технік EP та BVA. Досягнуто покриття 100%.