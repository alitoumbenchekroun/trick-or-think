---
inclusion: always
---

# Coding Conventions

## General style
- Follow PEP 8. Max line length **100 characters**.
- Prefer explicit over implicit — no wildcard imports except `from .settings import *` in components (the settings module is designed for this).
- Use f-strings for string formatting. No `%` formatting or `.format()`.
- Always use `max(1, ...)` guards when computing pixel sizes fed to pygame — zero-size surfaces crash.

## pygame-specific patterns

### Surface creation
```python
# Always specify SRCALPHA when transparency is needed
surf = pygame.Surface((w, h), pygame.SRCALPHA)

# Guard against zero dimensions before creating or scaling
w = max(1, int(computed_w))
h = max(1, int(computed_h))
```

### Drawing text
```python
# Always use draw_text() from renderer.py — never render fonts inline
from components.renderer import draw_text
draw_text(surface, "Hello", cx, cy, font, color, center=True)
```

### Coordinate system
- `(x, y)` is always **top-left** of a sprite unless the function is called with `center=True`.
- World coordinates (street) are separate from screen coordinates. Use `world_x - camera.ix` to convert.

## Screen / overlay classes
- Every full-screen overlay inherits from `_BaseOverlay` in `ui_extras.py`.
- Every overlay must implement `handle_event(event) -> str | None` and `draw(surface)`.
- Return string action tokens from `handle_event` (e.g. `"back"`, `"play"`), never booleans.

## State machine (main.py)
- `self.state` is a plain string. Valid states live as string literals — do not introduce an enum.
- Transitions happen by assigning `self.state = "new_state"` at the end of an event handler.
- Never call `draw` methods from inside event handlers.

## Threading
- OpenAI calls and timed ghost messages run in **daemon threads** — always `daemon=True`.
- Never mutate shared pygame surfaces from a background thread. Use queues or flags.

## Error handling
- Degrade gracefully. If an asset is missing, log a warning and use a fallback, never crash.
- Wrap OpenAI calls in try/except and fall back to built-in ghost lines.

## Comments
- Module-level docstring for every new file describing its responsibility.
- Function docstrings for all public draw helpers.
- Inline comments for non-obvious pygame math (coordinate transforms, alpha blending).

## Anti-patterns to avoid
- ❌ Hardcoded pixel positions — use `SCREEN_W`, `SCREEN_H`, and proportional math.
- ❌ Magic numbers for colours — define named constants in `settings.py`.
- ❌ `time.sleep()` on the main thread — use delta-time timers.
- ❌ Re-rendering static surfaces every frame — cache them (see `_HOUSE_CACHE`, `_STATIC_WORLD_BG`).
