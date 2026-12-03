---
inclusion: always
---

# Project Structure

## Root layout
```
trick_or_think/
├── main.py                        ← game loop, state machine, top-level draw/update
├── requirements.txt               ← pinned deps (pygame, openai, python-dotenv)
├── .env.example                   ← documents required env vars
├── launch.bat                     ← Windows one-click launcher
├── save_data.json                 ← runtime save file (gitignored)
├── assets/
│   ├── fonts/                     ← .ttf font files
│   └── sounds/                    ← .wav / .ogg audio clips
├── components/
│   ├── settings.py                ← ALL constants, colours, SUBJECTS list
│   ├── font_manager.py            ← get_font(size, bold) — single font access point
│   ├── renderer.py                ← every pygame draw call; draw_* helpers
│   ├── world_renderer.py          ← per-subject world backgrounds & sub-house art
│   ├── street_world.py            ← scrolling street, camera, collision geometry
│   ├── player.py                  ← avatar movement, walk cycle
│   ├── ghost_entity.py            ← ghost on-screen position & speech state
│   ├── ghost_ai.py                ← AI brain: OpenAI calls + built-in fallback lines
│   ├── questions.py               ← full question bank (all subjects, all difficulties)
│   ├── question_screen.py         ← interactive quiz UI widgets
│   ├── ui_screens.py              ← MainMenu, AvatarScreen, DifficultyScreen, GameOver, Win
│   ├── ui_extras.py               ← Shop, Trophies, Grimoire, HowToPlay overlays
│   ├── save_manager.py            ← JSON persistence, candy balance, cosmetics, achievements
│   ├── progression.py             ← streak logic, achievements, cosmetic draw helpers
│   ├── potions.py                 ← superpower system (3 flasks per run)
│   ├── modes.py                   ← ModeSelect, TimeAttackRun, BossBattle
│   ├── zombies.py                 ← decorative zombie entities on the street
│   ├── weather.py                 ← weather / atmosphere system
│   ├── symbols.py                 ← maths symbol rendering helpers
│   └── sound_manager.py           ← all pygame.mixer calls
└── .kiro/
    ├── steering/                  ← persistent Kiro context (this directory)
    ├── hooks/                     ← event-driven automation
    └── specs/                     ← feature specs (requirements → design → tasks)
```

## Naming conventions
- **Files**: `snake_case.py`
- **Classes**: `PascalCase`
- **Constants**: `ALL_CAPS` defined in `settings.py`
- **Draw helpers**: prefix `draw_` (public) or `_draw_` (module-private)
- **Screen classes**: suffix `Screen` (e.g. `ShopScreen`, `DifficultyScreen`)

## Architectural rules
1. `main.py` owns the state machine (`self.state`) and the main loop — no rendering logic belongs there beyond calling `draw_*` helpers.
2. All pygame draw primitives (`pygame.draw.rect`, `pygame.draw.circle`, etc.) belong in `renderer.py` or `world_renderer.py`, never scattered across other modules.
3. `settings.py` is the single source of truth for `SCREEN_W`, `SCREEN_H`, `SUBJECTS`, colour constants (`WHITE`, `YELLOW`, `PURPLE`…). Import from there, never redefine.
4. Font access **must** go through `font_manager.get_font(size, bold=False)`. Never call `pygame.font.SysFont` or `pygame.font.Font` directly in game modules.
5. Persistence **must** go through `save_manager.py`. Never open `save_data.json` directly.
6. The ghost AI **must** degrade gracefully when no `OPENAI_API_KEY` is set — built-in fallback lines are in `ghost_ai.py`.

## Import pattern
```python
# settings first, then renderer helpers, then component classes
from components.settings import *
from components.renderer import draw_text, draw_ghost, draw_player
from components.ui_screens import MainMenuScreen
```

## Adding a new subject house
1. Add a subject dict to `SUBJECTS` in `settings.py`
2. Add questions to `components/questions.py` under the new topic key
3. Add a world background function to `world_renderer.py`
4. Add grimoire notes to `GRIMOIRE_NOTES` in `ui_extras.py`
