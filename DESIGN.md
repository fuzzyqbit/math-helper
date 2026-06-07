# Math Helper — Design Notes

Single-file tkinter app. Stdlib only (no pip install needed).

## Run

```
python3 math_helper.py
```

## Flow

```
HomeScreen → LessonScreen → PracticeScreen (5 problems)
                              → TestIntroScreen → TestScreen (5 problems) → ResultsScreen
```

Frame swap: `App.show(ScreenClass)` destroys the current frame and packs the next.

## Topic registry

Each topic in `TOPICS` is a dict:

| key           | meaning                                                    |
|---------------|------------------------------------------------------------|
| `name`        | shown on home button + lesson header                       |
| `category`    | groups topics on home screen                               |
| `example`     | one example problem text                                   |
| `walkthrough` | list of strings, rendered as numbered steps                |
| `generate`    | callable → `(question_str, answer)` for random problems    |
| `check`       | callable(user_str, expected) → True / False / None         |

`None` from a checker = user input was unparseable. Treated as a "try again" prompt rather than wrong answer.

## Decisions

- **Scope**: broad K-12 — arithmetic, fractions, algebra, geometry, trig (13 topics).
- **Problem generation**: parameterized random per topic (infinite unique problems, deterministic answers).
- **Answer checking**: text entry, numeric with `tol=1e-3` (or `0.01`–`0.05` for trig/circle). Fractions parsed with `fractions.Fraction`.
- **Counts**: 5 practice + 5 test (constants `PRACTICE_COUNT` / `TEST_COUNT`).
- **Practice mode**: immediate feedback + correct answer on miss.
- **Test mode**: silent until end, then per-question review with score and color-coded message.

## Adding a topic

1. Write a `gen_xxx()` function returning `(question_str, answer)`.
2. Append a dict to `TOPICS` with `name`, `category`, `example`, `walkthrough`, `generate`, `check`.
3. Reuse `num_check()` or `frac_check` unless something custom is needed.

## Files

- `math_helper.py` — the entire app.
- `DESIGN.md` — this file.
