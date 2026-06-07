# Math Helper

Interactive math tutor — lessons, practice problems with per-mistake feedback, timed tests, scratchpad, mini calculator, geometry diagrams, and per-topic progress tracking. Pure static site, runs entirely in the browser. Also includes the original Python/tkinter implementation under `python-original/`.

## Run locally

Any static file server works. Examples:

```sh
# python (uses system python, no deps)
python3 -m http.server 8000

# or node
npx http-server -p 8000
```

Open <http://localhost:8000>.

## Deploy to GitHub Pages

1. Push this repo to GitHub.
2. Repo → **Settings** → **Pages** → **Source**: "GitHub Actions".
3. The included `.github/workflows/pages.yml` deploys on every push to `main`.

Or, simpler manual route: Settings → Pages → "Deploy from a branch" → `main`, root `/`.

## Project layout

```
index.html             entry document
style.css              all styles
math_logo.jpeg         optional, hides itself if missing
js/
  app.js               routing + screens
  topics.js            topic registry
  generators.js        problem generators (18 topics × 3 difficulties)
  checks.js            answer checkers + parsers
  fraction.js          Fraction class
  diagrams.js          Canvas shape drawing
  calculator.js        mini scientific calculator
  scratchpad.js        mouse/touch drawing pad
  progress.js          localStorage persistence
python-original/       tkinter version (reference)
```

## Features

- 18 topics across Arithmetic, Fractions, Algebra, Geometry, Trigonometry
- Three difficulty levels per topic (easy / medium / hard)
- Per-mistake feedback that detects common errors (e.g., used perimeter formula for area, swapped sin/cos, didn't simplify the fraction)
- Hint button on practice (shows the first walkthrough step)
- Scratchpad for showing work (mouse + touch)
- Mini calculator on topics that need one (Square Root, Area of Circle, Trig, Pythagorean) — trig in degrees, includes `π`, `√`, `^`
- Visual diagrams for Rectangle, Triangle, Circle, Right Triangle problems
- Pretty fraction rendering (numerator / bar / denominator)
- Optional 60s-per-question test timer
- Retry-missed-problems button on results
- Per-topic mastery tracking (★ badge, best %, current streak) in localStorage

## Calculator safety

User input is regex-restricted to digits, basic operators, parentheses, and the whitelisted lowercase identifiers (`pi`, `e`, `sqrt`, `sin`, `cos`, `tan`, `abs`) before being passed to `Function()`. There's no server, no other users, no transport — the calc is local execution in the same browser session.
