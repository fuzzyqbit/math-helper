"""Per-topic problem generators. Each returns (question, answer, explain, draw).

`draw` is either None or a callable taking a tkinter Canvas. Generators accept
an optional `difficulty` in {"easy", "medium", "hard"}.
"""

import math
import random
from fractions import Fraction

from checks import parse_int, parse_frac
from diagrams import (
    draw_circle, draw_rectangle, draw_right_triangle, draw_triangle,
)


# ------------ arithmetic ------------

def gen_addition(difficulty="medium"):
    if difficulty == "easy":
        a, b = random.randint(1, 10), random.randint(1, 10)
    elif difficulty == "hard":
        a, b = random.randint(50, 500), random.randint(50, 500)
    else:
        a, b = random.randint(1, 50), random.randint(1, 50)
    ans = a + b

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == a - b or u == b - a:
                hint = " It looks like you subtracted instead of added."
            elif u == a * b:
                hint = " It looks like you multiplied instead of added."
            elif u == ans - 1 or u == ans + 1:
                hint = " You're off by one — recount carefully."
        return (f"Add: {a} + {b} = {ans}. Line them up by place value, "
                f"carry tens where the column overflows.{hint}")
    return f"{a} + {b} = ?", ans, explain, None


def gen_subtraction(difficulty="medium"):
    if difficulty == "easy":
        a, b = random.randint(1, 10), random.randint(1, 10)
    elif difficulty == "hard":
        a, b = random.randint(50, 500), random.randint(50, 500)
    else:
        a, b = random.randint(1, 50), random.randint(1, 50)
    if b > a:
        a, b = b, a
    ans = a - b

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == a + b:
                hint = " It looks like you added instead of subtracted."
            elif u == b - a or u == -ans:
                hint = " You reversed the order — subtract the smaller from the larger."
            elif u == ans - 1 or u == ans + 1:
                hint = " You're off by one — check for a borrow mistake."
        return (f"Start with {a}, take {b} away: {a} − {b} = {ans}. "
                f"Borrow from the tens column when a digit underflows.{hint}")
    return f"{a} - {b} = ?", ans, explain, None


def gen_multiplication(difficulty="medium"):
    if difficulty == "easy":
        a, b = random.randint(2, 5), random.randint(2, 5)
    elif difficulty == "hard":
        a, b = random.randint(2, 20), random.randint(2, 20)
    else:
        a, b = random.randint(2, 12), random.randint(2, 12)
    ans = a * b

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == a + b:
                hint = " It looks like you added instead of multiplied."
            elif u in (ans - a, ans + a, ans - b, ans + b):
                hint = f" You're one group off — {a} × {b} means {a} added {b} times."
        return (f"Multiplication is repeated addition: {a} added {b} times. "
                f"{a} × {b} = {ans}.{hint}")
    return f"{a} × {b} = ?", ans, explain, None


def gen_division(difficulty="medium"):
    if difficulty == "easy":
        b = random.randint(2, 5)
        ans = random.randint(2, 5)
    elif difficulty == "hard":
        b = random.randint(2, 20)
        ans = random.randint(2, 20)
    else:
        b = random.randint(2, 12)
        ans = random.randint(2, 12)
    a = b * ans

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == a - b:
                hint = " It looks like you subtracted instead of divided."
            elif u == a * b:
                hint = " It looks like you multiplied instead of divided."
            elif u != 0 and a // u == b and u != ans:
                hint = " You swapped divisor and quotient."
        return (f"Ask: {b} times what equals {a}? Since {b} × {ans} = {a}, "
                f"{a} ÷ {b} = {ans}.{hint}")
    return f"{a} ÷ {b} = ?", ans, explain, None


# ------------ fractions ------------

def gen_add_fractions(difficulty="medium"):
    if difficulty == "easy":
        d_lo, d_hi = 2, 5
    elif difficulty == "hard":
        d_lo, d_hi = 2, 12
    else:
        d_lo, d_hi = 2, 9
    d1 = random.randint(d_lo, d_hi)
    d2 = random.randint(d_lo, d_hi)
    n1 = random.randint(1, d1 - 1)
    n2 = random.randint(1, d2 - 1)
    result = Fraction(n1, d1) + Fraction(n2, d2)
    lcd = d1 * d2 // math.gcd(d1, d2)
    nn1 = n1 * (lcd // d1)
    nn2 = n2 * (lcd // d2)

    def explain(user):
        u = parse_frac(user)
        hint = ""
        if u is not None:
            if u == Fraction(n1 + n2, d1 + d2):
                hint = (" Don't add numerators and denominators straight across "
                        "— find a common denominator first.")
            elif u == Fraction(nn1 + nn2, lcd) and u != result:
                hint = " Arithmetic was right but the final fraction isn't simplified."
        return (f"LCD of {d1} and {d2} is {lcd}. Rewrite: {n1}/{d1} = {nn1}/{lcd}, "
                f"{n2}/{d2} = {nn2}/{lcd}. Add numerators: {nn1+nn2}/{lcd} = {result}.{hint}")
    return f"{n1}/{d1} + {n2}/{d2} = ?   (enter as a/b)", result, explain, None


def gen_simplify(difficulty="medium"):
    if difficulty == "easy":
        num_hi, den_hi, mult_hi = 5, 6, 3
    elif difficulty == "hard":
        num_hi, den_hi, mult_hi = 12, 15, 6
    else:
        num_hi, den_hi, mult_hi = 9, 12, 5
    base = Fraction(random.randint(1, num_hi), random.randint(2, den_hi))
    mult = random.randint(2, mult_hi)
    n = base.numerator * mult
    d = base.denominator * mult
    g = math.gcd(n, d)

    def explain(user):
        u = parse_frac(user)
        hint = ""
        if u is not None:
            if u == Fraction(n, d) and u != base:
                hint = " You wrote the original back — divide top and bottom by the GCD."
        return (f"GCD of {n} and {d} is {g}. Divide: {n}÷{g} = {base.numerator}, "
                f"{d}÷{g} = {base.denominator}. Simplified: {base}.{hint}")
    return f"Simplify {n}/{d}   (enter as a/b)", base, explain, None


# ------------ algebra ------------

def gen_solve_linear(difficulty="medium"):
    if difficulty == "easy":
        a = random.randint(2, 5); x = random.randint(-5, 5); b = random.randint(-5, 5)
    elif difficulty == "hard":
        a = random.randint(2, 12); x = random.randint(-15, 15); b = random.randint(-15, 15)
    else:
        a = random.randint(2, 9); x = random.randint(-9, 9); b = random.randint(-9, 9)
    c = a * x + b
    sign = "+" if b >= 0 else "-"

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == c - b:
                hint = " You forgot to divide by the coefficient of x at the end."
            elif u == c + b:
                hint = " You added b instead of subtracting it — move the constant first."
        return (f"Subtract {b} from both sides: {a}x = {c - b}. "
                f"Divide by {a}: x = {c - b} ÷ {a} = {x}. "
                f"Check: {a}({x}) {sign} {abs(b)} = {c}. ✓{hint}")
    return f"Solve  {a}x {sign} {abs(b)} = {c}    (find x)", x, explain, None


def gen_evaluate(difficulty="medium"):
    if difficulty == "easy":
        a = random.randint(2, 4); b = random.randint(-5, 5); x = random.randint(-3, 3)
    elif difficulty == "hard":
        a = random.randint(2, 12); b = random.randint(-15, 15); x = random.randint(-10, 10)
    else:
        a = random.randint(2, 6); b = random.randint(-9, 9); x = random.randint(-5, 5)
    sign = "+" if b >= 0 else "-"
    ans = a * x + b

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == (a + x) * b or u == (a + x) + b:
                hint = " Order of operations: multiply before you add."
            elif u == a * (x + b):
                hint = " You added b to x before multiplying — do a × x first."
        return (f"Substitute x = {x}: {a}({x}) {sign} {abs(b)}. "
                f"Multiply: {a} × {x} = {a*x}. Add: {a*x} + ({b}) = {ans}.{hint}")
    return f"Evaluate  {a}x {sign} {abs(b)}  when x = {x}", ans, explain, None


# ------------ geometry ------------

def gen_area_rect(difficulty="medium"):
    if difficulty == "easy":
        w, h = random.randint(2, 8), random.randint(2, 8)
    elif difficulty == "hard":
        w, h = random.randint(5, 30), random.randint(5, 30)
    else:
        w, h = random.randint(2, 15), random.randint(2, 15)
    ans = w * h

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == 2 * (w + h):
                hint = " You computed perimeter (2w + 2h), not area."
            elif u == w + h:
                hint = " You added the sides instead of multiplying."
        return f"Area = w × h = {w} × {h} = {ans}.{hint}"

    return (f"Area of rectangle: width {w}, height {h}", ans, explain,
            lambda c: draw_rectangle(c, w, h))


def gen_area_triangle(difficulty="medium"):
    if difficulty == "easy":
        lo, hi = 2, 8
    elif difficulty == "hard":
        lo, hi = 4, 24
    else:
        lo, hi = 2, 14
    while True:
        b = random.randint(lo, hi)
        h = random.randint(lo, hi)
        if (b * h) % 2 == 0:
            ans = (b * h) // 2

            def explain(user, b=b, h=h, ans=ans):
                u = parse_int(user)
                hint = ""
                if u is not None:
                    if u == b * h:
                        hint = " Forgot to divide by 2 — triangle area is half of b × h."
                    elif u == b + h:
                        hint = " You added base and height instead of multiplying."
                return f"Area = (b × h) ÷ 2 = ({b} × {h}) ÷ 2 = {ans}.{hint}"

            return (f"Area of triangle: base {b}, height {h}", ans, explain,
                    lambda c, b=b, h=h: draw_triangle(c, b, h))


def gen_area_circle(difficulty="medium"):
    if difficulty == "easy":
        r = random.randint(2, 6)
    elif difficulty == "hard":
        r = random.randint(7, 20)
    else:
        r = random.randint(2, 10)
    ans = round(math.pi * r * r, 2)

    def explain(user):
        hint = ""
        try:
            u = float(user)
            if abs(u - 2 * math.pi * r) < 0.1:
                hint = " You computed circumference (2πr), not area."
            elif abs(u - math.pi * r) < 0.1:
                hint = " You used r instead of r²."
        except ValueError:
            pass
        return (f"Area = π × r² = π × {r*r} ≈ 3.14159 × {r*r} ≈ {ans}.{hint}")

    return (f"Area of circle: radius {r}. Use π≈3.14159, round to 2 decimals.",
            ans, explain, lambda c: draw_circle(c, r))


# ------------ trig ------------

def gen_trig(difficulty="medium"):
    fns = [("sin", math.sin), ("cos", math.cos), ("tan", math.tan)]
    if difficulty == "easy":
        choices = [0, 30, 45]
    elif difficulty == "hard":
        choices = [0, 30, 45, 60, 90, 120, 135, 150]
    else:
        choices = [0, 30, 45, 60]
    fn_name, fn = random.choice(fns)
    deg = random.choice(choices)
    val = round(fn(math.radians(deg)), 3)

    def explain(user):
        hint = ""
        try:
            u = float(user)
            if fn_name == "sin" and abs(u - round(math.cos(math.radians(deg)), 3)) < 0.01:
                hint = " You may have computed cos instead of sin."
            elif fn_name == "cos" and abs(u - round(math.sin(math.radians(deg)), 3)) < 0.01:
                hint = " You may have computed sin instead of cos."
        except ValueError:
            pass
        return f"{fn_name}({deg}°) ≈ {val}. Use the unit circle or calculator.{hint}"

    return f"{fn_name}({deg}°) = ?   Round to 3 decimals.", val, explain, None


def gen_pythagorean(difficulty="medium"):
    if difficulty == "easy":
        pool = [(3, 4, 5), (6, 8, 10)]
    elif difficulty == "hard":
        pool = [(8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]
    else:
        pool = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25)]
    a, b, c = random.choice(pool)

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == a + b:
                hint = " You added the legs — square them first, then take √ of the sum."
            elif u == a * a + b * b:
                hint = " You forgot the final square-root step."
        return (f"a² + b² = c². {a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}. "
                f"c = √{a*a + b*b} = {c}.{hint}")

    return (f"Right triangle with legs a={a}, b={b}. Find hypotenuse c.", c,
            explain, lambda canvas, a=a, b=b: draw_right_triangle(canvas, a, b))


# ------------ new topics ------------

def gen_exponent(difficulty="medium"):
    if difficulty == "easy":
        base = random.randint(2, 5); exp = random.randint(2, 3)
    elif difficulty == "hard":
        base = random.randint(2, 10); exp = random.randint(2, 6)
    else:
        base = random.randint(2, 7); exp = random.randint(2, 4)
    ans = base ** exp

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == base * exp:
                hint = f" You multiplied — but {base}^{exp} means {base} multiplied by itself {exp} times."
            elif u == base + exp:
                hint = " You added — exponent means repeated multiplication."
        chain = " × ".join([str(base)] * exp)
        return f"{base}^{exp} = {chain} = {ans}.{hint}"
    return f"{base}^{exp} = ?", ans, explain, None


def gen_percent(difficulty="medium"):
    if difficulty == "easy":
        pct = random.choice([10, 25, 50, 75, 100])
        whole = random.choice([20, 40, 60, 80, 100])
    elif difficulty == "hard":
        pct = random.randint(1, 99)
        whole = random.randint(10, 500)
    else:
        pct = random.choice([10, 20, 25, 30, 40, 50, 60, 75])
        whole = random.choice([20, 40, 50, 80, 100, 200])
    raw = pct * whole / 100
    ans = round(raw, 2)

    def explain(user):
        hint = ""
        try:
            u = float(user)
            if abs(u - pct) < 0.01:
                hint = " You returned the percentage itself — multiply by the whole too."
            elif abs(u - whole) < 0.01:
                hint = " You returned the whole — multiply it by the percentage as a decimal."
        except ValueError:
            pass
        return (f"{pct}% of {whole} = ({pct} / 100) × {whole} = {pct/100} × {whole} = {ans}.{hint}")
    return f"What is {pct}% of {whole}?", ans, explain, None


def gen_pemdas(difficulty="medium"):
    op1 = random.choice(["+", "-"])
    op2 = random.choice(["*", "/"])
    if difficulty == "easy":
        lo, hi = 2, 9
    elif difficulty == "hard":
        lo, hi = 2, 20
    else:
        lo, hi = 2, 12
    a = random.randint(lo, hi)
    c = random.randint(2, 6)
    b = random.randint(2, 6) * c if op2 == "/" else random.randint(lo, hi)
    expr_text = f"{a} {op1} {b} {op2} {c}"
    second = b * c if op2 == "*" else b // c
    ans = a + second if op1 == "+" else a - second

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if op1 == "+" and u == (a + b) * c if op2 == "*" else False:
                hint = " You went left-to-right — multiplication/division comes first."
            elif u == ans + c or u == ans - c:
                hint = " Check the second operation again."
        sym = {"*": "×", "/": "÷", "+": "+", "-": "−"}
        return (f"Order of operations: do {sym[op2]} first. "
                f"{b} {sym[op2]} {c} = {second}. Then {a} {sym[op1]} {second} = {ans}.{hint}")
    return f"Evaluate  {expr_text}", ans, explain, None


def gen_sqrt(difficulty="medium"):
    if difficulty == "easy":
        base = random.randint(2, 8)
    elif difficulty == "hard":
        base = random.randint(10, 25)
    else:
        base = random.randint(3, 15)
    n = base * base

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None:
            if u == n // 2:
                hint = " You divided by 2 — √n is not n/2."
            elif u * u != n:
                hint = " Try squaring your answer and see if you get the original number."
        return f"√{n} = {base}, because {base} × {base} = {n}.{hint}"
    return f"√{n} = ?", base, explain, None


def gen_negatives(difficulty="medium"):
    if difficulty == "easy":
        lo, hi = -10, 10
    elif difficulty == "hard":
        lo, hi = -50, 50
    else:
        lo, hi = -20, 20
    a = random.randint(lo, hi)
    b = random.randint(lo, hi)
    op = random.choice(["+", "-"])
    if op == "+":
        ans = a + b
        expr = f"({a}) + ({b})"
    else:
        ans = a - b
        expr = f"({a}) - ({b})"

    def explain(user):
        u = parse_int(user)
        hint = ""
        if u is not None and u == -ans:
            hint = " Sign is flipped — careful when subtracting a negative or adding two negatives."
        if op == "+":
            body = (f"Same signs: add magnitudes, keep sign. Different signs: "
                    f"subtract, take sign of larger. {a} + {b} = {ans}.")
        else:
            body = (f"Subtracting is adding the opposite: {a} − ({b}) = {a} + ({-b}) = {ans}.")
        return body + hint
    return f"Evaluate  {expr}", ans, explain, None
