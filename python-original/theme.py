"""Constants — colors, counts, asset paths, optional Pillow flag."""

import os

try:
    from PIL import Image, ImageTk  # noqa: F401
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

LOGO_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "math_logo.jpeg")

PRACTICE_COUNT = 5
TEST_COUNT = 5

DIFFICULTIES = ("easy", "medium", "hard")
DEFAULT_DIFFICULTY = "medium"

TEST_SECONDS_PER_Q = 60

BG = "#f5f5f0"
ACCENT = "#2a4d7a"
OK_COLOR = "#2a7a2a"
BAD_COLOR = "#a04040"
WARN_COLOR = "#a08040"
