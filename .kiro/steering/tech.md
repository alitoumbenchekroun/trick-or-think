---
inclusion: always
---

# Technology Stack

## Language & runtime
- **Python 3.10+** — primary language
- No type stubs required, but type hints are welcome in new code

## Core libraries (pinned in requirements.txt)
| Package | Version | Purpose |
|---------|---------|---------|
| `pygame` | 2.5.2 | 2D rendering, event loop, audio |
| `openai` | 1.12.0 | Ghost AI natural language responses |
| `python-dotenv` | 1.0.0 | `.env` loading for API keys |

## Do NOT introduce new dependencies without updating requirements.txt and noting it in a steering file. Prefer stdlib or the packages above.

## Rendering pipeline
- All drawing goes through `components/renderer.py` helpers — never call `pygame.draw.*` directly in `main.py`
- Logical resolution is **1024 × 640** (`SCREEN_W × SCREEN_H` in `settings.py`); the window is resizable and blitted via `pygame.transform.scale`
- Font access must go through `components/font_manager.get_font(size, bold)` — never `pygame.font.SysFont` in game code

## Audio
- `components/sound_manager.py` wraps all pygame mixer calls
- Sound files live in `assets/sounds/` as `.wav` or `.ogg`

## Persistence
- Save data is JSON in `save_data.json` via `components/save_manager.py`
- Never write raw JSON elsewhere

## Configuration / secrets
- API keys come from `.env` only — never hardcode keys
- `.env.example` documents required variables; `.env` is gitignored

## Platform target
- Windows primary (launch.bat), Linux/macOS via `python main.py`
- No platform-specific APIs outside of the DPI awareness ctypes call in `main.py`
