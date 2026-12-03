# Cosmetic Shop — Tasks

## Status legend
- [x] Complete
- [-] In progress
- [ ] Not started

---

## Phase 1 — Card grid overhaul

- [x] 1.1 Add `hovered: int | None` field to `ShopScreen.__init__` separate from `selected`
- [x] 1.2 Update `handle_event` — MOUSEMOTION sets `hovered` only; click sets `selected` only when affordable/owned
- [x] 1.3 Update `update()` — reset `hovered = None` when mouse is over no card (convert window → logical coords)
- [x] 1.4 Replace flat card background with per-category colour gradient (`_CAT_COLORS` dict)
- [x] 1.5 Add category icon circle (hat 🎩 / cape 🧣 / trail ✨) on the left of each card
- [x] 1.6 Implement four border states: gold selected, teal hovered, soft-purple owned, dark locked
- [x] 1.7 Add "PREVIEW" tag (top-right of card) for hovered-but-unowned items
- [x] 1.8 Add colour-coded status badge: green EQUIPPED, blue OWNED, amber price

## Phase 2 — Large preview panel

- [x] 2.1 Resize `preview_rect` to `Rect(690, 110, 310, 460)`
- [x] 2.2 Draw player at scale 1.8 — `draw_cape` before `draw_player`
- [x] 2.3 Draw ghost at scale 1.8 on the right side of the panel
- [x] 2.4 Add larger trail particles (radius 3/2) below player feet
- [x] 2.5 Add separator line + item name + status badge + category pill beneath characters
- [x] 2.6 Wire `preview_index = hovered if hovered is not None else selected`

## Phase 3 — Hat replacement

- [x] 3.1 Add `no_hat: bool = False` parameter to `draw_ghost()` in `renderer.py`
- [x] 3.2 Gate the top-hat drawing block: `elif not no_hat:` instead of `else:`
- [x] 3.3 Add `scale` parameter to `draw_ghost_cosmetic()` in `progression.py`; scale all coordinates by `s`
- [x] 3.4 In `_draw_preview`, pass `no_hat=(preview_hat not in (None, "top_hat"))` to `draw_ghost()`
- [x] 3.5 Pass `scale=ghost_scale` to `draw_ghost_cosmetic()` in preview

## Phase 4 — Balance badge & notice

- [x] 4.1 Replace `_draw_text` balance line with a styled badge (dark background + gold border)
- [x] 4.2 Update notice text: "Equipped X.", "Unlocked & equipped X!", "Need X ✦ candies to unlock this."
- [x] 4.3 Render notice at `midbottom=(SCREEN_W//2, SCREEN_H-14)` with alpha fade-in

## Phase 5 — Verification

- [x] 5.1 `python -m py_compile components/ui_extras.py` — no errors
- [x] 5.2 `python -m py_compile components/progression.py` — no errors
- [x] 5.3 `python -m py_compile components/renderer.py` — no errors
- [ ] 5.4 Manual smoke test: open shop, hover unaffordable item → preview updates, no gold border, "PREVIEW" tag visible
- [ ] 5.5 Manual smoke test: equip Wizard Hat → ghost top-hat disappears in preview and on street
- [ ] 5.6 Manual smoke test: equip Classic Top Hat → ghost top-hat reappears
