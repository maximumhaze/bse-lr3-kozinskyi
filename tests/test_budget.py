# -*- coding: utf-8 -*-
import pytest
import sys
sys.path.insert(0, '.')
from roamio.budget import Budget


def test_init_valid():
    # EP: позитивний - допустимий ліміт
    # Arrange
    # Act
    b = Budget(1000)
    # Assert
    assert b.limit == 1000

def test_init_zero():
    # BVA: межа 0 - позитивний
    # Arrange
    # Act
    b = Budget(0)
    # Assert
    assert b.limit == 0

def test_init_negative():
    # EP: негативний - від'ємний ліміт
    # Arrange Act Assert
    with pytest.raises(ValueError):
        Budget(-100)

def test_add_expense_valid():
    # EP: позитивний - допустима витрата
    # Arrange
    b = Budget(1000)
    # Act
    b.add_expense(200, "food")
    # Assert
    assert len(b.expenses) == 1

def test_add_expense_zero():
    # BVA: межа 0 - негативний
    # Arrange
    b = Budget(1000)
    # Act Assert
    with pytest.raises(ValueError):
        b.add_expense(0, "food")

def test_add_expense_negative():
    # EP: негативний - від'ємна сума
    # Arrange
    b = Budget(1000)
    # Act Assert
    with pytest.raises(ValueError):
        b.add_expense(-50, "food")

def test_add_expense_no_category():
    # EP: негативний - порожня категорія
    # Arrange
    b = Budget(1000)
    # Act Assert
    with pytest.raises(ValueError):
        b.add_expense(100, "")

def test_get_total():
    # EP: позитивний - сума кількох витрат
    # Arrange
    b = Budget(1000)
    b.add_expense(200, "food")
    b.add_expense(300, "transport")
    # Act
    total = b.get_total()
    # Assert
    assert total == 500

def test_get_remaining():
    # EP: позитивний - залишок бюджету
    # Arrange
    b = Budget(1000)
    b.add_expense(400, "food")
    # Act
    remaining = b.get_remaining()
    # Assert
    assert remaining == 600

def test_is_over_budget_false():
    # BVA: межа - не перевищено (999 < 1000)
    # Arrange
    b = Budget(1000)
    b.add_expense(999, "food")
    # Act Assert
    assert b.is_over_budget() == False

def test_is_over_budget_true():
    # BVA: межа+1 - перевищено (1001 > 1000)
    # Arrange
    b = Budget(1000)
    b.add_expense(1001, "food")
    # Act Assert
    assert b.is_over_budget() == True

def test_get_by_category():
    # EP: позитивний - фільтр за категорією
    # Arrange
    b = Budget(1000)
    b.add_expense(200, "food")
    b.add_expense(300, "transport")
    # Act
    result = b.get_expenses_by_category("food")
    # Assert
    assert len(result) == 1

def test_get_by_category_empty():
    # EP: негативний - порожня категорія
    # Arrange
    b = Budget(1000)
    # Act Assert
    with pytest.raises(ValueError):
        b.get_expenses_by_category("")