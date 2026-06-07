"""Top-level Tk application — owns shared state and swaps screens."""

import tkinter as tk

from screens import HomeScreen
from theme import BG, DEFAULT_DIFFICULTY


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Math Helper")
        self.geometry("900x820")
        self.minsize(760, 680)
        self.configure(bg=BG)

        self.topic = None
        self.difficulty = DEFAULT_DIFFICULTY
        self.timed = False
        self.test_responses = []
        self.last_test_problems = []
        self.current_frame = None
        self.show(HomeScreen)

    def show(self, screen_cls, **kwargs):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = screen_cls(self, **kwargs)
        self.current_frame.pack(fill="both", expand=True)
