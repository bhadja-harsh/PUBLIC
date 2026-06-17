"""Unit tests for the tuples module."""

import pytest

from src.tuples import (
    modify_tuple_element,
    remove_empty_tuples,
    separate_student_records,
)


class TestSeparateStudentRecords:
    """Tests for separate_student_records."""

    def test_basic_separation(self):
        students = [(1, "Alice", 20), (2, "Bob", 21), (3, "Charlie", 22)]
        roll_nos, names, ages = separate_student_records(students)
        assert roll_nos == [1, 2, 3]
        assert names == ["Alice", "Bob", "Charlie"]
        assert ages == [20, 21, 22]

    def test_single_student(self):
        students = [(42, "Eve", 19)]
        roll_nos, names, ages = separate_student_records(students)
        assert roll_nos == [42]
        assert names == ["Eve"]
        assert ages == [19]

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="Student list cannot be empty"):
            separate_student_records([])

    def test_preserves_order(self):
        students = [(3, "C", 30), (1, "A", 10), (2, "B", 20)]
        roll_nos, names, ages = separate_student_records(students)
        assert roll_nos == [3, 1, 2]
        assert names == ["C", "A", "B"]
        assert ages == [30, 10, 20]

    def test_duplicate_entries(self):
        students = [(1, "Alice", 20), (1, "Alice", 20)]
        roll_nos, names, ages = separate_student_records(students)
        assert roll_nos == [1, 1]
        assert names == ["Alice", "Alice"]
        assert ages == [20, 20]


class TestRemoveEmptyTuples:
    """Tests for remove_empty_tuples."""

    def test_removes_empty(self):
        result = remove_empty_tuples([(), ("a", "b"), (), ("c",)])
        assert result == [("a", "b"), ("c",)]

    def test_all_empty(self):
        result = remove_empty_tuples([(), (), ()])
        assert result == []

    def test_no_empty(self):
        data = [("x",), ("y", "z")]
        result = remove_empty_tuples(data)
        assert result == [("x",), ("y", "z")]

    def test_empty_input_list(self):
        result = remove_empty_tuples([])
        assert result == []

    def test_mixed_types_in_tuples(self):
        result = remove_empty_tuples([(1, "a"), (), (3.14,)])
        assert result == [(1, "a"), (3.14,)]

    def test_single_element_tuples(self):
        result = remove_empty_tuples([("a",), (), ("b",), ()])
        assert result == [("a",), ("b",)]


class TestModifyTupleElement:
    """Tests for modify_tuple_element."""

    def test_modify_first_element(self):
        result = modify_tuple_element(("a", "b", "c"), 0, "x")
        assert result == ("x", "b", "c")

    def test_modify_last_element(self):
        result = modify_tuple_element(("a", "b", "c"), 2, "z")
        assert result == ("a", "b", "z")

    def test_modify_middle_element(self):
        result = modify_tuple_element((1, 2, 3, 4, 5), 2, 99)
        assert result == (1, 2, 99, 4, 5)

    def test_single_element_tuple(self):
        result = modify_tuple_element(("only",), 0, "new")
        assert result == ("new",)

    def test_index_out_of_range_raises(self):
        with pytest.raises(IndexError, match="out of range"):
            modify_tuple_element(("a", "b"), 5, "x")

    def test_negative_index_raises(self):
        with pytest.raises(IndexError, match="out of range"):
            modify_tuple_element(("a", "b"), -1, "x")

    def test_original_unchanged(self):
        original = ("a", "b", "c")
        modify_tuple_element(original, 1, "x")
        assert original == ("a", "b", "c")

    def test_type_change(self):
        result = modify_tuple_element(("a", "b", "c"), 1, 42)
        assert result == ("a", 42, "c")
