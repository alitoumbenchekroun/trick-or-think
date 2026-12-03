# 🎃 Trick or Think

> A haunted 2D world of Maths & Coding — inspired by Brilliant.org

---

## Requirements

> ⚠️ **Python version:** pygame 2.5.2 is only compatible with **Python 3.13 or lower**.
> Python 3.14+ is not supported. Make sure you are running the correct version:
> ```bash
> python --version
> ```

## How to run

### 1. Install dependencies
```bash
py -m pip install -r requirements.txt
```

### 2. (Optional) Add your OpenAI key
Copy `.env.example` to `.env` and paste your key:
```
OPENAI_API_KEY=sk-...
```
Without a key the ghost AI still works — it uses built-in responses.

### 3. Launch
```bash
py main.py
```
Or double-click **`launch.bat`** on Windows.

---

## Controls

| Key | Action |
|-----|--------|
| Arrow keys / WASD | Move your avatar |
| ENTER or SPACE | Knock on the nearest house |
| 1 / 2 / 3 / 4 | Select answer |
| H | Ask the ghost for a hint (costs 2 pts) |
| ESC | Back to main menu |

---

## Project structure

```
trick_or_think/
├── .env.example             ← optional environment variables
├── .gitignore
├── .kiro/                   ← project hooks, specs, and guidance
│   ├── hooks/
│   ├── specs/
│   └── steering/
├── LICENSE
├── README.md
├── launch.bat               ← Windows one-click launcher
├── main.py                  ← game entry point and state management
├── requirements.txt
├── save_data.json           ← saved player progress, cosmetics, and scores
├── .vscode/
│   └── settings.json
├── assets/
│   ├── images/
│   │   ├── difficulty_bg.jpeg
│   │   ├── file.png
│   │   └── menu_bg.jpeg
│   └── sounds/
│       ├── Entering_house.mp3
│       └── intro.mp3
├── components/              ← game systems and UI
│   ├── __init__.py
│   ├── font_manager.py
│   ├── ghost_ai.py
│   ├── ghost_entity.py
│   ├── modes.py
│   ├── player.py
│   ├── potions.py
│   ├── progression.py
│   ├── questions.py
│   ├── question_screen.py
│   ├── renderer.py
│   ├── save_manager.py
│   ├── settings.py
│   ├── sound_manager.py
│   ├── street_world.py
│   ├── symbols.py
│   ├── ui_extras.py
│   ├── ui_screens.py
│   ├── weather.py
│   ├── world_renderer.py
│   └── zombies.py
└── tests/
    └── test_adventure_progress.py
```

---

## Subjects (houses)
| House | Topic |
|-------|-------|
| ➕ Algebra | Equations, matrices, polynomials |
| 🧩 Logic | Propositional logic, proofs |
| 🎲 Probability | Counting, conditional probability |
| 🐍 Python Coding | Lists, functions, complexity |
| 💾 Binary & Bits | Conversion, bitwise ops, two's complement |
| Σ Sequences & Series | Arithmetic, geometric, recursive sequences, series |
| ⊗ Linear Algebra | Vectors, matrices, systems, eigenvalues |
| ℤ Arithmetic in Z | Divisibility, primes, modular arithmetic |
| f(x) Functions | Function rules, graph shifts, composition, inverses |
| ∫ Calculus | Limits, derivatives, integrals |

---

## Scoring
- ✅ Correct answer → **+10 pts**  🍬 TREAT
- ❌ Wrong answer → **−5 pts**   👻 TRICK
- 💡 Ask for hint → **−2 pts**

---

## Credits — Sound Effects & Music

Sound assets used in this project were sourced from free libraries.
Thank you to the creators!

| File | Used for | Source |
|------|----------|--------|
| `intro.mp3` | Main menu background music | [Uppbeat – Halloween SFX](https://uppbeat.io/sfx/category/occasion/halloween) |
| `Entering_house.mp3` | House entry sound effect | [Pixabay – Halloween Sound Effects](https://pixabay.com/sound-effects/search/halloween/) |

> All sounds are free for use under their respective platform licences
> (Uppbeat Free Licence / Pixabay Content Licence).
> Please refer to each platform for full licence terms.

---

## Adding more questions
Open `components/questions.py` and add entries to any subject's
`"Beginner"`, `"Intermediate"`, or `"Advanced"` list following the same dict format:
```python
{
    "text"        : "Your question here?",
    "choices"     : ["A", "B", "C", "D"],
    "answer"      : 0,          # index of correct choice
    "explanation" : "Why A is correct..."
}
```
