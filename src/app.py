"""CustomTkinter GUI for the local calculator."""

from __future__ import annotations

import customtkinter as ctk

from src.calculator import Calculator, normalize_operator

BUTTONS = [
    ("C", "cmd"), ("⌫", "cmd"), ("", "noop"), ("÷", "op"),
    ("7", "digit"), ("8", "digit"), ("9", "digit"), ("×", "op"),
    ("4", "digit"), ("5", "digit"), ("6", "digit"), ("-", "op"),
    ("1", "digit"), ("2", "digit"), ("3", "digit"), ("+", "op"),
    ("0", "digit"), (".", "decimal"), ("=", "equals"),
]

KEY_BINDINGS = {
    "0": "digit", "1": "digit", "2": "digit", "3": "digit", "4": "digit",
    "5": "digit", "6": "digit", "7": "digit", "8": "digit", "9": "digit",
    ".": "decimal", "+": "op", "-": "op", "*": "op", "/": "op",
    "Return": "equals", "KP_Enter": "equals", "Escape": "cmd", "BackSpace": "cmd",
}


class CalculatorApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.calculator = Calculator()

        self.title("Calculator")
        self.geometry("360x640")
        self.minsize(320, 560)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.display_var = ctk.StringVar(value="0")
        self._build_ui()
        self._bind_keys()
        self._refresh_history()

    def _build_ui(self) -> None:
        display = ctk.CTkEntry(
            self,
            textvariable=self.display_var,
            font=ctk.CTkFont(size=36, weight="bold"),
            justify="right",
            height=72,
        )
        display.configure(state="readonly")
        display.pack(fill="x", padx=16, pady=(16, 12))

        grid = ctk.CTkFrame(self, fg_color="transparent")
        grid.pack(fill="x", padx=16, pady=(0, 8))

        history_label = ctk.CTkLabel(
            self,
            text="历史记录",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w",
        )
        history_label.pack(fill="x", padx=16, pady=(4, 4))

        self.history_box = ctk.CTkTextbox(
            self,
            height=120,
            font=ctk.CTkFont(size=13),
            activate_scrollbars=True,
        )
        self.history_box.configure(state="disabled")
        self.history_box.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for col in range(4):
            grid.grid_columnconfigure(col, weight=1)
        for row in range(5):
            grid.grid_rowconfigure(row, weight=1)

        for index, (label, kind) in enumerate(BUTTONS):
            if not label:
                continue

            row, col = divmod(index, 4)
            colspan = 1
            if label == "0":
                row, col, colspan = 4, 0, 2
            elif label == ".":
                row, col = 4, 2
            elif label == "=":
                row, col = 4, 3

            btn = ctk.CTkButton(
                grid,
                text=label,
                font=ctk.CTkFont(size=22, weight="bold"),
                height=64,
                command=lambda l=label, k=kind: self._on_button(l, k),
            )
            btn.grid(
                row=row,
                column=col,
                columnspan=colspan,
                padx=6,
                pady=6,
                sticky="nsew",
            )

    def _bind_keys(self) -> None:
        self.bind("<Key>", self._on_key)

    def _refresh_display(self) -> None:
        self.display_var.set(self.calculator.display)

    def _refresh_history(self) -> None:
        self.history_box.configure(state="normal")
        self.history_box.delete("1.0", "end")
        entries = self.calculator.history.entries
        if entries:
            self.history_box.insert("1.0", "\n".join(entries))
        else:
            self.history_box.insert("1.0", "暂无记录")
        self.history_box.configure(state="disabled")

    def _on_button(self, label: str, kind: str) -> None:
        if kind == "digit":
            self.calculator.input_digit(label)
        elif kind == "decimal":
            self.calculator.input_decimal()
        elif kind == "op":
            self.calculator.input_operator(label)
        elif kind == "equals":
            if self.calculator.calculate() is not None:
                self._refresh_history()
        elif kind == "cmd":
            if label == "C":
                self.calculator.clear()
            elif label == "⌫":
                self.calculator.backspace()
        self._refresh_display()

    def _on_key(self, event) -> None:
        char = event.char
        keysym = event.keysym

        if char in KEY_BINDINGS:
            kind = KEY_BINDINGS[char]
            if kind == "digit":
                self.calculator.input_digit(char)
            elif kind == "decimal":
                self.calculator.input_decimal()
            elif kind == "op":
                self.calculator.input_operator(normalize_operator(char))
            self._refresh_display()
            return

        if keysym in KEY_BINDINGS:
            kind = KEY_BINDINGS[keysym]
            if kind == "equals":
                if self.calculator.calculate() is not None:
                    self._refresh_history()
            elif kind == "cmd":
                if keysym == "Escape":
                    self.calculator.clear()
                elif keysym == "BackSpace":
                    self.calculator.backspace()
            self._refresh_display()


def main() -> None:
    app = CalculatorApp()
    app.mainloop()


if __name__ == "__main__":
    main()
