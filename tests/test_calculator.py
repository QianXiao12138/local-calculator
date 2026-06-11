import pytest

from src.calculator import (
    DIVISION_BY_ZERO_MESSAGE,
    Calculator,
    DivisionByZeroError,
    apply_operation,
)


class TestApplyOperation:
    def test_add(self):
        assert apply_operation(2, "+", 3) == 5

    def test_subtract(self):
        assert apply_operation(10, "-", 4) == 6

    def test_multiply(self):
        assert apply_operation(3, "×", 7) == 21

    def test_divide(self):
        assert apply_operation(8, "÷", 2) == 4

    def test_divide_by_zero_raises(self):
        with pytest.raises(DivisionByZeroError, match=DIVISION_BY_ZERO_MESSAGE):
            apply_operation(5, "÷", 0)


class TestCalculator:
    def setup_method(self):
        self.calc = Calculator()

    def test_initial_display(self):
        assert self.calc.display == "0"

    def test_input_digits(self):
        self.calc.input_digit("1")
        self.calc.input_digit("2")
        assert self.calc.display == "12"

    def test_decimal_input(self):
        self.calc.input_digit("3")
        self.calc.input_decimal()
        self.calc.input_digit("1")
        self.calc.input_digit("4")
        assert self.calc.display == "3.14"

    def test_simple_addition(self):
        self.calc.input_digit("2")
        self.calc.input_operator("+")
        self.calc.input_digit("3")
        self.calc.calculate()
        assert self.calc.display == "5"

    def test_left_to_right_not_precedence(self):
        self.calc.input_digit("1")
        self.calc.input_operator("+")
        self.calc.input_digit("2")
        self.calc.input_operator("×")
        self.calc.input_digit("3")
        self.calc.calculate()
        assert self.calc.display == "9"

    def test_division_by_zero_on_equals(self):
        self.calc.input_digit("8")
        self.calc.input_operator("÷")
        self.calc.input_digit("0")
        self.calc.calculate()
        assert self.calc.display == DIVISION_BY_ZERO_MESSAGE
        assert self.calc.has_error

    def test_division_by_zero_on_next_operator(self):
        self.calc.input_digit("5")
        self.calc.input_operator("÷")
        self.calc.input_digit("0")
        self.calc.input_operator("+")
        assert self.calc.display == DIVISION_BY_ZERO_MESSAGE

    def test_clear_resets_state(self):
        self.calc.input_digit("9")
        self.calc.input_operator("+")
        self.calc.input_digit("1")
        self.calc.clear()
        assert self.calc.display == "0"
        assert not self.calc.has_error

    def test_backspace_removes_last_digit(self):
        self.calc.input_digit("1")
        self.calc.input_digit("2")
        self.calc.input_digit("3")
        self.calc.backspace()
        assert self.calc.display == "12"

    def test_backspace_after_error_clears(self):
        self.calc.input_digit("1")
        self.calc.input_operator("÷")
        self.calc.input_digit("0")
        self.calc.calculate()
        self.calc.backspace()
        assert self.calc.display == "0"

    def test_continuous_operations(self):
        self.calc.input_digit("1")
        self.calc.input_operator("+")
        self.calc.input_digit("2")
        self.calc.input_operator("+")
        self.calc.input_digit("3")
        self.calc.calculate()
        assert self.calc.display == "6"
