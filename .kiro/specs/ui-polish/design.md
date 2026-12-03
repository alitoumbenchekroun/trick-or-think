# UI Polish — Design

## 1. House sign auto-fit font

**File:** `components/renderer.py` — `_render_house_to_surface()`

```python
max_text_w = sign_w - 8   # 4 px margin each side

def _fit_font(text, max_w, max_size=11):
    for sz in range(max_size, 6, -1):
        f = get_font(sz, bold=True)
        if f.size(text)[0] <= max_w:
            return f
    return get_font(6, bold=True)

font_level = _fit_font(f"Niveau {level_num} :", max_text_w)
font_label = _fit_font(subject["label"],         max_text_w)

# Vertical centring within 40 px sign
total_h = font_level.get_linesize() + font_label.get_linesize()
line1_y = sy + (sign_h - total_h) // 2 + font_level.get_linesize() // 2
line2_y = line1_y + font_level.get_linesize()
draw_text(surf, ..., center=True)
```

The house surface cache key is unchanged — font size differences are encoded in the
rendered surface, not in the cache key, so no cache invalidation is needed.

## 2. Grimoire text centring

**File:** `components/ui_extras.py` — `GrimoireScreen.draw()`

All text in the detail panel now uses `panel.centerx` as the x coordinate and
`center=True` on `_draw_text()`. Section headers are decorated with em-dash flanks
(`"— FORMULA / IDEA —"`) to make them visually distinct when centred.

Code block lines use `code_rect.centerx` with `center=True`.

## 3. Main menu candy badge removal

**File:** `components/ui_screens.py` — `MainMenuScreen.draw()`

The three lines drawing `balance_rect` (background rect, border rect, and
`draw_text` call) are deleted. The `self.candy_balance` attribute is kept on the
class for external use by `main.py` but is no longer rendered.

## 4. Question panel ctrl hint removal

**File:** `components/question_screen.py` — `QuestionScreen.draw()`

The `else` branch that constructed `ctrl` and called `draw_text(... ctrl ...)` at
`py + ph - 24` is deleted. The confirmed/feedback branch is preserved. The panel
footer area is now used exclusively for `_draw_feedback()`.

## 5. Potion HUD repositioning + ghost intro

### HUD position
**File:** `components/potions.py` — `PotionSystem.draw_hud()`

```
_PANEL_H  = 550
_PANEL_PY = (SCREEN_H - _PANEL_H) // 2   # = 45
_SECTION_Y = _PANEL_PY + _PANEL_H + 8    # = 603  (8 px below panel)
```

Buttons are right-aligned: `_SECTION_X = SCREEN_W - _TOTAL_BTN_W - 14`.

A `"⚗  SUPERPOWERS  (1 · 2 · 3)"` label is drawn at `_SECTION_Y` before the buttons.
Each button also shows a short name tooltip (`Time Freeze`, `Ghost 50/50`, `Oracle Hint`)
below the key label.

### Ghost intro message
**File:** `main.py` — `_start_game()`

A second daemon thread fires 8.5 s after the greeting, calling
`ghost_entity.say(message, 9000)` only if `self.state == "world"`:

```python
def _potion_intro():
    import time as _time
    _time.sleep(8.5)
    if self.state == "world" and self.ghost_entity:
        self.ghost_entity.say(
            "Psst! You have 3 superpowers (bottom-right, keys 1-2-3):"
            " freeze time, get a clue, or reveal a formula!",
            9000,
        )
threading.Thread(target=_potion_intro, daemon=True).start()
```
