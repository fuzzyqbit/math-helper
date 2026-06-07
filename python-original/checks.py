"""Answer-checking helpers and input parsers."""

from fractions import Fraction


def float_eq(user_str, expected, tol=1e-3):
    """Return True/False if parseable, None if not a number."""
    try:
        return abs(float(user_str) - float(expected)) < tol
    except ValueError:
        return None


def frac_eq(user_str, expected_frac):
    """Compare user input like '2/3' or '4' to expected Fraction."""
    try:
        s = user_str.replace(" ", "")
        if "/" in s:
            num, den = s.split("/", 1)
            uf = Fraction(int(num), int(den))
        else:
            uf = Fraction(int(s))
        return uf == expected_frac
    except (ValueError, ZeroDivisionError):
        return None


def num_check(tol=1e-3):
    return lambda u, a: float_eq(u, a, tol)


def frac_check(u, a):
    return frac_eq(u, a)


def parse_int(s):
    try:
        return int(s.strip())
    except (ValueError, AttributeError):
        return None


def parse_frac(s):
    try:
        s = s.replace(" ", "")
        if "/" in s:
            num, den = s.split("/", 1)
            return Fraction(int(num), int(den))
        return Fraction(int(s))
    except (ValueError, ZeroDivisionError, AttributeError):
        return None
