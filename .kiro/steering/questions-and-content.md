---
inclusion: fileMatch
fileMatchPattern: ["components/questions.py", "components/question_screen.py", "components/settings.py"]
---

# Questions & Educational Content Guidelines

## Question bank structure (`components/questions.py`)
Every topic key maps to a dict with three difficulty lists:
```python
QUESTIONS = {
    "topic_id": {
        "Beginner":     [...],
        "Intermediate": [...],
        "Advanced":     [...],
    }
}
```

## Question dict format
```python
{
    # Required
    "type":         "fill_blank",        # fill_blank | matrix_fill | truth_table | geometry_fill | prob_grid
    "text":         "If f(x) = 2x + 1, find f(3).",
    "template":     "f(3) = {0}",        # {0},{1}… mark input boxes
    "blanks":       [["7"]],             # list of accepted-answer lists per blank
    "placeholders": ["output"],          # hint text shown inside the blank box

    # Optional but strongly recommended
    "step":         "Step 2/3 – Evaluate a function",
    "topic":        "math_functions",
    "difficulty":   "Beginner",
    "course": {                          # Course Lab theory card
        "title":   "Evaluating Functions",
        "theory":  "Substitute the input value for x, then simplify.",
        "example": "f(x) = 2x + 1  →  f(3) = 2(3) + 1 = 7",
        "widget":  "formula_card",       # formula_card | gate_sim | bit_weights | interactive_demo
    },
}
```

## Accepted-answers list
- Each blank gets a **list** of accepted strings so alternative forms all pass:
  ```python
  "blanks": [["0.5", "1/2", ".5"]]
  ```
- Normalisation strips whitespace and leading `+`. Case-insensitive for letters.
- For symmetric pairs (e.g. roots `x=2, x=3` in either order) list all forms — the engine handles symmetric checking automatically.

## Difficulty calibration
| Tier | Expected prior knowledge | Timer |
|------|--------------------------|-------|
| Beginner | Recall / single-step | 45 s |
| Intermediate | 2–3 step procedure | 30 s |
| Advanced | Multi-step, proof, or edge case | 20 s |

## Content rules
- Every question **must** have at least one accepted blank answer.
- Avoid ambiguous wording — test with one correct path.
- Use `_format_math_notation()` conventions in text: `sqrt(x)` → `√x`, `pi` → `π`, `^2` → superscript, `_n` → subscript.
- Matrix questions use `[[a, b], [c, d]]` or `[[a, b; c, d]]` notation in text — the renderer parses these automatically.
- Never store answer text in `"text"` — the question stem must not give away the answer.

## Adding a new topic
1. Add topic key to `QUESTIONS` in `questions.py`
2. Map topic → (parent subject, sub-house) in the `SUBJECTS` list in `settings.py`
3. Add a `THEMES` entry in `question_screen.py` for the visual theme
4. Add a `GRIMOIRE_NOTES` entry in `ui_extras.py`
5. Add a world background handler in `world_renderer.py`
