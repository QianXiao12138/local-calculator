import pytest

from src.calculator import DIVISION_BY_ZERO_MESSAGE, Calculator
from src.history import CalculationHistory


class TestCalculationHistory:
    def test_add_entry(self):
        history = CalculationHistory()
        entry = history.add("2+3", "5")
        assert entry == "2+3 = 5"
        assert history.entries == ["2+3 = 5"]

    def test_newest_entry_first(self):
        history = CalculationHistory()
        history.add("1+1", "2")
        history.add("2+2", "4")
        assert history.entries == ["2+2 = 4", "1+1 = 2"]

    def test_max_entries_keeps_newest(self):
        history = CalculationHistory(max_entries=3)
        for i in range(5):
            history.add(f"{i}+1", str(i + 1))
        assert len(history.entries) == 3
        assert history.entries == ["4+1 = 5", "3+1 = 4", "2+1 = 3"]

    def test_clear(self):
        history = CalculationHistory()
        history.add("1+1", "2")
        history.clear()
        assert history.entries == []

    def test_invalid_max_entries(self):
        with pytest.raises(ValueError):
            CalculationHistory(max_entries=0)


class TestCalculatorHistory:
    def setup_method(self):
        self.calc = Calculator()

    def test_records_successful_calculation(self):
        self.calc.input_digit("2")
        self.calc.input_operator("+")
        self.calc.input_digit("3")
        entry = self.calc.calculate()
        assert entry == "2+3 = 5"
        assert self.calc.history.entries == ["2+3 = 5"]

    def test_does_not_record_division_by_zero(self):
        self.calc.input_digit("8")
        self.calc.input_operator("÷")
        self.calc.input_digit("0")
        assert self.calc.calculate() is None
        assert self.calc.history.entries == []

    def test_records_multiple_calculations(self):
        self.calc.input_digit("1")
        self.calc.input_operator("+")
        self.calc.input_digit("2")
        self.calc.calculate()

        self.calc.input_digit("3")
        self.calc.input_operator("×")
        self.calc.input_digit("4")
        self.calc.calculate()

        assert self.calc.history.entries == ["3×4 = 12", "1+2 = 3"]

    def test_respects_custom_history_limit(self):
        history = CalculationHistory(max_entries=2)
        calc = Calculator(history=history)
        for left, right, result in [("1", "1", "2"), ("2", "2", "4"), ("3", "3", "6")]:
            calc.input_digit(left)
            calc.input_operator("+")
            calc.input_digit(right)
            calc.calculate()
        assert history.entries == ["3+3 = 6", "2+2 = 4"]

    def test_no_record_when_no_pending_operation(self):
        assert self.calc.calculate() is None
        assert self.calc.history.entries == []

    def test_history_survives_clear(self):
        self.calc.input_digit("5")
        self.calc.input_operator("+")
        self.calc.input_digit("5")
        self.calc.calculate()
        self.calc.clear()
        assert self.calc.history.entries == ["5+5 = 10"]
