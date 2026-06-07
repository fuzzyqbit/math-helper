"""Reusable tkinter widgets — scratchpad and scrollable container."""

import tkinter as tk

from theme import BG


class Scratchpad(tk.Frame):
    """Mouse-drawn scratch canvas for showing work. Pen / eraser / clear."""

    def __init__(self, parent, width=680, height=180):
        super().__init__(parent, bg=BG)
        self.tool = "pen"
        self._last = None

        toolbar = tk.Frame(self, bg=BG)
        toolbar.pack(anchor="w")
        tk.Label(toolbar, text="Scratchpad — show your work:",
                 font=("Helvetica", 11, "bold"), bg=BG).pack(side="left")
        self.pen_btn = tk.Button(toolbar, text="Pen", width=6,
                                 command=lambda: self.set_tool("pen"))
        self.pen_btn.pack(side="left", padx=(12, 2))
        self.eraser_btn = tk.Button(toolbar, text="Eraser", width=6,
                                    command=lambda: self.set_tool("eraser"))
        self.eraser_btn.pack(side="left", padx=2)
        tk.Button(toolbar, text="Clear", width=6,
                  command=self.clear).pack(side="left", padx=2)

        self.canvas = tk.Canvas(self, width=width, height=height,
                                bg="white", highlightthickness=1,
                                highlightbackground="#bbb", cursor="pencil")
        self.canvas.pack(anchor="w", pady=(4, 0))
        self.canvas.bind("<ButtonPress-1>", self._press)
        self.canvas.bind("<B1-Motion>", self._drag)
        self.canvas.bind("<ButtonRelease-1>", self._release)
        self.set_tool("pen")

    def set_tool(self, tool):
        self.tool = tool
        self.pen_btn.config(relief="sunken" if tool == "pen" else "raised")
        self.eraser_btn.config(relief="sunken" if tool == "eraser" else "raised")
        if hasattr(self, "canvas"):
            self.canvas.config(cursor="pencil" if tool == "pen" else "dotbox")

    def clear(self):
        self.canvas.delete("all")

    def _press(self, e):
        self._last = (e.x, e.y)

    def _drag(self, e):
        if self._last is None:
            self._last = (e.x, e.y)
            return
        if self.tool == "pen":
            self.canvas.create_line(self._last[0], self._last[1], e.x, e.y,
                                    fill="black", width=2,
                                    capstyle="round", smooth=True)
        else:
            r = 10
            self.canvas.create_rectangle(e.x - r, e.y - r, e.x + r, e.y + r,
                                         fill="white", outline="white")
        self._last = (e.x, e.y)

    def _release(self, _e):
        self._last = None


class FractionLabel(tk.Canvas):
    """Render a fraction with numerator over horizontal bar over denominator."""

    def __init__(self, parent, numerator, denominator, font_size=18, bg=BG):
        super().__init__(parent, bg=bg, highlightthickness=0)
        self.set(numerator, denominator, font_size)

    def set(self, numerator, denominator, font_size=18):
        self.delete("all")
        num = str(numerator)
        den = str(denominator)
        font = ("Helvetica", font_size)
        # measure
        tmp = self.create_text(0, 0, text=num, font=font, anchor="nw")
        nb = self.bbox(tmp); self.delete(tmp)
        tmp = self.create_text(0, 0, text=den, font=font, anchor="nw")
        db = self.bbox(tmp); self.delete(tmp)
        n_w = nb[2] - nb[0]; n_h = nb[3] - nb[1]
        d_w = db[2] - db[0]; d_h = db[3] - db[1]
        bar_w = max(n_w, d_w) + 10
        height = n_h + d_h + 8
        self.config(width=bar_w + 4, height=height)
        cx = (bar_w + 4) / 2
        self.create_text(cx, 0, text=num, font=font, anchor="n")
        bar_y = n_h + 3
        self.create_line(2, bar_y, bar_w + 2, bar_y, fill="black", width=2)
        self.create_text(cx, bar_y + 2, text=den, font=font, anchor="n")


def make_scrollable(parent):
    """Returns inner frame to pack children into; canvas+scrollbar wired up."""
    wrap = tk.Frame(parent, bg=BG)
    wrap.pack(fill="both", expand=True)
    canvas = tk.Canvas(wrap, borderwidth=0, highlightthickness=0, bg=BG)
    scroll = tk.Scrollbar(wrap, orient="vertical", command=canvas.yview)
    inner = tk.Frame(canvas, bg=BG)
    inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=inner, anchor="nw")
    canvas.configure(yscrollcommand=scroll.set)
    canvas.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    return inner
