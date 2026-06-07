"""Per-topic score persistence. JSON file alongside source."""

import json
import os
from datetime import date

PROGRESS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "progress.json")

MASTERY_THRESHOLD = 80  # percent


def _load():
    if not os.path.exists(PROGRESS_PATH):
        return {}
    try:
        with open(PROGRESS_PATH) as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def _save(data):
    try:
        with open(PROGRESS_PATH, "w") as f:
            json.dump(data, f, indent=2)
    except OSError:
        pass


def record_attempt(topic_name, score, total, difficulty):
    data = _load()
    rec = data.setdefault(topic_name, {
        "attempts": [],
        "best_pct": 0,
        "current_streak": 0,
        "total_problems": 0,
    })
    pct = round(100 * score / total) if total else 0
    rec["attempts"].append({
        "date": date.today().isoformat(),
        "score": score,
        "total": total,
        "pct": pct,
        "difficulty": difficulty,
    })
    rec["attempts"] = rec["attempts"][-30:]
    rec["best_pct"] = max(rec.get("best_pct", 0), pct)
    rec["current_streak"] = rec.get("current_streak", 0) + 1 if pct >= MASTERY_THRESHOLD else 0
    rec["total_problems"] = rec.get("total_problems", 0) + total
    _save(data)


def get_summary(topic_name):
    return _load().get(topic_name)


def is_mastered(topic_name):
    s = get_summary(topic_name)
    return s is not None and s.get("best_pct", 0) >= MASTERY_THRESHOLD
