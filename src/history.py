"""Calculation history storage without GUI dependencies."""

from __future__ import annotations

DEFAULT_MAX_ENTRIES = 20


class CalculationHistory:
    """Stores recent calculation records as 'expression = result' strings."""

    def __init__(self, max_entries: int = DEFAULT_MAX_ENTRIES) -> None:
        if max_entries < 1:
            raise ValueError("max_entries must be at least 1")
        self._max_entries = max_entries
        self._entries: list[str] = []

    @property
    def entries(self) -> list[str]:
        """Newest entries first."""
        return list(self._entries)

    @property
    def max_entries(self) -> int:
        return self._max_entries

    def add(self, expression: str, result: str) -> str:
        """Record one calculation and return the formatted entry."""
        entry = f"{expression} = {result}"
        self._entries.insert(0, entry)
        if len(self._entries) > self._max_entries:
            del self._entries[self._max_entries :]
        return entry

    def clear(self) -> None:
        self._entries.clear()
