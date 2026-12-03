# UI Polish — Tasks

## Status legend
- [x] Complete
- [-] In progress
- [ ] Not started

---

## House sign text alignment

- [x] 1.1 Add `_fit_font(text, max_w, max_size)` helper inside `_render_house_to_surface()` in `renderer.py`
- [x] 1.2 Replace fixed `_FONT_HOUSE` calls with `_fit_font()` for both sign lines
- [x] 1.3 Compute `line1_y` / `line2_y` to vertically centre both lines within the 40 px sign
- [x] 1.4 Call `draw_text(..., center=True)` for both lines
- [x] 1.5 Verify: py_compile renderer.py passes

## Grimoire text centring

- [x] 2.1 Change title `_draw_text` call to use `panel.centerx` + `center=True`
- [x] 2.2 Change description to centred
- [x] 2.3 Rename header to `"— FORMULA / IDEA —"` and centre it
- [x] 2.4 Centre formula value
- [x] 2.5 Rename header to `"— CODE SPELL —"` and centre it
- [x] 2.6 Centre each code line using `code_rect.centerx`
- [x] 2.7 Verify: py_compile ui_extras.py passes

## Remove main menu candy badge

- [x] 3.1 Delete `balance_rect` rect creation, two `pygame.draw.rect` calls, and the `draw_text` candy line from `MainMenuScreen.draw()`
- [x] 3.2 Verify: py_compile ui_screens.py passes

## Remove question panel ctrl hint

- [x] 4.1 Delete the `else:` branch containing `ctrl = ...` and its `draw_text` call from `QuestionScreen.draw()`
- [x] 4.2 Verify: py_compile question_screen.py passes

## Superpower HUD discoverability

- [x] 5.1 Add class-level position constants `_PANEL_W/H/PX/PY`, `_BTN_W`, `_BTN_GAP`, `_TOTAL_BTN_W`, `_SECTION_X/Y` to `PotionSystem` in `potions.py`
- [x] 5.2 Rewrite `draw_hud()` to use `_SECTION_X/Y` instead of hardcoded `SCREEN_W - 222` / `SCREEN_H - 82`
- [x] 5.3 Add `"⚗  SUPERPOWERS  (1 · 2 · 3)"` label above buttons
- [x] 5.4 Add short name tooltip (`POTION_NAMES[index]`) below each button's key label
- [x] 5.5 Add `_potion_intro()` daemon thread in `main.py` `_start_game()` — fires at 8.5 s
- [x] 5.6 Verify: py_compile potions.py + main.py pass

## Final verification

- [x] 6.1 All five files compile: renderer.py, ui_extras.py, ui_screens.py, question_screen.py, potions.py, main.py
- [ ] 6.2 Manual smoke — street: all house signs readable, no overflow
- [ ] 6.3 Manual smoke — grimoire: all text centred in detail panel
- [ ] 6.4 Manual smoke — main menu: no candy badge visible
- [ ] 6.5 Manual smoke — question screen: no ctrl hint bar at bottom of panel
- [ ] 6.6 Manual smoke — new game: ghost delivers potion intro ~8 s after greeting
- [ ] 6.7 Manual smoke — potion HUD: positioned below panel, not overlapping, label visible
