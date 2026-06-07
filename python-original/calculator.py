"""Mini calculator widget for topics that need one (circles, trig, Pythagorean)."""

import math
import tkinter as tk

from theme import ACCENT, BG


_SAFE_NAMES = {
    "pi": math.pi,
    "e": math.e,
    "sqrt": math.sqrt,
    "sin": lambda d: math.sin(math.radians(d)),
    "cos": lambda d: math.cos(math.radians(d)),
    "tan": lambda d: math.tan(math.radians(d)),
    "abs": abs,
    "round": round,
    "pow": pow,
}


def safe_eval(expr):
    """Evaluate a calculator expression. Returns (ok, value_or_error_message)."""
    if not expr.strip():
        return False, ""
    try:
        result = eval(expr, {"__builtins__": {}}, _SAFE_NAMES)
        return True, result
    except ZeroDivisionError:
        return False, "÷0"
    except (SyntaxError, NameError, TypeError, ValueError):
        return False, "Error"


class MiniCalculator(tk.Frame):
    """Hidden-by-default calculator that toggles into the screen.

    Trig functions take degrees (so sin(30) = 0.5). π available as the
    button labeled 'π'. √ inserts 'sqrt('. Use ^ for powers? No — use **.
    """

    def __init__(self, parent):
        super().__init__(parent, bg=BG, bd=1, relief="groove", padx=6, pady=6)

        tk.Label(self, text="Calculator  (trig in degrees)",
                 font=("Helvetica", 10, "bold"), bg=BG,
                 fg=ACCENT).grid(row=0, column=0, columnspan=5, sticky="w")

        self.display = tk.Entry(self, font=("Courier", 14), width=28,
                                justify="right", bd=2, relief="sunken")
        self.display.grid(row=1, column=0, columnspan=5,
                          padx=2, pady=(4, 6), sticky="ew")
        self.display.bind("<Return>", lambda _e: self._press("="))

        # (label, insert_text or None for control)
        layout = [
            [("7", "7"), ("8", "8"), ("9", "9"), ("÷", "/"), ("C", None)],
            [("4", "4"), ("5", "5"), ("6", "6"), ("×", "*"), ("⌫", None)],
            [("1", "1"), ("2", "2"), ("3", "3"), ("−", "-"), ("(", "(")],
            [("0", "0"), (".", "."), ("**", "**"), ("+", "+"), (")", ")")],
            [("π", "pi"), ("√", "sqrt("), ("sin", "sin("),
             ("cos", "cos("), ("tan", "tan(")],
            [("=", None)],
        ]

        for r, row in enumerate(layout, start=2):
            for c, (label, insert) in enumerate(row):
                if label == "=":
                    btn = tk.Button(self, text=label, width=28,
                                    font=("Helvetica", 11, "bold"),
                                    bg="#dde6f0",
                                    command=lambda: self._press("="))
                    btn.grid(row=r, column=0, columnspan=5,
                             padx=2, pady=2, sticky="ew")
                else:
                    cmd = (lambda txt=insert: self._insert(txt)) if insert is not None \
                        else (lambda lbl=label: self._press(lbl))
                    tk.Button(self, text=label, width=4,
                              font=("Helvetica", 11),
                              command=cmd).grid(row=r, column=c, padx=2, pady=2)

    def _insert(self, text):
        self.display.insert("end", text)
        self.display.focus()

    def _press(self, ctrl):
        if ctrl == "C":
            self.display.delete(0, "end")
        elif ctrl == "⌫":
            cur = self.display.get()
            self.display.delete(0, "end")
            self.display.insert(0, cur[:-1])
        elif ctrl == "=":
            ok, value = safe_eval(self.display.get())
            self.display.delete(0, "end")
            if ok:
                if isinstance(value, float):
                    value = round(value, 6)
                self.display.insert(0, str(value))
            else:
                self.display.insert(0, value or "Error")
        self.display.focus()
