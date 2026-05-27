class Budget:
    """Модуль розрахунку бюджету подорожі"""

    def __init__(self, limit: float):
        if limit < 0:
            raise ValueError("Ліміт бюджету не може бути від'ємним")
        self.limit = limit
        self.expenses = []

    def add_expense(self, amount: float, category: str):
        """Додати витрату"""
        if amount <= 0:
            raise ValueError("Сума витрати має бути більше нуля")
        if not category:
            raise ValueError("Категорія не може бути порожньою")
        self.expenses.append({"amount": amount, "category": category})

    def get_total(self) -> float:
        """Розрахувати загальну суму витрат"""
        total = 0
        for expense in self.expenses:
            total += expense["amount"]
        return total

    def get_remaining(self) -> float:
        """Залишок бюджету"""
        return self.limit - self.get_total()

    def is_over_budget(self) -> bool:
        """Перевірити чи перевищено бюджет"""
        return self.get_total() > self.limit

    def get_expenses_by_category(self, category: str) -> list:
        """Отримати витрати за категорією"""
        if not category:
            raise ValueError("Категорія не може бути порожньою")
        return [e for e in self.expenses if e["category"] == category]