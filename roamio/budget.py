class Budget:
    # Клас для управління бюджетом подорожі

    def __init__(self, limit: float):
        # EP: ліміт не може бути від'ємним
        if limit < 0:
            raise ValueError("Ліміт бюджету не може бути від'ємним")
        self.limit = limit
        self.expenses = []

    def add_expense(self, amount: float, category: str):
        # Додає витрату до списку
        # EP: сума має бути більше нуля
        if amount <= 0:
            raise ValueError("Сума витрати має бути більше нуля")
        # EP: категорія не може бути порожньою
        if not category:
            raise ValueError("Категорія не може бути порожньою")
        self.expenses.append({"amount": amount, "category": category})

    def get_total(self) -> float:
        # Рахує загальну суму всіх витрат циклом
        total = 0
        for expense in self.expenses:
            total += expense["amount"]
        return total

    def get_remaining(self) -> float:
        # Повертає залишок бюджету
        return self.limit - self.get_total()

    def is_over_budget(self) -> bool:
        # BVA: перевіряє чи перевищено ліміт
        return self.get_total() > self.limit

    def get_expenses_by_category(self, category: str) -> list:
        # EP: категорія не може бути порожньою
        if not category:
            raise ValueError("Категорія не може бути порожньою")
        return [e for e in self.expenses if e["category"] == category]