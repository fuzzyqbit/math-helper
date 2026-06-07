"""Screen frames — Home, Lesson, Practice, TestIntro, Test, Results."""

import os
import tkinter as tk

import progress
from calculator import MiniCalculator
from diagrams import make_diagram_canvas
from theme import (
    ACCENT, BAD_COLOR, BG, DEFAULT_DIFFICULTY, DIFFICULTIES, HAS_PIL,
    LOGO_PATH, OK_COLOR, PRACTICE_COUNT, TEST_COUNT, TEST_SECONDS_PER_Q,
    WARN_COLOR,
)
from topics import TOPICS
from widgets import FractionLabel, Scratchpad, make_scrollable

if HAS_PIL:
    from PIL import Image, ImageTk


def attach_calculator(parent):
    """Toolbar row + collapsible MiniCalculator. Returns calc widget."""
    row = tk.Frame(parent, bg=BG)
    row.pack(anchor="w", pady=(2, 0))
    holder = tk.Frame(parent, bg=BG)
    calc = MiniCalculator(holder)
    state = {"open": False}

    def toggle():
        if state["open"]:
            calc.pack_forget()
            holder.pack_forget()
            btn.config(text="Show calculator ▾")
            state["open"] = False
        else:
            holder.pack(anchor="w", pady=(4, 4))
            calc.pack(anchor="w")
            btn.config(text="Hide calculator ▴")
            state["open"] = True

    btn = tk.Button(row, text="Show calculator ▾", font=("Helvetica", 11),
                    command=toggle)
    btn.pack(side="left")
    return calc


# ---------------- screens ----------------

class HomeScreen(tk.Frame):
    def __init__(self, app):
        super().__init__(app, padx=24, pady=20, bg=BG)
        self.app = app

        if HAS_PIL and os.path.exists(LOGO_PATH):
            try:
                img = Image.open(LOGO_PATH)
                img.thumbnail((140, 140))
                self.logo_img = ImageTk.PhotoImage(img)
                tk.Label(self, image=self.logo_img, bg=BG).pack(pady=(0, 4))
            except Exception:
                pass

        tk.Label(self, text="Math Helper", font=("Helvetica", 26, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(0, 4))
        tk.Label(self, text="What do you need help with today?",
                 font=("Helvetica", 13), bg=BG).pack(pady=(0, 12))

        inner = make_scrollable(self)

        categories = {}
        for t in TOPICS:
            categories.setdefault(t["category"], []).append(t)

        for cat, items in categories.items():
            tk.Label(inner, text=cat, font=("Helvetica", 15, "bold"),
                     bg=BG, fg=ACCENT).pack(anchor="w", pady=(10, 4))
            for t in items:
                self._topic_button(inner, t)

    def _topic_button(self, parent, topic):
        s = progress.get_summary(topic["name"])
        row = tk.Frame(parent, bg=BG)
        row.pack(anchor="w", padx=20, pady=2, fill="x")
        tk.Button(row, text=topic["name"], width=28, anchor="w",
                  font=("Helvetica", 12),
                  command=lambda: self.pick(topic)).pack(side="left")
        if s:
            best = s.get("best_pct", 0)
            streak = s.get("current_streak", 0)
            badge = ""
            if progress.is_mastered(topic["name"]):
                badge = f"★ {best}%"
                color = OK_COLOR
            else:
                badge = f"best {best}%"
                color = WARN_COLOR if best >= 50 else "gray"
            if streak >= 2:
                badge += f"  · streak {streak}"
            tk.Label(row, text=badge, font=("Helvetica", 10, "italic"),
                     bg=BG, fg=color).pack(side="left", padx=10)

    def pick(self, topic):
        self.app.topic = topic
        self.app.show(LessonScreen)


class LessonScreen(tk.Frame):
    def __init__(self, app):
        super().__init__(app, padx=24, pady=20, bg=BG)
        self.app = app
        t = app.topic

        tk.Label(self, text=t["name"], font=("Helvetica", 22, "bold"),
                 bg=BG, fg=ACCENT).pack(anchor="w")
        tk.Label(self, text=t["category"], font=("Helvetica", 11, "italic"),
                 bg=BG, fg="gray").pack(anchor="w", pady=(0, 14))

        tk.Label(self, text="Example problem:", font=("Helvetica", 13, "bold"),
                 bg=BG).pack(anchor="w")
        self._example(t)

        tk.Label(self, text="Step-by-step walkthrough:",
                 font=("Helvetica", 13, "bold"), bg=BG).pack(anchor="w", pady=(10, 0))
        for i, step in enumerate(t["walkthrough"], 1):
            tk.Label(self, text=f"{i}.  {step}", font=("Helvetica", 12),
                     bg=BG, wraplength=820, justify="left"
                     ).pack(anchor="w", padx=18, pady=2)

        # difficulty selector
        diff_row = tk.Frame(self, bg=BG)
        diff_row.pack(anchor="w", pady=(18, 0))
        tk.Label(diff_row, text="Difficulty:",
                 font=("Helvetica", 12, "bold"), bg=BG).pack(side="left")
        self._diff_var = tk.StringVar(value=app.difficulty)
        for d in DIFFICULTIES:
            tk.Radiobutton(diff_row, text=d.capitalize(), value=d,
                           variable=self._diff_var, bg=BG,
                           font=("Helvetica", 11)).pack(side="left", padx=4)

        btn_row = tk.Frame(self, bg=BG)
        btn_row.pack(fill="x", pady=20)
        tk.Button(btn_row, text="← Back to topics",
                  command=lambda: app.show(HomeScreen)).pack(side="left")
        tk.Button(btn_row, text=f"Start {PRACTICE_COUNT} practice problems  →",
                  font=("Helvetica", 12, "bold"),
                  command=self._start).pack(side="right")

    def _start(self):
        self.app.difficulty = self._diff_var.get()
        self.app.show(PracticeScreen)

    def _example(self, t):
        frac = t.get("example_frac")
        if frac and t["name"] == "Add Fractions":
            n1, d1, n2, d2, rn, rd = frac
            row = tk.Frame(self, bg=BG)
            row.pack(anchor="w", padx=18, pady=(2, 10))
            FractionLabel(row, n1, d1).pack(side="left")
            tk.Label(row, text=" + ", font=("Helvetica", 16),
                     bg=BG).pack(side="left")
            FractionLabel(row, n2, d2).pack(side="left")
            tk.Label(row, text=" = ", font=("Helvetica", 16),
                     bg=BG).pack(side="left")
            FractionLabel(row, rn, rd).pack(side="left")
            return
        if frac and t["name"] == "Simplify Fraction":
            n1, d1, _, _, rn, rd = frac
            row = tk.Frame(self, bg=BG)
            row.pack(anchor="w", padx=18, pady=(2, 10))
            tk.Label(row, text="Simplify ", font=("Helvetica", 14),
                     bg=BG).pack(side="left")
            FractionLabel(row, n1, d1).pack(side="left")
            tk.Label(row, text=" = ", font=("Helvetica", 14),
                     bg=BG).pack(side="left")
            FractionLabel(row, rn, rd).pack(side="left")
            return
        tk.Label(self, text=t["example"], font=("Helvetica", 14),
                 bg=BG, fg=ACCENT).pack(anchor="w", padx=18, pady=(2, 10))


class PracticeScreen(tk.Frame):
    def __init__(self, app):
        super().__init__(app, padx=24, pady=16, bg=BG)
        self.app = app
        self.idx = 0
        self.correct_so_far = 0
        self.hint_shown = False
        self.problems = [app.topic["generate"](app.difficulty)
                         for _ in range(PRACTICE_COUNT)]

        self.header = tk.Label(self, text="", font=("Helvetica", 16, "bold"),
                               bg=BG, fg=ACCENT)
        self.header.pack(anchor="w")
        self.subhead = tk.Label(
            self, text="", bg=BG, fg="gray", font=("Helvetica", 11))
        self.subhead.pack(anchor="w", pady=(0, 10))

        # question + optional diagram side-by-side
        q_row = tk.Frame(self, bg=BG)
        q_row.pack(anchor="w", fill="x", pady=(4, 4))
        self.question = tk.Label(q_row, text="", font=("Helvetica", 17),
                                 bg=BG, wraplength=520, justify="left")
        self.question.pack(side="left", anchor="nw")
        self.diagram = make_diagram_canvas(q_row, 220, 160)
        self.diagram.pack(side="right", padx=(10, 0))

        if app.topic.get("needs_calc"):
            attach_calculator(self)

        self.scratchpad = Scratchpad(self, width=720, height=140)
        self.scratchpad.pack(anchor="w", pady=(6, 6))

        entry_row = tk.Frame(self, bg=BG)
        entry_row.pack(anchor="w", pady=4)
        tk.Label(entry_row, text="Your answer:", font=("Helvetica", 12),
                 bg=BG).pack(side="left")
        self.entry = tk.Entry(entry_row, font=("Helvetica", 14), width=20)
        self.entry.pack(side="left", padx=8)
        self.entry.bind("<Return>", lambda e: self.on_enter())
        self.submit_btn = tk.Button(entry_row, text="Submit",
                                    font=("Helvetica", 12, "bold"),
                                    command=self.submit)
        self.submit_btn.pack(side="left", padx=4)
        self.hint_btn = tk.Button(entry_row, text="Hint",
                                  font=("Helvetica", 11),
                                  command=self.show_hint)
        self.hint_btn.pack(side="left", padx=4)
        self.next_btn = tk.Button(entry_row, text="Next →",
                                  font=("Helvetica", 12),
                                  command=self.next_problem, state="disabled")
        self.next_btn.pack(side="left", padx=4)

        self.feedback = tk.Label(self, text="", font=("Helvetica", 12),
                                 bg=BG, wraplength=820, justify="left")
        self.feedback.pack(anchor="w", pady=(6, 4))

        tk.Button(self, text="Quit to topics",
                  command=lambda: app.show(HomeScreen)).pack(anchor="w", pady=(4, 0))

        self.render()

    def render(self):
        q, _, _, draw = self.problems[self.idx]
        self.header.config(text=f"Practice  {self.idx + 1} / {PRACTICE_COUNT}")
        self.subhead.config(text=f"Difficulty: {self.app.difficulty}   ·   "
                                  f"Correct so far: {self.correct_so_far} / {self.idx}")
        self.question.config(text=q)
        if draw:
            self.diagram.pack(side="right", padx=(10, 0))
            draw(self.diagram)
        else:
            self.diagram.delete("all")
            self.diagram.pack_forget()
        self.entry.delete(0, "end")
        self.entry.focus()
        self.feedback.config(text="")
        self.submit_btn.config(state="normal")
        self.hint_btn.config(state="normal")
        self.next_btn.config(state="disabled")
        self.scratchpad.clear()
        self.hint_shown = False

    def on_enter(self):
        if self.submit_btn["state"] == "normal":
            self.submit()
        else:
            self.next_problem()

    def show_hint(self):
        if self.hint_shown:
            return
        hint = self.app.topic["walkthrough"][0]
        self.feedback.config(text=f"Hint: {hint}", fg=WARN_COLOR)
        self.hint_shown = True
        self.hint_btn.config(state="disabled")

    def submit(self):
        _, ans, explain, _ = self.problems[self.idx]
        user = self.entry.get().strip()
        if not user:
            return
        ok = self.app.topic["check"](user, ans)
        if ok is None:
            self.feedback.config(
                text="Couldn't read that answer. Enter a number (or a/b for fractions).",
                fg=BAD_COLOR)
            return
        if ok:
            self.correct_so_far += 1
            self.feedback.config(text="✓ Correct!", fg=OK_COLOR)
        else:
            self.feedback.config(
                text=f"✗ Not quite. The answer is {ans}.\n\nWhy: {explain(user)}",
                fg=BAD_COLOR)
        self.subhead.config(text=f"Difficulty: {self.app.difficulty}   ·   "
                                  f"Correct so far: {self.correct_so_far} / {self.idx + 1}")
        self.submit_btn.config(state="disabled")
        self.hint_btn.config(state="disabled")
        self.next_btn.config(state="normal")
        self.next_btn.focus()

    def next_problem(self):
        self.idx += 1
        if self.idx >= PRACTICE_COUNT:
            self.app.show(TestIntroScreen)
        else:
            self.render()


class TestIntroScreen(tk.Frame):
    def __init__(self, app):
        super().__init__(app, padx=24, pady=20, bg=BG)
        self.app = app
        tk.Label(self, text="Ready for the test?",
                 font=("Helvetica", 24, "bold"), bg=BG, fg=ACCENT).pack(pady=30)
        tk.Label(self, text=f"{TEST_COUNT} questions. No feedback until the end.",
                 font=("Helvetica", 13), bg=BG).pack(pady=2)
        tk.Label(self, text=f"Difficulty: {app.difficulty}",
                 font=("Helvetica", 12, "italic"), bg=BG, fg="gray"
                 ).pack(pady=(2, 12))

        self._timed_var = tk.BooleanVar(value=app.timed)
        tk.Checkbutton(self,
                       text=f"Timed ({TEST_SECONDS_PER_Q}s per question)",
                       variable=self._timed_var, bg=BG,
                       font=("Helvetica", 12)).pack(pady=4)

        row = tk.Frame(self, bg=BG)
        row.pack(pady=30)
        tk.Button(row, text="More practice first",
                  command=lambda: app.show(PracticeScreen)).pack(side="left", padx=12)
        tk.Button(row, text="Start test", font=("Helvetica", 13, "bold"),
                  command=self._start).pack(side="left", padx=12)
        tk.Button(row, text="Back to lesson",
                  command=lambda: app.show(LessonScreen)).pack(side="left", padx=12)

    def _start(self):
        self.app.timed = self._timed_var.get()
        self.app.show(TestScreen)


class TestScreen(tk.Frame):
    def __init__(self, app, problems=None):
        super().__init__(app, padx=24, pady=16, bg=BG)
        self.app = app
        self.idx = 0
        if problems is None:
            self.problems = [app.topic["generate"](app.difficulty)
                             for _ in range(TEST_COUNT)]
        else:
            self.problems = problems
        self.total = len(self.problems)
        self.responses = []
        self._timer_id = None
        self._time_left = TEST_SECONDS_PER_Q

        head_row = tk.Frame(self, bg=BG)
        head_row.pack(anchor="w", fill="x")
        self.header = tk.Label(head_row, text="", font=("Helvetica", 16, "bold"),
                               bg=BG, fg=ACCENT)
        self.header.pack(side="left")
        self.timer_label = tk.Label(head_row, text="", font=("Helvetica", 14, "bold"),
                                    bg=BG, fg=BAD_COLOR)
        self.timer_label.pack(side="right")

        tk.Label(self, text="Test mode — answers shown at the end.",
                 bg=BG, fg="gray").pack(anchor="w", pady=(0, 10))

        q_row = tk.Frame(self, bg=BG)
        q_row.pack(anchor="w", fill="x", pady=(4, 4))
        self.question = tk.Label(q_row, text="", font=("Helvetica", 17),
                                 bg=BG, wraplength=520, justify="left")
        self.question.pack(side="left", anchor="nw")
        self.diagram = make_diagram_canvas(q_row, 220, 160)
        self.diagram.pack(side="right", padx=(10, 0))

        if app.topic.get("needs_calc"):
            attach_calculator(self)

        self.scratchpad = Scratchpad(self, width=720, height=140)
        self.scratchpad.pack(anchor="w", pady=(6, 6))

        entry_row = tk.Frame(self, bg=BG)
        entry_row.pack(anchor="w", pady=4)
        tk.Label(entry_row, text="Your answer:", font=("Helvetica", 12),
                 bg=BG).pack(side="left")
        self.entry = tk.Entry(entry_row, font=("Helvetica", 14), width=20)
        self.entry.pack(side="left", padx=8)
        self.entry.bind("<Return>", lambda e: self.submit())
        tk.Button(entry_row, text="Submit answer",
                  font=("Helvetica", 12, "bold"),
                  command=self.submit).pack(side="left", padx=6)

        self.warning = tk.Label(self, text="", bg=BG, fg=BAD_COLOR)
        self.warning.pack(anchor="w", pady=(6, 0))

        self.render()

    def render(self):
        q, _, _, draw = self.problems[self.idx]
        self.header.config(text=f"Test  {self.idx + 1} / {self.total}")
        self.question.config(text=q)
        if draw:
            self.diagram.pack(side="right", padx=(10, 0))
            draw(self.diagram)
        else:
            self.diagram.delete("all")
            self.diagram.pack_forget()
        self.entry.delete(0, "end")
        self.entry.focus()
        self.warning.config(text="")
        self.scratchpad.clear()
        if self.app.timed:
            self._time_left = TEST_SECONDS_PER_Q
            self._tick()
        else:
            self.timer_label.config(text="")

    def _tick(self):
        self.timer_label.config(text=f"{self._time_left}s")
        if self._time_left <= 0:
            self._timer_id = None
            self._timeout()
            return
        self._time_left -= 1
        self._timer_id = self.after(1000, self._tick)

    def _cancel_timer(self):
        if self._timer_id is not None:
            self.after_cancel(self._timer_id)
            self._timer_id = None

    def _timeout(self):
        q, ans, explain, _ = self.problems[self.idx]
        user = self.entry.get().strip() or "(no answer)"
        ok = False
        try:
            checked = self.app.topic["check"](user, ans)
            ok = bool(checked) if checked is not None else False
        except Exception:
            ok = False
        reason = explain(user) if not ok else ""
        self.responses.append((q, ans, user, ok, reason))
        self._advance()

    def submit(self):
        q, ans, explain, _ = self.problems[self.idx]
        user = self.entry.get().strip()
        if not user:
            self.warning.config(text="Please enter an answer.")
            return
        ok = self.app.topic["check"](user, ans)
        if ok is None:
            self.warning.config(text="Couldn't read that. Enter a number (or a/b for fractions).")
            return
        reason = explain(user) if not ok else ""
        self.responses.append((q, ans, user, bool(ok), reason))
        self._cancel_timer()
        self._advance()

    def _advance(self):
        self.idx += 1
        if self.idx >= self.total:
            self.app.test_responses = self.responses
            self.app.last_test_problems = self.problems
            self.app.show(ResultsScreen)
        else:
            self.render()

    def destroy(self):
        self._cancel_timer()
        super().destroy()


class ResultsScreen(tk.Frame):
    def __init__(self, app):
        super().__init__(app, padx=24, pady=20, bg=BG)
        self.app = app
        responses = app.test_responses
        problems = app.last_test_problems
        score = sum(1 for r in responses if r[3])
        total = len(responses)
        pct = round(100 * score / total) if total else 0

        if total > 0 and app.topic is not None:
            progress.record_attempt(app.topic["name"], score, total, app.difficulty)

        tk.Label(self, text="Test Results",
                 font=("Helvetica", 24, "bold"), bg=BG, fg=ACCENT).pack(pady=(0, 6))
        color = OK_COLOR if pct >= 80 else WARN_COLOR if pct >= 60 else BAD_COLOR
        tk.Label(self, text=f"Score:  {score} / {total}   ({pct}%)",
                 font=("Helvetica", 18, "bold"), bg=BG, fg=color).pack(pady=2)
        msg = ("Excellent — you've got it." if pct >= 80
               else "Solid. A bit more practice will lock it in." if pct >= 60
               else "Worth reviewing the lesson and trying again.")
        tk.Label(self, text=msg, font=("Helvetica", 12, "italic"),
                 bg=BG).pack(pady=(0, 10))

        # missed problems for retry
        missed_problems = [p for p, r in zip(problems, responses) if not r[3]]

        row = tk.Frame(self, bg=BG)
        row.pack(side="bottom", pady=14)
        tk.Button(row, text="Review lesson again",
                  command=lambda: app.show(LessonScreen)).pack(side="left", padx=6)
        tk.Button(row, text="More practice",
                  command=lambda: app.show(PracticeScreen)).pack(side="left", padx=6)
        if missed_problems:
            tk.Button(row, text=f"Retry {len(missed_problems)} missed",
                      font=("Helvetica", 11, "bold"),
                      command=lambda: app.show(TestScreen,
                                               problems=missed_problems)
                      ).pack(side="left", padx=6)
        tk.Button(row, text="Pick new topic",
                  command=lambda: app.show(HomeScreen)).pack(side="left", padx=6)

        inner = make_scrollable(self)
        for i, item in enumerate(responses, 1):
            q, ans, user, ok, reason = item
            mark = "✓" if ok else "✗"
            line_color = OK_COLOR if ok else BAD_COLOR
            tk.Label(inner, text=f"{mark}  {i}.  {q}",
                     bg=BG, fg=line_color, wraplength=820,
                     justify="left", font=("Helvetica", 11, "bold")
                     ).pack(anchor="w", pady=(6, 0))
            tk.Label(inner,
                     text=f"      your answer: {user}        correct: {ans}",
                     bg=BG, fg="gray", font=("Helvetica", 10)
                     ).pack(anchor="w", padx=18)
            if not ok and reason:
                tk.Label(inner, text=f"      Why: {reason}",
                         bg=BG, fg=BAD_COLOR, wraplength=800,
                         justify="left", font=("Helvetica", 10, "italic")
                         ).pack(anchor="w", padx=18, pady=(0, 4))
