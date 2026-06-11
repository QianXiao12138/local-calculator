"""Pure calculator logic without GUI dependencies."""

from __future__ import annotations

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


class Calculator:
    """Left-to-right calculator (e.g. 1+2×3 = 9)."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._accumulator: float | None = None
        self._pending_op: str | None = None
        self._display = "0"
        self._fresh_operand = True
        self._error: str | None = None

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
        if value == int(value):
            self._display = str(int(value))
        else:
            text = f"{value:.10f}".rstrip("0").rstrip(".")
            self._display = text or "0"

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

    def calculate(self) -> None:
        self._clear_error()
        if self._pending_op is None or self._accumulator is None:
            return

        try:
            result = apply_operation(
                self._accumulator, self._pending_op, self._current_value()
            )
            self._set_display_number(result)
            self._accumulator = None
            self._pending_op = None
            self._fresh_operand = True
        except DivisionByZeroError as exc:
            self._error = str(exc)
            self._accumulator = None
            self._pending_op = None
            self._fresh_operand = True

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
