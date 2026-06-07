"""Canvas drawing helpers for geometry/visual topics."""

import tkinter as tk

OUTLINE = "#2a4d7a"
FILL = "#dbe5f0"
DIM = "#666"
RED = "#a04040"
FONT = ("Helvetica", 10)


def make_diagram_canvas(parent, w=240, h=180):
    return tk.Canvas(parent, width=w, height=h, bg="white",
                     highlightthickness=1, highlightbackground="#bbb")


def _dims(canvas):
    return int(canvas["width"]), int(canvas["height"])


def draw_rectangle(canvas, w_units, h_units):
    canvas.delete("all")
    W, H = _dims(canvas)
    pad = 36
    scale = min((W - 2 * pad) / w_units, (H - 2 * pad) / h_units)
    rw, rh = w_units * scale, h_units * scale
    x0 = (W - rw) / 2
    y0 = (H - rh) / 2
    canvas.create_rectangle(x0, y0, x0 + rw, y0 + rh,
                            outline=OUTLINE, width=2, fill=FILL)
    canvas.create_text(x0 + rw / 2, y0 - 14,
                       text=f"w = {w_units}", font=FONT)
    canvas.create_text(x0 - 20, y0 + rh / 2,
                       text=f"h = {h_units}", font=FONT)


def draw_triangle(canvas, base_units, h_units):
    canvas.delete("all")
    W, H = _dims(canvas)
    pad = 36
    scale = min((W - 2 * pad) / base_units, (H - 2 * pad) / h_units)
    bw, bh = base_units * scale, h_units * scale
    cx = W / 2
    by = (H + bh) / 2
    canvas.create_polygon(cx - bw / 2, by, cx + bw / 2, by, cx, by - bh,
                          outline=OUTLINE, width=2, fill=FILL)
    canvas.create_line(cx, by - bh, cx, by, dash=(3, 2), fill=DIM)
    canvas.create_text(cx, by + 14, text=f"base = {base_units}", font=FONT)
    canvas.create_text(cx + 26, by - bh / 2, text=f"h = {h_units}", font=FONT)


def draw_circle(canvas, r_units):
    canvas.delete("all")
    W, H = _dims(canvas)
    pad = 28
    r = min(W, H) / 2 - pad
    cx, cy = W / 2, H / 2
    canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                       outline=OUTLINE, width=2, fill=FILL)
    canvas.create_line(cx, cy, cx + r, cy, fill=RED, width=2)
    canvas.create_text(cx + r / 2, cy - 12,
                       text=f"r = {r_units}", font=FONT, fill=RED)
    canvas.create_oval(cx - 3, cy - 3, cx + 3, cy + 3, fill="black")


def draw_right_triangle(canvas, a_units, b_units, c_label="c"):
    canvas.delete("all")
    W, H = _dims(canvas)
    pad = 36
    scale = min((W - 2 * pad) / b_units, (H - 2 * pad) / a_units)
    bw, bh = b_units * scale, a_units * scale
    x0 = (W - bw) / 2
    y0 = (H + bh) / 2
    canvas.create_polygon(x0, y0, x0 + bw, y0, x0, y0 - bh,
                          outline=OUTLINE, width=2, fill=FILL)
    rsz = 8
    canvas.create_rectangle(x0, y0, x0 + rsz, y0 - rsz,
                            outline=OUTLINE)
    canvas.create_text(x0 + bw / 2, y0 + 14,
                       text=f"b = {b_units}", font=FONT)
    canvas.create_text(x0 - 20, y0 - bh / 2,
                       text=f"a = {a_units}", font=FONT)
    canvas.create_text(x0 + bw / 2 + 18, y0 - bh / 2 - 8,
                       text=f"{c_label} = ?", font=FONT, fill=RED)
