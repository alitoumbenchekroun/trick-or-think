---
inclusion: fileMatch
fileMatchPattern: ["components/ui_*.py", "components/renderer.py", "components/progression.py", "components/potions.py", "components/question_screen.py"]
---

# UI / UX Guidelines

## Layout grid
- Logical canvas: **1024 × 640 px**
- Safe margin from screen edges: **14 px minimum**
- Use proportional math (`int(SCREEN_W * 0.5)`) not raw pixel offsets wherever possible
- Question panel: 900 × 550, centred → `px = (SCREEN_W - 900) // 2 = 62`, `py = 45`

## Text rendering rules
- **All text inside a bounded rectangle must be centred both horizontally and vertically.**
  Use `draw_text(surface, text, rect.centerx, rect.centery, font, color, center=True)`.
- House sign labels: auto-fit font size downward (11 → 6 pt) until the text width ≤ sign width − 8 px.
- Never clip text — if it doesn't fit, reduce font size first, then abbreviate as a last resort.
- Multi-line text in panels: use `draw_wrapped_text()` from `renderer.py`; set `max_width` to panel width − 48 px padding.

## Colour palette
| Role | Colour |
|------|--------|
| Primary accent | `YELLOW` = (255, 218, 125) |
| Secondary accent | `ORANGE` = (238, 119, 38) |
| UI purple | `PURPLE` = (100, 65, 165) |
| Ghost white | `GHOST_WHITE` = (228, 247, 255) |
| Panel background | (12–23, 9–18, 25–38) dark navy |
| Correct feedback | `GREEN` = (100, 220, 130) |
| Wrong feedback | `RED` = (220, 80, 90) |

Always import colours from `settings.py`. Never hardcode RGB tuples for semantic colours.

## Button / card rules
- Buttons use the `Button` class from `ui_screens.py` — do not hand-draw buttons.
- Cards get a coloured gradient background tinted by their category, a 2 px border, and corner-radius 12–18 px.
- Border colours: gold `(255, 199, 101)` = selected/equipped; teal `(80, 220, 240)` = hovered preview; muted purple = default.
- Every interactive card must show a clear status badge: **EQUIPPED**, **OWNED**, or **price ✦**.

## Overlay / screen shells
- All full-screen overlays use `_BaseOverlay._draw_shell()` for the starfield background, title, and back button.
- Back button is always at `Rect(28, SCREEN_H - 62, 132, 42)`.
- `handle_event` returns `"back"` on ESC / BACKSPACE or back-button click.

## Potion / superpower HUD (question screen only)
- Positioned **below** the question panel: `y = (SCREEN_H - 550) // 2 + 550 + 8 = 603`
- Always preceded by a `"⚗  SUPERPOWERS  (1 · 2 · 3)"` label so players know what the bottles are
- Each bottle shows: coloured border, flask glyph, `[n] charge` key label, short name tooltip

## Accessibility
- Minimum font size rendered to screen: **10 pt**
- Interactive elements that can be keyboard-navigated must also respond to mouse hover
- Colour is never the only signal — always pair with a text label or icon

## Animation budget
- Cap particle counts: ≤ 48 confetti, ≤ 34 burst particles, ≤ 26 feedback particles
- Cache static surfaces (backgrounds, house art, glows) — never re-render per frame
- Use `dt`-based timers everywhere; never `time.sleep()` or frame-count assumptions
