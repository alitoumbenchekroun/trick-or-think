# Cosmetic Shop — Design

## Component map

```
ui_extras.py
└── ShopScreen(_BaseOverlay)
    ├── self.selected   int   – index of gold-bordered card (owned / affordable)
    ├── self.hovered    int|None – index of teal-bordered card (mouse hover only)
    ├── self.cards      list[Rect]  – 8 card rects, 2-col grid, left side of screen
    └── self.preview_rect  Rect(690, 110, 310, 460)  – right panel

progression.py
├── draw_cape(surface, x, y, cosmetic_id, time, scale)   – cape behind player
└── draw_ghost_cosmetic(surface, x, y, cosmetic_id, time, scale)  – hat/halo overlay

renderer.py
└── draw_ghost(..., no_hat=False)   – suppresses built-in top-hat when True
```

## State transitions

```
Mouse enters card  →  hovered = index          (preview updates, no purchase)
Mouse leaves cards →  hovered = None           (preview reverts to selected)
Click affordable   →  selected = index
                       _purchase_or_equip()    (deduct candy, equip, notice)
Click unaffordable →  selected unchanged
                       _purchase_or_equip()    (shows "Need X ✦" notice only)
```

## Preview rendering order

```
1. Panel background + border
2. "LIVE PREVIEW" header
3. draw_cape()           ← cape drawn BEFORE player so it appears behind
4. draw_player()         ← player sprite at (panel.x+28, panel.y+165), scale 1.8
5. Trail particles       ← below player feet
6. draw_ghost()          ← ghost at (panel.right-80-offset, panel.y+155), scale 1.8
                            no_hat=True when preview_hat != "top_hat"
7. draw_ghost_cosmetic() ← custom hat drawn on top of ghost (if not top_hat / None)
8. Separator line
9. Item name + status badge + category pill
```

## Hat suppression mechanism

`draw_ghost()` accepts `no_hat: bool = False`.  
When `no_hat=True`, the `else` branch that draws the top-hat rectangle + brim is skipped entirely.  
`draw_ghost_cosmetic()` then overlays the replacement hat at the correct scaled position.

```python
# renderer.py — inside draw_ghost()
if is_girl:
    # bow (always drawn)
elif not no_hat:
    # top-hat (skipped when no_hat=True)
```

## Card grid layout

```
col 0 x = 42
col 1 x = 42 + 310 + 12 = 364
row 0 y = 110
row 1 y = 110 + 86 + 12 = 208
row 2 y = 110 + 2*(86+12) = 306
row 3 y = 110 + 3*(86+12) = 404
card size = 310 × 86 px
```

## Colour states per card border

| State | Border colour | Width |
|-------|--------------|-------|
| Selected (owned/affordable) | `(255, 199, 101)` gold | 3 px |
| Hovered (any) | `(80, 220, 240)` teal | 2 px |
| Default owned | `(140, 110, 170)` soft purple | 1 px |
| Default locked | `(60, 50, 80)` dark muted | 1 px |

## Notice system

`self.notice` string + `self.notice_timer` float (seconds).  
Rendered as a centred semi-transparent bar at `midbottom=(SCREEN_W//2, SCREEN_H-14)`.  
Alpha fades in during first 0.3 s, stays full until timer expires.

## Data flow: equipped cosmetics

`save_manager.equip_cosmetic(cosmetic_id)` stores per-category equipped ID.  
`save_manager.get_equipped_cosmetic(category)` retrieves it.  
Preview uses these live — no local copy needed.
