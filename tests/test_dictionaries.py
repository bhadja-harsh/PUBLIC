"""Unit tests for the dictionaries module."""

import pytest

from src.dictionaries import (
    char_frequency,
    compute_grocery_bill,
    concatenate_dicts,
    department_salary_stats,
    is_dict_empty,
)


class TestConcatenateDicts:
    """Tests for concatenate_dicts."""

    def test_two_dicts(self):
        result = concatenate_dicts({"a": 1}, {"b": 2})
        assert result == {"a": 1, "b": 2}

    def test_three_dicts(self):
        result = concatenate_dicts({"a": 1}, {"b": 2}, {"c": 3})
        assert result == {"a": 1, "b": 2, "c": 3}

    def test_overlapping_keys_last_wins(self):
        result = concatenate_dicts({"a": 1}, {"a": 2}, {"a": 3})
        assert result == {"a": 3}

    def test_empty_dicts(self):
        result = concatenate_dicts({}, {}, {})
        assert result == {}

    def test_single_dict(self):
        result = concatenate_dicts({"x": 10})
        assert result == {"x": 10}

    def test_no_dicts(self):
        result = concatenate_dicts()
        assert result == {}

    def test_mixed_value_types(self):
        result = concatenate_dicts({"a": 1}, {"b": "two"}, {"c": [3]})
        assert result == {"a": 1, "b": "two", "c": [3]}


class TestIsDictEmpty:
    """Tests for is_dict_empty."""

    def test_empty_dict(self):
        assert is_dict_empty({}) is True

    def test_non_empty_dict(self):
        assert is_dict_empty({"key": "value"}) is False

    def test_single_entry(self):
        assert is_dict_empty({"a": 1}) is False

    def test_dict_with_none_value(self):
        assert is_dict_empty({None: None}) is False


class TestDepartmentSalaryStats:
    """Tests for department_salary_stats."""

    def test_single_department(self):
        employees = {1: [(101, 50000), (102, 60000), (103, 45000)]}
        result = department_salary_stats(employees)
        assert result == {1: {"min": 45000, "max": 60000}}

    def test_multiple_departments(self):
        employees = {
            1: [(101, 50000), (102, 60000)],
            2: [(201, 30000), (202, 80000)],
        }
        result = department_salary_stats(employees)
        assert result == {
            1: {"min": 50000, "max": 60000},
            2: {"min": 30000, "max": 80000},
        }

    def test_single_employee(self):
        employees = {1: [(101, 50000)]}
        result = department_salary_stats(employees)
        assert result == {1: {"min": 50000, "max": 50000}}

    def test_equal_salaries(self):
        employees = {1: [(101, 50000), (102, 50000)]}
        result = department_salary_stats(employees)
        assert result == {1: {"min": 50000, "max": 50000}}

    def test_empty_department_raises(self):
        employees = {1: []}
        with pytest.raises(ValueError, match="Department 1 has no employees"):
            department_salary_stats(employees)

    def test_empty_input(self):
        result = department_salary_stats({})
        assert result == {}


class TestCharFrequency:
    """Tests for char_frequency."""

    def test_simple_string(self):
        result = char_frequency("hello")
        assert result == {"h": 1, "e": 1, "l": 2, "o": 1}

    def test_empty_string(self):
        result = char_frequency("")
        assert result == {}

    def test_single_char(self):
        result = char_frequency("a")
        assert result == {"a": 1}

    def test_repeated_char(self):
        result = char_frequency("aaaa")
        assert result == {"a": 4}

    def test_with_spaces(self):
        result = char_frequency("a b c")
        assert result == {"a": 1, " ": 2, "b": 1, "c": 1}

    def test_special_characters(self):
        result = char_frequency("!@#!")
        assert result == {"!": 2, "@": 1, "#": 1}

    def test_case_sensitive(self):
        result = char_frequency("AaAa")
        assert result == {"A": 2, "a": 2}


class TestComputeGroceryBill:
    """Tests for compute_grocery_bill."""

    def test_basic_bill(self):
        prices = {"apple": 1.50, "bread": 2.00}
        quantities = {"apple": 3, "bread": 2}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert len(items) == 2
        assert total == pytest.approx(8.50)
        assert warnings == []

    def test_single_item(self):
        prices = {"milk": 3.00}
        quantities = {"milk": 1}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert len(items) == 1
        assert items[0]["subtotal"] == pytest.approx(3.00)
        assert total == pytest.approx(3.00)

    def test_missing_item_in_prices(self):
        prices = {"apple": 1.50}
        quantities = {"apple": 2, "banana": 5}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert len(items) == 1
        assert total == pytest.approx(3.00)
        assert "banana" in warnings

    def test_empty_cart(self):
        prices = {"apple": 1.50}
        quantities = {}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert items == []
        assert total == pytest.approx(0.0)
        assert warnings == []

    def test_zero_quantity(self):
        prices = {"apple": 1.50}
        quantities = {"apple": 0}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert len(items) == 1
        assert total == pytest.approx(0.0)

    def test_line_item_details(self):
        prices = {"eggs": 4.00}
        quantities = {"eggs": 2}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert items[0] == {
            "item": "eggs",
            "quantity": 2,
            "price": 4.00,
            "subtotal": 8.00,
        }

    def test_all_items_missing_from_prices(self):
        prices = {}
        quantities = {"apple": 1, "bread": 2}
        items, total, warnings = compute_grocery_bill(prices, quantities)
        assert items == []
        assert total == pytest.approx(0.0)
        assert set(warnings) == {"apple", "bread"}
