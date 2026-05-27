# -*- coding: utf-8 -*-
import pytest
import sys
sys.path.insert(0, '.')
from roamio.budget import Budget


def test_init_valid():
    b = Budget(1000)
    assert b.limit == 1000

def test_init_zero():
    b = Budget(0)
    assert b.limit == 0

def test_init_negative():
    with pytest.raises(ValueError):
        Budget(-100)

def test_add_expense_valid():
    b = Budget(1000)
    b.add_expense(200, "їжа")
    assert len(b.expenses) == 1

def test_add_expense_zero():
    b = Budget(1000)
    with pytest.raises(ValueError):
        b.add_expense(0, "їжа")

def test_add_expense_negative():
    b = Budget(1000)
    with pytest.raises(ValueError):
        b.add_expense(-50, "їжа")

def test_add_expense_no_category():
    b = Budget(1000)
    with pytest.raises(ValueError):
        b.add_expense(100, "")

def test_get_total():
    b = Budget(1000)
    b.add_expense(200, "їжа")
    b.add_expense(300, "транспорт")
    assert b.get_total() == 500

def test_get_remaining():
    b = Budget(1000)
    b.add_expense(400, "їжа")
    assert b.get_remaining() == 600

def test_is_over_budget_false():
    b = Budget(1000)
    b.add_expense(999, "їжа")
    assert b.is_over_budget() == False

def test_is_over_budget_true():
    b = Budget(1000)
    b.add_expense(1001, "їжа")
    assert b.is_over_budget() == True

def test_get_by_category():
    b = Budget(1000)
    b.add_expense(200, "їжа")
    b.add_expense(300, "транспорт")
    result = b.get_expenses_by_category("їжа")
    assert len(result) == 1

def test_get_by_category_empty():
    b = Budget(1000)
    with pytest.raises(ValueError):
        b.get_expenses_by_category("")