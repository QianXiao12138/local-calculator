"""Pure calculator logic without GUI dependencies."""

from __future__ import annotations

from src.history import CalculationHistory, DEFAULT_MAX_ENTRIES

DIVISION_BY_ZERO_MESSAGE = "不能除以 0"


class DivisionByZeroError(Exception):
    """Raised when dividing by zero."""


def apply_operation(left: float, operator: str, right: float) -> float:
    """Apply a binary operator to two operands."""
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator in ("×", "*"):
        return left * right
    if operator in ("÷", "/"):
        if right == 0:
            raise DivisionByZeroError(DIVISION_BY_ZERO_MESSAGE)
        return left / right
    raise ValueError(f"Unsupported operator: {operator}")


def normalize_operator(operator: str) -> str:
    """Map display operators to internal form."""
    mapping = {"*": "×", "/": "÷"}
    return mapping.get(operator, operator)


def format_number(value: float) -> str:
    """Format a number for display and history entries."""
    if value == int(value):
        return str(int(value))
    text = f"{value:.10f}".rstrip("0").rstrip(".")
    return text or "0"


class Calculator:
    """Left-to-right calculator (e.g. 1+2×3 = 9)."""

    def __init__(self, history: CalculationHistory | None = None) -> None:
        self._history = history or CalculationHistory()
        self.reset()

    def reset(self) -> None:
        self._accumulator: float | None = None
        self._pending_op: str | None = None
        self._display = "0"
        self._fresh_operand = True
        self._error: str | None = None

    @property
    def history(self) -> CalculationHistory:
        return self._history

    @property
    def display(self) -> str:
        return self._error or self._display

    @property
    def has_error(self) -> bool:
        return self._error is not None

    def _current_value(self) -> float:
        if not self._display or self._display == ".":
            return 0.0
        return float(self._display)

    def _set_display_number(self, value: float) -> None:
        self._display = format_number(value)

    def _clear_error(self) -> None:
        if self._error:
            self.reset()

    def input_digit(self, digit: str) -> None:
        if digit not in "0123456789":
            raise ValueError(f"Invalid digit: {digit}")
        self._clear_error()
        if self._fresh_operand:
            self._display = digit
            self._fresh_operand = False
        else:
            if self._display == "0":
                self._display = digit
            else:
                self._display += digit

    def input_decimal(self) -> None:
        self._clear_error()
        if self._fresh_operand:
            self._display = "0."
            self._fresh_operand = False
        elif "." not in self._display:
            self._display += "."

    def input_operator(self, operator: str) -> None:
        operator = normalize_operator(operator)
        if operator not in ("+", "-", "×", "÷"):
            raise ValueError(f"Invalid operator: {operator}")
        self._clear_error()

        try:
            current = self._current_value()
            if self._accumulator is None:
                self._accumulator = current
            elif not self._fresh_operand and self._pending_op is not None:
                self._accumulator = apply_operation(
                    self._accumulator, self._pending_op, current
                )
                self._set_display_number(self._accumulator)
            elif self._fresh_operand and self._pending_op is not None:
                pass
            else:
                self._accumulator = current

            self._pending_op = operator
            self._fresh_operand = True
        except DivisionByZeroError as exc:
            self._error = str(exc)
            self._accumulator = None
            self._pending_op = None
            self._fresh_operand = True

    def calculate(self) -> str | None:
        """Evaluate the pending operation. Returns the history entry if recorded."""
        self._clear_error()
        if self._pending_op is None or self._accumulator is None:
            return None

        expression = (
            f"{format_number(self._accumulator)}"
            f"{self._pending_op}"
            f"{format_number(self._current_value())}"
        )

        try:
            result = apply_operation(
                self._accumulator, self._pending_op, self._current_value()
            )
            self._set_display_number(result)
            entry = self._history.add(expression, self._display)
            self._accumulator = None
            self._pending_op = None
            self._fresh_operand = True
            return entry
        except DivisionByZeroError as exc:
            self._error = str(exc)
            self._accumulator = None
            self._pending_op = None
            self._fresh_operand = True
            return None

    def clear(self) -> None:
        self.reset()

    def backspace(self) -> None:
        if self._error:
            self.reset()
            return
        if self._fresh_operand:
            return
        if len(self._display) <= 1 or (self._display.startswith("-") and len(self._display) == 2):
            self._display = "0"
            self._fresh_operand = True
        else:
            self._display = self._display[:-1]
            if self._display in ("", "-", "."):
                self._display = "0"
                self._fresh_operand = True
