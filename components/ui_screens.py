# ─────────────────────────────────────────────
#  ui_screens.py  –  main menu, difficulty
#  picker, game-over, and win screens
# ─────────────────────────────────────────────
import math
import random
import pygame
from .settings import *
from .renderer import (
    _draw_spiderweb, draw_foreground_mist, draw_ghost, draw_player,
    draw_sky_creatures, draw_text,
)


def _logical_mouse_pos():
    mx, my = pygame.mouse.get_pos()
    win_w, win_h = pygame.display.get_window_size()
    if win_w <= 0 or win_h <= 0:
        return mx, my
    return int(mx * SCREEN_W / win_w), int(my * SCREEN_H / win_h)


def _draw_background_houses(surface, ground_y):
    """Muted crooked cottages add a lived-in silhouette behind the graveyard."""
    houses = (
        (76, 82, 50, (33, 31, 55), (48, 37, 65)),
        (365, 72, 43, (29, 34, 57), (42, 42, 70)),
        (820, 104, 57, (36, 31, 52), (54, 38, 63)),
    )
    for index, (x, width, height, wall, roof) in enumerate(houses):
        base = ground_y + 17
        top = base - height
        peak_x = x + width // 2 + (3 if index == 2 else -2)
        pygame.draw.rect(surface, wall, (x, top + 16, width, height - 16))
        pygame.draw.polygon(surface, roof, [
            (x - 8, top + 18), (peak_x, top - 7), (x + width + 8, top + 18),
        ])
        pygame.draw.line(surface, (20, 19, 37), (x - 8, top + 18),
                         (peak_x, top - 7), 2)
        pygame.draw.line(surface, (20, 19, 37), (peak_x, top - 7),
                         (x + width + 8, top + 18), 2)
        pygame.draw.rect(surface, (21, 20, 35), (x + 8, top + 25, 16, 20))
        pygame.draw.rect(surface, (21, 20, 35), (x + width - 27, top + 25, 16, 20))
        pygame.draw.line(surface, (58, 52, 73), (x + 16, top + 25), (x + 16, top + 45), 1)
        pygame.draw.line(surface, (58, 52, 73), (x + width - 19, top + 25),
                         (x + width - 19, top + 45), 1)
        pygame.draw.rect(surface, (62, 42, 43), (x + width // 2 - 7, base - 25, 14, 25))
        pygame.draw.polygon(surface, (26, 23, 40), [
            (x + width - 27, top + 7), (x + width - 17, top - 7),
            (x + width - 8, top + 10),
        ])
        pygame.draw.rect(surface, (57, 38, 45), (x + width - 22, top - 1, 10, 20))
        window_color = (130, 89, 58) if index != 1 else (81, 103, 134)
        pygame.draw.rect(surface, window_color, (x + 11, top + 28, 10, 13))
        pygame.draw.rect(surface, (178, 126, 67), (x + width - 24, top + 28, 10, 13))


# ── Shared spooky atmospheric backdrop ───────
def _draw_spooky_backdrop(surface, frame=0, show_vampire=False, show_ghost=False, road_detail=False):
    # Deep night sky gradient bands
    surface.fill((18, 20, 46))
    pygame.draw.rect(surface, (28, 30, 64), (0, int(SCREEN_H * 0.16), SCREEN_W, int(SCREEN_H * 0.24)))
    pygame.draw.rect(surface, (42, 46, 84), (0, int(SCREEN_H * 0.34), SCREEN_W, int(SCREEN_H * 0.24)))

    # Twinkling stars
    stars = [
        (55, 42), (130, 88), (220, 34), (315, 72), (460, 28),
        (540, 85), (660, 44), (745, 76), (860, 32), (945, 65)
    ]
    for i, (sx, sy) in enumerate(stars):
        r = 2 if (i + frame // 25) % 2 == 0 else 1
        pygame.draw.circle(surface, (220, 230, 255), (sx, sy), r)

    # Full pixel-style moon (top-right)
    mx, my = int(SCREEN_W * 0.78), int(SCREEN_H * 0.14)
    halo = pygame.Surface((130, 130), pygame.SRCALPHA)
    pygame.draw.circle(halo, (235, 240, 255, 28), (65, 65), 60)
    surface.blit(halo, (mx - 65, my - 65))
    pygame.draw.circle(surface, (232, 236, 248), (mx, my), 34)
    pygame.draw.circle(surface, (205, 210, 228), (mx - 10, my - 6), 7)
    pygame.draw.circle(surface, (205, 210, 228), (mx + 12, my + 8), 5)
    pygame.draw.circle(surface, (205, 210, 228), (mx + 4, my - 14), 4)

    # Spooky gnarled dead trees on left & right edges
    tree_col = (24, 22, 38)
    for tx in [48, SCREEN_W - 58]:
        base_y = int(SCREEN_H * 0.62)
        pygame.draw.rect(surface, tree_col, (tx - 10, base_y - 165, 20, 165))
        pygame.draw.line(surface, tree_col, (tx, base_y - 120), (tx - 45, base_y - 175), 9)
        pygame.draw.line(surface, tree_col, (tx, base_y - 135), (tx + 48, base_y - 185), 8)
        pygame.draw.line(surface, tree_col, (tx - 30, base_y - 155), (tx - 60, base_y - 145), 5)
        pygame.draw.line(surface, tree_col, (tx + 32, base_y - 165), (tx + 62, base_y - 150), 5)

    # Graveyard mist & ground horizon
    ground_y = int(SCREEN_H * 0.60)
    pygame.draw.rect(surface, (36, 40, 68), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
    _draw_background_houses(surface, ground_y)

    # Tombstones in the mist
    for gx, gy in [(145, ground_y + 18), (SCREEN_W - 165, ground_y + 22), (int(SCREEN_W * 0.62), ground_y + 12)]:
        pygame.draw.rect(surface, (58, 64, 92), (gx - 14, gy, 28, 34), border_top_left_radius=12, border_top_right_radius=12)
        pygame.draw.rect(surface, (42, 46, 70), (gx - 14, gy, 28, 34), 2, border_top_left_radius=12, border_top_right_radius=12)
        pygame.draw.line(surface, (42, 46, 70), (gx, gy + 8), (gx, gy + 22), 2)
        pygame.draw.line(surface, (42, 46, 70), (gx - 6, gy + 13), (gx + 6, gy + 13), 2)

    # Suburban street & wooden picket fences at bottom
    road_y = int(SCREEN_H * 0.76)
    pygame.draw.rect(surface, (76, 80, 108), (0, road_y - 10, SCREEN_W, 88))
    pygame.draw.rect(surface, (48, 52, 76), (0, road_y, SCREEN_W, 68))

    if road_detail:
        pygame.draw.rect(surface, (44, 47, 70), (0, road_y - 3, SCREEN_W, 4))
        pygame.draw.line(surface, (112, 118, 148), (0, road_y - 1), (SCREEN_W, road_y - 1), 1)
        for row_i, cy in enumerate(range(road_y + 14, road_y + 60, 14)):
            offset = (row_i % 2) * 16
            for cx in range(12 + offset, SCREEN_W - 12, 32):
                shade = ((cx * 7 + cy * 13) % 14) - 7
                stone_col = (54 + shade, 58 + shade, 84 + shade)
                pygame.draw.rect(surface, stone_col, (cx, cy, 22, 8), border_radius=3)
                pygame.draw.line(surface, (68, 72, 100), (cx + 2, cy + 1), (cx + 19, cy + 1), 1)
        pygame.draw.line(surface, (68, 72, 100), (0, road_y + 65), (SCREEN_W, road_y + 65), 2)

    fence_y = road_y - 24
    for fx in range(8, SCREEN_W, 14):
        pygame.draw.rect(surface, (74, 52, 46), (fx, fence_y, 7, 20))
        pygame.draw.polygon(surface, (74, 52, 46), [(fx, fence_y), (fx + 3, fence_y - 4), (fx + 7, fence_y)])
    pygame.draw.line(surface, (55, 38, 34), (0, fence_y + 6), (SCREEN_W, fence_y + 6), 2)
    pygame.draw.line(surface, (55, 38, 34), (0, fence_y + 14), (SCREEN_W, fence_y + 14), 2)

    # Glowing streetlamps along the fence
    for lx in [int(SCREEN_W * 0.24), int(SCREEN_W * 0.76)]:
        glow = pygame.Surface((70, 70), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 200, 80, 50), (35, 35), 32)
        surface.blit(glow, (lx - 35, road_y - 84))
        pygame.draw.rect(surface, (30, 32, 46), (lx - 2, road_y - 52, 4, 48))
        pygame.draw.polygon(surface, (255, 215, 90), [(lx - 5, road_y - 65), (lx + 5, road_y - 65), (lx + 3, road_y - 52), (lx - 3, road_y - 52)])
        pygame.draw.polygon(surface, (25, 25, 36), [(lx - 7, road_y - 65), (lx + 7, road_y - 65), (lx, road_y - 72)])

    # Optional Vampire & Ghost mascots on the sidewalk
    if show_vampire:
        draw_player(surface, int(SCREEN_W * 0.14), road_y - 34, facing_right=True, frame=frame)
    if show_ghost:
        draw_ghost(surface, int(SCREEN_W * 0.82), road_y - 26, frame=frame, speaking=False)


_STARTUP_WEB_OVERLAY = None


def _get_startup_web_overlay():
    global _STARTUP_WEB_OVERLAY
    if _STARTUP_WEB_OVERLAY is None:
        _STARTUP_WEB_OVERLAY = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        _draw_spiderweb(
            _STARTUP_WEB_OVERLAY, 38, 38, rings=4, spokes=8,
            color=(155, 165, 195), alpha=80,
        )
        _draw_spiderweb(
            _STARTUP_WEB_OVERLAY, SCREEN_W - 38, 38, rings=4, spokes=8,
            color=(155, 165, 195), alpha=80,
        )
    return _STARTUP_WEB_OVERLAY


def _draw_startup_atmosphere(surface, frame, font_sm, web_overlay):
    draw_sky_creatures(surface)
    draw_foreground_mist(surface)
    surface.blit(web_overlay, (0, 0))

    symbols = [
        ("pi", 58, 0.00),
        ("Sigma", 110, 0.22),
        ("lambda", SCREEN_W - 112, 0.45),
        ("{}", SCREEN_W - 58, 0.68),
        ("pi", 36, 0.83),
        ("lambda", SCREEN_W - 34, 0.94),
    ]
    glyphs = {"pi": "π", "Sigma": "Σ", "lambda": "λ"}
    colors = ((245, 161, 75), (250, 198, 104))
    for index, (symbol, x, phase) in enumerate(symbols):
        rise = (frame * 0.006 + phase) % 1.0
        alpha = int(92 * math.sin(math.pi * rise))
        if alpha < 4:
            continue
        y = int(SCREEN_H * (0.78 - 0.48 * rise))
        sway = int(math.sin(frame * 0.025 + index) * 5)
        image = font_sm.render(glyphs.get(symbol, symbol), True, colors[index % len(colors)])
        image.set_alpha(alpha)
        surface.blit(image, image.get_rect(center=(x + sway, y)))


def _draw_mini_pumpkin_icon(surface, cx, cy):
    pygame.draw.ellipse(surface, (240, 125, 25), (cx - 11, cy - 9, 22, 18))
    pygame.draw.rect(surface, (70, 130, 45), (cx - 2, cy - 13, 4, 5))
    pygame.draw.polygon(surface, (35, 20, 15), [(cx - 6, cy - 2), (cx - 3, cy - 5), (cx - 1, cy - 1)])
    pygame.draw.polygon(surface, (35, 20, 15), [(cx + 6, cy - 2), (cx + 3, cy - 5), (cx + 1, cy - 1)])
    pygame.draw.arc(surface, (35, 20, 15), (cx - 6, cy, 12, 6), math.pi, 2 * math.pi, 2)


def _draw_mini_skull_icon(surface, cx, cy):
    pygame.draw.circle(surface, (235, 238, 248), (cx, cy - 2), 9)
    pygame.draw.rect(surface, (235, 238, 248), (cx - 5, cy + 4, 10, 6), border_radius=2)
    pygame.draw.circle(surface, (30, 24, 42), (cx - 3, cy - 2), 2)
    pygame.draw.circle(surface, (30, 24, 42), (cx + 3, cy - 2), 2)
    pygame.draw.line(surface, (30, 24, 42), (cx - 2, cy + 6), (cx - 2, cy + 9), 1)
    pygame.draw.line(surface, (30, 24, 42), (cx + 2, cy + 6), (cx + 2, cy + 9), 1)


def _draw_avatar_badge(surface, cx, cy):
    """Small boy/girl character pair for the Choose Avatar button."""
    # Boy head and orange hood.
    pygame.draw.circle(surface, (238, 218, 210), (cx - 8, cy - 2), 7)
    pygame.draw.polygon(surface, (45, 38, 68),
                        [(cx - 15, cy - 5), (cx - 11, cy - 12),
                         (cx - 5, cy - 10), (cx - 1, cy - 4),
                         (cx - 9, cy - 7)])
    pygame.draw.polygon(surface, (238, 119, 38),
                        [(cx - 14, cy + 5), (cx - 2, cy + 5),
                         (cx, cy + 12), (cx - 16, cy + 12)])
    # Girl head and purple hood/ribbon.
    pygame.draw.circle(surface, (238, 218, 210), (cx + 9, cy - 2), 7)
    pygame.draw.polygon(surface, (48, 32, 72),
                        [(cx + 2, cy - 5), (cx + 6, cy - 12),
                         (cx + 13, cy - 10), (cx + 16, cy - 4),
                         (cx + 8, cy - 7)])
    pygame.draw.circle(surface, (186, 48, 92), (cx + 3, cy - 8), 3)
    pygame.draw.polygon(surface, (125, 74, 145),
                        [(cx + 3, cy + 5), (cx + 15, cy + 5),
                         (cx + 17, cy + 12), (cx + 1, cy + 12)])


def _draw_menu_item_badge(surface, cx, cy, icon_type, accent):
    badge = pygame.Surface((36, 36), pygame.SRCALPHA)
    center = (18, 18)
    pygame.draw.circle(badge, (14, 17, 34), center, 16)
    pygame.draw.circle(badge, accent, center, 14, 2)
    pygame.draw.arc(badge, (255, 255, 245, 180), (6, 6, 24, 24),
                    math.pi * 1.08, math.pi * 1.78, 1)

    if icon_type == "candy":
        pygame.draw.polygon(badge, (255, 202, 97),
                            [(5, 14), (11, 12), (11, 24), (5, 21)])
        pygame.draw.polygon(badge, (255, 202, 97),
                            [(31, 14), (25, 12), (25, 24), (31, 21)])
        pygame.draw.rect(badge, (36, 24, 38), (9, 12, 18, 13), border_radius=5)
        pygame.draw.rect(badge, (255, 228, 157), (10, 13, 16, 11), border_radius=4)
        pygame.draw.line(badge, (255, 177, 69), (16, 14), (16, 23), 2)
        pygame.draw.line(badge, (255, 177, 69), (21, 14), (21, 23), 2)
        pygame.draw.line(badge, (255, 255, 230), (12, 15), (14, 14), 1)
    elif icon_type == "book":
        pygame.draw.polygon(badge, (27, 38, 51),
                            [(6, 10), (16, 12), (18, 14), (20, 12),
                             (30, 10), (30, 25), (20, 27), (18, 29),
                             (16, 27), (6, 25)])
        pygame.draw.polygon(badge, (230, 226, 190),
                            [(8, 12), (16, 14), (17, 25), (8, 23)])
        pygame.draw.polygon(badge, (250, 239, 205),
                            [(20, 14), (28, 12), (28, 23), (20, 25)])
        pygame.draw.line(badge, accent, (18, 14), (18, 27), 2)
        for y in (17, 20, 23):
            pygame.draw.line(badge, (142, 128, 104), (10, y), (15, y + 1), 1)
            pygame.draw.line(badge, (142, 128, 104), (21, y + 1), (26, y), 1)
        pygame.draw.circle(badge, (255, 223, 126), (18, 18), 1)
    elif icon_type == "orb":
        gold = (255, 220, 137)
        pygame.draw.circle(badge, (39, 27, 62), center, 10)
        pygame.draw.circle(badge, gold, (18, 16), 8, 2)
        pygame.draw.polygon(badge, (255, 229, 159),
                            [(18, 11), (20, 15), (25, 16), (21, 19),
                             (22, 24), (18, 21), (14, 24), (15, 19),
                             (11, 16), (16, 15)])
        pygame.draw.circle(badge, (255, 255, 242), (15, 13), 1)
        pygame.draw.line(badge, gold, (18, 24), (18, 28), 2)
        pygame.draw.line(badge, gold, (13, 28), (23, 28), 2)
    elif icon_type == "hint":
        pygame.draw.rect(badge, (73, 52, 48), (9, 9, 18, 19), border_radius=3)
        pygame.draw.rect(badge, (255, 235, 183), (10, 9, 16, 17), border_radius=2)
        pygame.draw.ellipse(badge, (211, 169, 102), (6, 8, 7, 7))
        pygame.draw.ellipse(badge, (211, 169, 102), (23, 8, 7, 7))
        pygame.draw.ellipse(badge, (211, 169, 102), (6, 22, 7, 7))
        pygame.draw.ellipse(badge, (211, 169, 102), (23, 22, 7, 7))
        question = pygame.font.Font(None, 20).render("?", True, (89, 49, 54))
        badge.blit(question, question.get_rect(center=(18, 17)))
        pygame.draw.line(badge, (182, 128, 78), (14, 24), (22, 24), 1)

    surface.blit(badge, badge.get_rect(center=(cx, cy)))


def _draw_emblem_frame(surface, cx, cy, color, time):
    pulse = 0.5 + 0.5 * math.sin(time * 3.2)
    pygame.draw.circle(surface, (*color, int(20 + pulse * 26)), (cx, cy), 31)
    pygame.draw.circle(surface, (12, 14, 27), (cx, cy + 1), 29)
    pygame.draw.circle(surface, color, (cx, cy), 27, 2)
    pygame.draw.circle(surface, (31, 31, 48), (cx, cy), 24)
    pygame.draw.arc(surface, (210, 218, 228, 90), (cx - 23, cy - 23, 46, 46),
                    math.pi * 1.08, math.pi * 1.86, 1)


_ICON_ACCENT_FONT = None


def _draw_icon_math_badge(surface, cx, cy, text, color):
    global _ICON_ACCENT_FONT
    if _ICON_ACCENT_FONT is None:
        _ICON_ACCENT_FONT = pygame.font.Font(None, 10)
    badge = pygame.Rect(cx - 20, cy + 18, 40, 11)
    pygame.draw.rect(surface, (12, 17, 26, 235), badge, border_radius=4)
    pygame.draw.rect(surface, (*color, 210), badge, 1, border_radius=4)
    label = _ICON_ACCENT_FONT.render(text, True, (238, 241, 238))
    surface.blit(label, label.get_rect(center=badge.center))


def draw_beginner_icon(surface, cx, cy, time=0.0, focus=0.0):
    """Draw a friendly ghost tending a glowing sprout inside a green medallion."""
    focus = max(0.0, min(1.0, focus))
    bob = int(math.sin(time * 2.8) * 1.5)
    _draw_emblem_frame(surface, cx, cy, (86, 199, 109), time)

    leaf_glow = int(38 + 38 * (0.5 + 0.5 * math.sin(time * 3.5)))
    pygame.draw.circle(surface, (82, 241, 125, leaf_glow), (cx + 9, cy - 7 + bob), 11)
    pygame.draw.ellipse(surface, (80, 183, 104),
                        (cx + 4, cy - 19 + bob, 11, 6))
    pygame.draw.ellipse(surface, (133, 225, 133),
                        (cx + 10, cy - 22 + bob, 10, 6))
    pygame.draw.line(surface, (173, 238, 158), (cx + 8, cy - 16 + bob),
                     (cx + 11, cy - 8 + bob), 2)
    pygame.draw.line(surface, (118, 212, 125), (cx + 8, cy - 13 + bob),
                     (cx + 4, cy - 15 + bob), 1)

    ghost_y = cy + 2 + bob
    pygame.draw.circle(surface, (113, 222, 229), (cx - 8, ghost_y - 5), 10)
    pygame.draw.polygon(surface, (230, 247, 241), [
        (cx - 18, ghost_y - 5), (cx - 17, ghost_y + 10),
        (cx - 12, ghost_y + 7), (cx - 8, ghost_y + 11),
        (cx - 3, ghost_y + 7), (cx + 1, ghost_y + 9),
        (cx + 2, ghost_y - 5),
    ])
    pygame.draw.arc(surface, (255, 255, 250), (cx - 17, ghost_y - 14, 18, 18),
                    math.pi, math.pi * 1.9, 2)
    pygame.draw.circle(surface, (38, 58, 76), (cx - 12, ghost_y - 5), 1)
    pygame.draw.circle(surface, (38, 58, 76), (cx - 5, ghost_y - 5), 1)
    pygame.draw.arc(surface, (67, 117, 111), (cx - 12, ghost_y - 2, 8, 6),
                    math.pi * 0.1, math.pi * 0.9, 1)

    for index in range(2):
        angle = time * 1.8 + index * math.pi + 0.4
        spark_x = int(cx + math.cos(angle) * 22)
        spark_y = int(cy + math.sin(angle) * 18)
        pygame.draw.circle(surface, (98, 244, 139, 70), (spark_x, spark_y), 4)
        pygame.draw.circle(surface, (199, 255, 177), (spark_x, spark_y), 1 + int(focus > 0.5))
    _draw_icon_math_badge(surface, cx, cy, "1 + 1", (93, 202, 111))


def draw_intermediate_icon(surface, cx, cy, time=0.0, focus=0.0):
    """Draw a ribbed pumpkin in a crooked witch hat with a live candle glow."""
    focus = max(0.0, min(1.0, focus))
    flicker = 0.72 + 0.28 * math.sin(time * 10.5 + 0.4)
    _draw_emblem_frame(surface, cx, cy, (237, 139, 50), time)

    glow = int(34 + 48 * flicker * (0.35 + focus * 0.65))
    pygame.draw.circle(surface, (255, 139, 36, glow), (cx, cy + 2), 20)
    pygame.draw.ellipse(surface, (150, 61, 25), (cx - 17, cy - 1, 34, 30))
    pygame.draw.ellipse(surface, (224, 105, 26), (cx - 16, cy - 3, 32, 29))
    pygame.draw.ellipse(surface, (255, 157, 41), (cx - 10, cy - 4, 20, 29))
    pygame.draw.ellipse(surface, (206, 84, 23), (cx - 16, cy - 1, 12, 25), 2)
    pygame.draw.ellipse(surface, (206, 84, 23), (cx + 4, cy - 1, 12, 25), 2)
    pygame.draw.line(surface, (113, 149, 53), (cx - 1, cy - 3), (cx + 2, cy - 10), 4)
    pygame.draw.line(surface, (184, 197, 90), (cx + 1, cy - 8), (cx + 4, cy - 11), 1)

    eye = (255, int(177 + 68 * flicker), 57)
    pygame.draw.polygon(surface, eye, [
        (cx - 12, cy + 3), (cx - 5, cy - 5), (cx - 3, cy + 5),
    ])
    pygame.draw.polygon(surface, eye, [
        (cx + 12, cy + 3), (cx + 5, cy - 5), (cx + 3, cy + 5),
    ])
    pygame.draw.polygon(surface, (255, 205, 91), [
        (cx - 9, cy + 12), (cx - 6, cy + 9), (cx - 2, cy + 12),
        (cx + 1, cy + 8), (cx + 5, cy + 11), (cx + 9, cy + 8),
        (cx + 8, cy + 16), (cx - 8, cy + 17),
    ])
    pygame.draw.line(surface, (129, 55, 22), (cx - 7, cy + 13),
                     (cx + 7, cy + 13), 1)

    pygame.draw.polygon(surface, (53, 38, 83), [
        (cx - 19, cy - 13), (cx + 18, cy - 16),
        (cx + 11, cy - 20), (cx + 8, cy - 29),
        (cx - 3, cy - 22), (cx - 13, cy - 20),
    ])
    pygame.draw.polygon(surface, (118, 79, 156), [
        (cx - 3, cy - 22), (cx + 8, cy - 29), (cx + 11, cy - 20),
    ])
    pygame.draw.polygon(surface, (79, 54, 121), [
        (cx - 23, cy - 14), (cx + 20, cy - 18),
        (cx + 19, cy - 14), (cx - 20, cy - 10),
    ])
    pygame.draw.rect(surface, (218, 173, 66), (cx - 1, cy - 20, 7, 5), border_radius=1)
    pygame.draw.rect(surface, (83, 54, 107), (cx + 1, cy - 19, 3, 3))

    if focus > 0.35:
        for index in range(2):
            phase = (time * 1.7 + index * 0.5) % 1.0
            ember_x = cx + (-20 if index == 0 else 20) + int(math.sin(time * 3 + index) * 2)
            ember_y = cy + 14 - int(phase * 23)
            alpha = int(190 * (1 - phase))
            pygame.draw.circle(surface, (255, 132, 42, alpha), (ember_x, ember_y), 3)
            pygame.draw.circle(surface, (255, 225, 122, alpha), (ember_x, ember_y), 1)
    _draw_icon_math_badge(surface, cx, cy, "Σ / √x", (239, 147, 56))


def draw_advanced_icon(surface, cx, cy, time=0.0, focus=0.0):
    """Draw a crowned skull with pulsing eyes and violet-red flame wisps."""
    focus = max(0.0, min(1.0, focus))
    pulse = 0.55 + 0.45 * math.sin(time * 12.0)
    rattle = int(math.sin(time * 27.0) * (1 + focus * 1.5))
    cx += rattle
    _draw_emblem_frame(surface, cx, cy, (205, 70, 99), time)

    pygame.draw.circle(surface, (177, 52, 94, int(30 + 42 * pulse)),
                       (cx, cy - 3), 21)
    for index in range(3):
        flame_x = cx - 12 + index * 12
        flame_y = cy - 20 - int((0.5 + 0.5 * math.sin(time * 11 + index * 1.8)) * 3)
        flame_color = (198, 71 + index * 10, 139, int(145 + 80 * pulse))
        pygame.draw.polygon(surface, flame_color, [
            (flame_x - 4, flame_y + 7), (flame_x - 3, flame_y + 1),
            (flame_x, flame_y - 7), (flame_x + 2, flame_y),
            (flame_x + 5, flame_y + 7),
        ])
        pygame.draw.line(surface, (255, 179, 197, int(130 * pulse)),
                         (flame_x, flame_y + 5), (flame_x, flame_y), 1)

    pygame.draw.polygon(surface, (73, 52, 53), [
        (cx - 19, cy - 16), (cx - 13, cy - 22), (cx - 8, cy - 17),
        (cx - 2, cy - 25), (cx + 4, cy - 17), (cx + 10, cy - 23),
        (cx + 14, cy - 16), (cx + 19, cy - 18), (cx + 16, cy - 11),
        (cx - 16, cy - 11),
    ])
    pygame.draw.polygon(surface, (216, 174, 76), [
        (cx - 19, cy - 16), (cx - 13, cy - 22), (cx - 8, cy - 17),
        (cx - 2, cy - 25), (cx + 4, cy - 17), (cx + 10, cy - 23),
        (cx + 14, cy - 16), (cx + 19, cy - 18), (cx + 16, cy - 11),
        (cx - 16, cy - 11),
    ], 2)
    for jewel_x in (cx - 11, cx, cx + 10):
        pygame.draw.circle(surface, (255, 208, 112), (jewel_x, cy - 16), 1)

    pygame.draw.circle(surface, (229, 232, 224), (cx, cy + 1), 14)
    pygame.draw.rect(surface, (219, 224, 220), (cx - 10, cy + 7, 20, 10),
                     border_radius=3)
    socket_color = (int(130 + 90 * pulse), 26, int(72 + 45 * pulse))
    pygame.draw.circle(surface, (255, 47, 86, int(75 + 115 * pulse)),
                       (cx - 6, cy), 7)
    pygame.draw.circle(surface, (255, 47, 86, int(75 + 115 * pulse)),
                       (cx + 6, cy), 7)
    pygame.draw.ellipse(surface, socket_color, (cx - 10, cy - 4, 8, 9))
    pygame.draw.ellipse(surface, socket_color, (cx + 2, cy - 4, 8, 9))
    pygame.draw.polygon(surface, (82, 57, 68), [
        (cx - 2, cy + 2), (cx + 2, cy + 2), (cx, cy + 7),
    ])
    pygame.draw.line(surface, (82, 57, 68), (cx - 8, cy + 10),
                     (cx + 8, cy + 10), 1)
    for tooth_x in (cx - 5, cx, cx + 5):
        pygame.draw.line(surface, (82, 57, 68), (tooth_x, cy + 10),
                         (tooth_x, cy + 15), 1)
    pygame.draw.line(surface, (250, 244, 222), (cx - 7, cy - 8),
                     (cx - 4, cy - 10), 1)
    _draw_icon_math_badge(surface, cx, cy, "∫ / O(n!)", (205, 76, 118))


def draw_difficulty_meter(surface, cx, cy, level, time=0.0, focus=0.0,
                          scale=1.0, color=(235, 145, 66)):
    """Draw three flame pips, with lit tiers glowing and the rest outlined."""
    layer = pygame.Surface((66, 42), pygame.SRCALPHA)
    for index in range(3):
        px = 12 + index * 21
        lit = index < level
        pulse = 0.72 + 0.28 * math.sin(time * (8.0 if level == 3 else 4.5) + index * 1.7)
        outer = [
            (px, 35), (px - 6, 28), (px - 6, 22), (px - 3, 16),
            (px - 1, 21), (px + 2, 12), (px + 5, 21),
            (px + 7, 26), (px + 5, 32),
        ]
        if lit:
            alpha = int((24 + 58 * pulse) * (0.45 + focus * 0.55))
            pygame.draw.circle(layer, (*color, alpha), (px, 25), 11)
            bright = tuple(min(255, int(channel * (0.78 + 0.22 * pulse)))
                           for channel in color)
            pygame.draw.polygon(layer, (*bright, 245), outer)
            pygame.draw.polygon(layer, (255, 226, 151, 235), [
                (px, 31), (px - 3, 27), (px - 1, 22),
                (px + 1, 25), (px + 3, 21), (px + 4, 28),
            ])
            pygame.draw.polygon(layer, (255, 255, 223, 215), [
                (px, 29), (px - 1, 26), (px + 1, 24), (px + 2, 28),
            ])
        else:
            pygame.draw.polygon(layer, (119, 124, 145, 105), outer, 1)
            pygame.draw.line(layer, (119, 124, 145, 85),
                             (px - 2, 31), (px + 3, 31), 1)

    width = max(1, int(layer.get_width() * scale))
    height = max(1, int(layer.get_height() * scale))
    if width != layer.get_width() or height != layer.get_height():
        layer = pygame.transform.smoothscale(layer, (width, height))
    surface.blit(layer, layer.get_rect(center=(cx, cy)))


def _draw_goblin_badge(surface, cx, cy, skin_col=(185, 85, 75)):
    # Pointy ears
    pygame.draw.polygon(surface, skin_col, [(cx - 14, cy - 2), (cx - 8, cy - 5), (cx - 9, cy + 3)])
    pygame.draw.polygon(surface, skin_col, [(cx + 14, cy - 2), (cx + 8, cy - 5), (cx + 9, cy + 3)])
    # Head & horns
    pygame.draw.rect(surface, skin_col, (cx - 9, cy - 8, 18, 17), border_radius=5)
    pygame.draw.polygon(surface, (230, 220, 200), [(cx - 7, cy - 8), (cx - 9, cy - 14), (cx - 3, cy - 8)])
    pygame.draw.polygon(surface, (230, 220, 200), [(cx + 7, cy - 8), (cx + 9, cy - 14), (cx + 3, cy - 8)])
    # Eyes & grin
    pygame.draw.circle(surface, (255, 230, 90), (cx - 4, cy - 2), 2)
    pygame.draw.circle(surface, (255, 230, 90), (cx + 4, cy - 2), 2)
    pygame.draw.line(surface, (40, 20, 25), (cx - 4, cy + 4), (cx + 4, cy + 4), 2)


# ── Reusable ornate RPG button ───────────────
class Button:
    def __init__(self, text, x, y, w, h,
                 color=PURPLE, hover_color=ORANGE, text_color=WHITE,
                 font=None, border_color=None, icon_type=None, orb_color=None,
                 separate_icon=False):
        self.text         = text
        self.rect         = pygame.Rect(x - w // 2, y - h // 2, w, h)
        self.color        = color
        self.hover_color  = hover_color
        self.text_color   = text_color
        self.font         = font
        self.border_color = border_color or (155, 110, 195)
        self.icon_type    = icon_type
        self.orb_color    = orb_color
        self.separate_icon = separate_icon
        self.selected     = False      # keyboard/keyboard-hover selection
        self._focus = 0.0
        self._time = 0.0
        self._last_update_tick = None

    def is_hovered(self):
        return self.rect.collidepoint(_logical_mouse_pos())

    def update(self, dt):
        self._time += dt / 1000.0
        target = 1.0 if self.is_hovered() or self.selected else 0.0
        self._focus += (target - self._focus) * min(1.0, dt / 90.0)
        self._last_update_tick = pygame.time.get_ticks()

    def draw(self, surface, motion_scale=1.0, offset_x=0, offset_y=0,
             icon_bob=0.0, orb_pulse=0.0):
        now = pygame.time.get_ticks()
        if self._last_update_tick != now:
            dt = 16 if self._last_update_tick is None else max(0, now - self._last_update_tick)
            self.update(dt)
        hovered  = self.is_hovered()
        active   = hovered or self.selected      # any form of focus
        pulse    = 0.5 + 0.5 * math.sin(self._time * 4.0)
        scale    = (1.0 + self._focus * 0.035) * motion_scale
        draw_rect = pygame.Rect(0, 0, int(self.rect.width * scale),
                                int(self.rect.height * scale))
        draw_rect.center = (self.rect.centerx + offset_x, self.rect.centery + offset_y)
        draw_rect.y -= int(self._focus * 3)

        if active:
            fill  = self.hover_color
            b_col = (255, 232, 130)              # bright yellow-gold
        else:
            fill  = self.color
            b_col = self.border_color

        # Pulsing aura halo when active (strong hover feedback)
        if active:
            aura = pygame.Surface((draw_rect.width + 26, draw_rect.height + 26),
                                  pygame.SRCALPHA)
            halo_col = (255, 205, 90)
            pygame.draw.rect(aura, (*halo_col, int((34 + 48 * pulse) * self._focus)),
                            (9, 9, draw_rect.width + 8, draw_rect.height + 8),
                            border_radius=16)
            surface.blit(aura, (draw_rect.x - 13, draw_rect.y - 13))

        # Drop shadow (deeper when active — button 'lifts')
        lift = 4 + int(self._focus * 4)
        shadow_rect = draw_rect.move(0, lift)
        pygame.draw.rect(surface, (14, 12, 26), shadow_rect, border_radius=12)

        # Outer ornate frame & inner panel
        draw_rect.y -= int(self._focus * 2)
        pygame.draw.rect(surface, b_col, draw_rect, border_radius=12)
        inner = draw_rect.inflate(-8, -8)
        pygame.draw.rect(surface, fill, inner, border_radius=8)
        pygame.draw.rect(surface, (28, 20, 40), inner, 2, border_radius=8)

        # Corner rivets
        for rx, ry in [
            (draw_rect.left + 7, draw_rect.top + 7),
            (draw_rect.right - 7, draw_rect.top + 7),
            (draw_rect.left + 7, draw_rect.bottom - 7),
            (draw_rect.right - 7, draw_rect.bottom - 7),
        ]:
            pygame.draw.circle(surface, b_col, (rx, ry), 3)

        # Selection chevron (▶) on the left when keyboard-selected
        if self.selected:
            cy = draw_rect.centery
            mx = draw_rect.left + 14
            glow = 0.6 + 0.4 * pulse
            chev_col = (int(255 * glow), int(226 * glow), 110)
            sway = int(math.sin(self._time * 5) * 3 * self._focus)
            for k in range(2):
                off = k * 7 + sway
                pygame.draw.polygon(surface, chev_col,
                    [(mx + off, cy - 8), (mx + off + 8, cy), (mx + off, cy + 8)])

        # Difficulty / character badge on left + status orb on right
        if self.icon_type == "avatar":
            _draw_avatar_badge(surface, draw_rect.right - 34, draw_rect.centery)
        elif self.icon_type in ("beginner", "intermediate", "advanced"):
            icon = pygame.Surface((64, 64), pygame.SRCALPHA)
            if self.icon_type == "beginner":
                draw_beginner_icon(icon, 32, 32, self._time, self._focus)
            elif self.icon_type == "intermediate":
                draw_intermediate_icon(icon, 32, 32, self._time, self._focus)
            else:
                draw_advanced_icon(icon, 32, 32, self._time, self._focus)
            icon_size = (max(1, int(icon.get_width() * scale)),
                         max(1, int(icon.get_height() * scale)))
            if icon_size != icon.get_size():
                icon = pygame.transform.smoothscale(icon, icon_size)
            if abs(icon_bob) > 0.1:
                icon = pygame.transform.smoothscale(
                    icon, (max(1, int(icon.get_width() * (1 + icon_bob * 0.01))),
                           max(1, int(icon.get_height() * (1 + icon_bob * 0.01)))))
            icon_center = (draw_rect.left + 58, draw_rect.centery + int(icon_bob))
            surface.blit(icon, icon.get_rect(center=icon_center))

        if self.icon_type in ("beginner", "intermediate", "advanced"):
            meter_level = 1 if self.icon_type == "beginner" else (
                2 if self.icon_type == "intermediate" else 3
            )
            draw_difficulty_meter(
                surface, draw_rect.right - 43, draw_rect.centery,
                meter_level, self._time, self._focus,
                scale=scale, color=self.orb_color or self.border_color,
            )
        elif self.orb_color:
            ox = draw_rect.right - 46
            oy = draw_rect.centery
            aura = pygame.Surface((38, 38), pygame.SRCALPHA)
            aura_alpha = int((24 + 36 * (0.5 + 0.5 * math.sin(self._time * 3))) * orb_pulse)
            pygame.draw.circle(aura, (*self.orb_color, aura_alpha), (19, 19), 17)
            surface.blit(aura, (ox - 19, oy - 19))
            if self.icon_type in ("candy", "book", "orb", "hint"):
                _draw_menu_item_badge(surface, ox, oy, self.icon_type, self.orb_color)
            else:
                pygame.draw.circle(surface, (30, 24, 38), (ox, oy), 12)
                orb_radius = 10 + int(2 * orb_pulse * pulse)
                pygame.draw.circle(surface, self.orb_color, (ox, oy), orb_radius)
                pygame.draw.circle(surface, WHITE, (ox - 3, oy - 3), 3)

        if self.font:
            if self.separate_icon:
                tx = draw_rect.centerx - 18
            elif self.icon_type == "avatar":
                tx = draw_rect.centerx
            else:
                tx = draw_rect.centerx - (14 if self.icon_type in ("pumpkin", "skull", "beginner", "intermediate", "advanced") else 0)
            text_col = (255, 250, 235) if active else self.text_color
            txt_rect = draw_text(surface, self.text, tx, draw_rect.centery,
                                 self.font, text_col, center=True)
            if self.icon_type == "pumpkin":
                icon = pygame.Surface((34, 34), pygame.SRCALPHA)
                _draw_mini_pumpkin_icon(icon, 17, 17 + int(math.sin(self._time * 5) * 2 * self._focus))
                icon = pygame.transform.rotate(icon, math.sin(self._time * 2.4) * 9 * self._focus)
                icon_x = draw_rect.right - 31 if self.separate_icon else txt_rect.right + 18
                surface.blit(icon, icon.get_rect(center=(icon_x, draw_rect.centery)))
            elif self.icon_type == "skull":
                icon = pygame.Surface((34, 34), pygame.SRCALPHA)
                _draw_mini_skull_icon(icon, 17, 17 + int(math.sin(self._time * 4) * 2 * self._focus))
                icon = pygame.transform.smoothscale(
                    icon, (int(34 * (1 + 0.08 * pulse * self._focus)),) * 2)
                icon_x = draw_rect.right - 31 if self.separate_icon else txt_rect.right + 18
                surface.blit(icon, icon.get_rect(center=(icon_x, draw_rect.centery)))

    def is_clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN
                and getattr(event, "button", 0) == 1
                and self.rect.collidepoint(event.pos))


class MenuAtmosphere:
    """Small procedural animation layers used only by the main menu."""

    _RUNES = ("π", "∑", "∫", "√", "∞", "λ", "Δ", "≠", "0", "1", "{}", "</>", "if")

    def __init__(self):
        rng = random.Random(731)
        self.time = 0.0
        self.stars = [
            (rng.randrange(18, SCREEN_W - 18), rng.randrange(18, 245),
             rng.random() * math.tau, rng.uniform(1.2, 3.8))
            for _ in range(52)
        ]
        self.bats = [
            [rng.uniform(-SCREEN_W, SCREEN_W), rng.uniform(42, 215),
             rng.uniform(34, 76), rng.random() * math.tau, rng.uniform(0.55, 1.0)]
            for _ in range(7)
        ]
        self.clouds = [
            [rng.uniform(0, SCREEN_W), rng.uniform(60, 192),
             rng.uniform(12, 27), rng.uniform(0.7, 1.2), rng.randrange(28, 54)]
            for _ in range(5)
        ]
        self.runes = []
        self.leaves = []
        self.particles = []
        self._rune_timer = 0.2
        self._leaf_timer = 1.1
        self._shoot_timer = 2.4
        self._shooting_star = None
        self._hover_timer = 0.0
        self._spider_phase = 0.0
        self._glow = pygame.Surface((128, 128), pygame.SRCALPHA)
        self._lamp_glow = self._glow.copy()
        self._moon_layer = pygame.Surface((SCREEN_W, 230), pygame.SRCALPHA)
        self._star_layer = pygame.Surface((SCREEN_W, 230), pygame.SRCALPHA)
        self._cloud_layer = pygame.Surface((SCREEN_W, 230), pygame.SRCALPHA)
        self._particle_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._fog_layers = [
            pygame.Surface((SCREEN_W, height), pygame.SRCALPHA)
            for height in (25, 40, 52)
        ]
        for radius in range(62, 3, -3):
            alpha = int(3 + 15 * (1 - radius / 62) ** 1.4)
            pygame.draw.circle(self._glow, (255, 215, 144, alpha), (64, 64), radius)

    def update(self, dt, buttons):
        seconds = max(0.0, min(dt, 100)) / 1000.0
        self.time += seconds
        self._spider_phase = (self._spider_phase + seconds / 8.0) % 1.0
        self._rune_timer -= seconds
        self._leaf_timer -= seconds
        self._shoot_timer -= seconds
        self._hover_timer -= seconds

        if self._rune_timer <= 0:
            self.runes.append([
                random.uniform(90, SCREEN_W - 90), random.uniform(SCREEN_H * 0.76, SCREEN_H * 0.91),
                random.choice(self._RUNES), random.uniform(0.6, 1.0), 0.0,
            ])
            self._rune_timer = random.uniform(0.38, 0.82)
        if self._leaf_timer <= 0:
            self.leaves.append([
                random.uniform(-35, 20), random.uniform(SCREEN_H * 0.76, SCREEN_H - 28),
                random.uniform(40, 90), random.uniform(-9, 9), random.random() * math.tau,
            ])
            self._leaf_timer = random.uniform(1.2, 2.8)
        if self._shoot_timer <= 0 and self._shooting_star is None:
            self._shooting_star = [
                random.uniform(SCREEN_W * 0.45, SCREEN_W + 20), random.uniform(18, 150), 0.0,
            ]
            self._shoot_timer = random.uniform(3.2, 6.0)

        if self._shooting_star is not None:
            self._shooting_star[0] -= 480 * seconds
            self._shooting_star[1] += 230 * seconds
            self._shooting_star[2] += seconds
            if self._shooting_star[2] > 0.8:
                self._shooting_star = None

        for bat in self.bats:
            bat[0] += bat[2] * seconds
            if bat[0] > SCREEN_W + 50:
                bat[0] = -50
                bat[1] = random.uniform(42, 215)
            bat[1] += math.sin(self.time * 1.8 + bat[3]) * 5 * seconds
        for cloud in self.clouds:
            cloud[0] += cloud[2] * seconds

        for rune in self.runes:
            rune[1] -= 22 * rune[3] * seconds
            rune[4] += seconds
        self.runes = [r for r in self.runes if r[4] < 3.2]

        for leaf in self.leaves:
            leaf[0] += leaf[2] * seconds
            leaf[1] += leaf[3] * seconds + math.sin(self.time * 3 + leaf[4]) * 5 * seconds
            leaf[4] += seconds * 4
        self.leaves = [leaf for leaf in self.leaves if leaf[0] < SCREEN_W + 30]

        for particle in self.particles:
            particle[0] += particle[2] * seconds
            particle[1] += particle[3] * seconds
            particle[3] += 22 * seconds
            particle[4] -= seconds
        self.particles = [p for p in self.particles if p[4] > 0]

        for button in buttons:
            if button._focus > 0.72 and self._hover_timer <= 0:
                self.emit_button(button.rect, 2)
                self._hover_timer = 0.12

    def emit_button(self, rect, count=12):
        for _ in range(count):
            side = random.randrange(4)
            if side == 0:
                x, y = random.uniform(rect.left, rect.right), rect.top
            elif side == 1:
                x, y = rect.right, random.uniform(rect.top, rect.bottom)
            elif side == 2:
                x, y = random.uniform(rect.left, rect.right), rect.bottom
            else:
                x, y = rect.left, random.uniform(rect.top, rect.bottom)
            angle = random.uniform(-math.pi, math.pi)
            speed = random.uniform(22, 75)
            glyph = random.choice(self._RUNES) if count > 3 else ""
            self.particles.append([
                x, y, math.cos(angle) * speed, math.sin(angle) * speed - 16,
                random.uniform(0.45, 0.9), glyph,
            ])

    def draw_sky(self, surface):
        # A second, softer halo makes the moonlight feel deeper than the static backdrop.
        surface.blit(self._glow, (int(SCREEN_W * 0.78) - 64, int(SCREEN_H * 0.14) - 64))
        shimmer = 0.5 + 0.5 * math.sin(self.time * 2.2)
        self._moon_layer.fill((0, 0, 0, 0))
        pygame.draw.circle(self._moon_layer, (255, 255, 235, int(22 * shimmer)), (int(SCREEN_W * 0.78) - 10, int(SCREEN_H * 0.14) - 6), 7)
        pygame.draw.circle(self._moon_layer, (255, 255, 245, int(17 * (1 - shimmer))), (int(SCREEN_W * 0.78) + 12, int(SCREEN_H * 0.14) + 8), 5)
        surface.blit(self._moon_layer, (0, 0))
        self._star_layer.fill((0, 0, 0, 0))
        for x, y, phase, speed in self.stars:
            pulse = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(self.time * speed + phase))
            alpha = int(30 + 190 * pulse)
            pygame.draw.circle(self._star_layer, (205, 222, 255, alpha),
                               (x, y), 1 if pulse < 0.78 else 2)
        surface.blit(self._star_layer, (0, 0))

        # Rounded cloud banks drift across the moon and the upper sky at different depths.
        self._cloud_layer.fill((0, 0, 0, 0))
        for x, y, _, scale, width in self.clouds:
            cx = int(x % (SCREEN_W + width * 2) - width)
            cy = int(y + math.sin(self.time * 0.22 + x) * 3)
            color = (31, 35, 59, int(66 * scale))
            pygame.draw.ellipse(self._cloud_layer, color, (cx, cy - 14, width, 34))
            pygame.draw.ellipse(self._cloud_layer, color, (cx + int(width * 0.2), cy - 24, int(width * 0.7), 38))
            pygame.draw.ellipse(self._cloud_layer, color, (cx + int(width * 0.52), cy - 12, int(width * 0.65), 30))
        surface.blit(self._cloud_layer, (0, 0))

        sway = math.sin(self.time * 0.7) * 5
        for tx, direction in ((48, -1), (SCREEN_W - 58, 1)):
            base_y = int(SCREEN_H * 0.62)
            pygame.draw.line(surface, (20, 18, 33), (tx, base_y - 122),
                             (tx + direction * (47 + sway), base_y - 176), 7)
            pygame.draw.line(surface, (20, 18, 33), (tx + direction * 24, base_y - 151),
                             (tx + direction * (64 + sway), base_y - 147), 4)

        for x, y, _, phase, scale in self.bats:
            flap = math.sin(self.time * 15 + phase) * 8 * scale
            bx, by = int(x), int(y + math.sin(self.time * 2 + phase) * 6)
            col = (11, 12, 26)
            pygame.draw.ellipse(surface, col, (int(bx - 3 * scale), int(by - 2 * scale),
                                               int(7 * scale), int(5 * scale)))
            pygame.draw.polygon(surface, col, [
                (bx - 2, by), (int(bx - 12 * scale), int(by - 7 * scale + flap)),
                (int(bx - 8 * scale), int(by + 3 * scale)), (bx, by + 1),
                (int(bx + 8 * scale), int(by + 3 * scale)),
                (int(bx + 12 * scale), int(by - 7 * scale + flap)), (bx + 2, by),
            ])

        if self._shooting_star is not None:
            sx, sy, age = self._shooting_star
            alpha = max(0, int(220 * (1 - age / 0.8)))
            self._moon_layer.fill((0, 0, 0, 0))
            pygame.draw.line(self._moon_layer, (255, 234, 178, alpha),
                             (int(sx), int(sy)), (int(sx + 38), int(sy - 19)), 2)
            pygame.draw.circle(self._moon_layer, (255, 250, 220, alpha), (int(sx), int(sy)), 2)
            surface.blit(self._moon_layer, (0, 0))

        self._draw_spider(surface, 38, self._spider_phase)
        self._draw_spider(surface, SCREEN_W - 38, (self._spider_phase + 0.46) % 1.0)

    @staticmethod
    def _draw_spider(surface, x, phase):
        drop = (1 - abs(phase * 2 - 1)) * 30
        y = 44 + int(drop)
        pygame.draw.line(surface, (115, 128, 155), (x, 40), (x, y - 4), 1)
        pygame.draw.circle(surface, (28, 23, 38), (x, y), 3)
        pygame.draw.circle(surface, (190, 170, 190), (x - 1, y - 1), 1)
        for side in (-1, 1):
            for offset in (-2, 1, 3):
                pygame.draw.line(surface, (28, 23, 38), (x + side * 2, y + offset),
                                 (x + side * 5, y + offset - 2), 1)

    def draw_ground(self, surface, font_sm):
        # Warm, softly flickering lantern pools.
        flicker = 0.82 + 0.18 * math.sin(self.time * 8.0) * math.sin(self.time * 2.7)
        self._lamp_glow.set_alpha(int(155 * flicker))
        road_y = int(SCREEN_H * 0.76)
        for lamp_x in (int(SCREEN_W * 0.24), int(SCREEN_W * 0.76)):
            surface.blit(self._lamp_glow, (lamp_x - 64, road_y - 88))
            for index in range(4):
                angle = self.time * (0.8 + index * 0.08) + index * math.tau / 4
                fx = int(lamp_x + math.cos(angle) * (22 + index * 3))
                fy = int(road_y - 62 + math.sin(angle * 1.3) * 13)
                pygame.draw.circle(surface, (255, 205, 104), (fx, fy), 4)
                pygame.draw.circle(surface, (255, 244, 181), (fx, fy), 2)

        fog_specs = ((SCREEN_H * 0.67, 25, 28, 0.45),
                     (SCREEN_H * 0.78, 40, 34, -0.7),
                     (SCREEN_H * 0.88, 52, 48, 0.9))
        for (band_y, height, alpha, speed), fog in zip(fog_specs, self._fog_layers):
            fog.fill((0, 0, 0, 0))
            offset = int(self.time * speed * 34) % 230
            for i, x in enumerate(range(-240, SCREEN_W + 120, 130)):
                y = int(height * 0.22 + math.sin(self.time * 0.7 + i) * 5)
                pygame.draw.ellipse(fog, (198, 208, 235, alpha), (x + offset, y, 190, int(height * 0.65)))
            surface.blit(fog, (0, int(band_y)))

        for x, y, symbol, speed, age in self.runes:
            fade = max(0.0, min(1.0, (3.2 - age) / 0.75, age / 0.3))
            image = font_sm.render(symbol, True, (255, 198, 116) if symbol not in ("0", "1", "{}", "</>", "if") else (140, 223, 204))
            image.set_alpha(int(155 * fade))
            aura = font_sm.render(symbol, True, (255, 205, 126))
            aura.set_alpha(int(34 * fade))
            surface.blit(aura, aura.get_rect(center=(int(x + math.sin(age * 2) * 6), int(y) + 1)))
            surface.blit(image, image.get_rect(center=(int(x + math.sin(age * 2) * 6), int(y))))

        for x, y, _, _, phase in self.leaves:
            lx, ly = int(x), int(y)
            leaf_color = (190, 75 + int(22 * (0.5 + 0.5 * math.sin(phase))), 35)
            points = [(lx, ly - 5), (lx + 6, ly - 1), (lx + 2, ly + 5), (lx - 5, ly + 2)]
            pygame.draw.polygon(surface, leaf_color, points)
            pygame.draw.line(surface, (230, 150, 66), points[0], points[2], 1)

    def draw_particles(self, surface, font_sm):
        self._particle_layer.fill((0, 0, 0, 0))
        for x, y, _, _, life, glyph in self.particles:
            alpha = int(255 * min(1.0, life / 0.9))
            if glyph:
                image = font_sm.render(glyph, True, (255, 220, 139))
                image.set_alpha(alpha)
                self._particle_layer.blit(image, image.get_rect(center=(int(x), int(y))))
            else:
                pygame.draw.circle(self._particle_layer, (255, 207, 100, alpha), (int(x), int(y)), 2)
        surface.blit(self._particle_layer, (0, 0))


# ── Main menu ────────────────────────────────
class MainMenuScreen:
    def __init__(self, font_sm, font_md, font_lg):
        cx = SCREEN_W // 2
        self.font_sm  = font_sm
        self.font_md  = font_md
        self.font_lg  = font_lg
        self.candy_balance = 0
        button_width = 270
        left_button_x = cx - 152
        right_button_x = cx + 152
        self.btn_play = Button("PLAY", left_button_x, 362, button_width, 46,
                               color=(66, 36, 98), hover_color=(96, 52, 138),
                               border_color=(142, 92, 190),
                               font=font_md, icon_type="pumpkin", separate_icon=True)
        self.btn_avatar = Button("SELECT HERO", right_button_x, 362, button_width, 46,
                                 color=(50, 38, 82), hover_color=(78, 48, 112),
                                 border_color=(220, 150, 62),
                                 font=font_md, icon_type="avatar", separate_icon=True)
        self.btn_shop = Button("SHOP", left_button_x, 416, button_width, 46,
                               color=(67, 43, 74), hover_color=(111, 63, 94),
                               border_color=(230, 170, 70), font=font_md, icon_type="candy",
                               orb_color=(255, 190, 75), separate_icon=True)
        self.btn_trophies = Button("TROPHIES", right_button_x, 416, button_width, 46,
                                   color=(54, 42, 75), hover_color=(86, 62, 115),
                                   border_color=(178, 140, 220), font=font_md, icon_type="orb",
                                   orb_color=(206, 164, 255), separate_icon=True)
        self.btn_grimoire = Button("GRIMOIRE", left_button_x, 470, button_width, 46,
                                   color=(44, 49, 73), hover_color=(67, 83, 121),
                                   border_color=(113, 197, 194), font=font_md, icon_type="book",
                                   orb_color=(112, 221, 193), separate_icon=True)
        self.btn_how_to_play = Button("HOW TO PLAY", right_button_x, 470, button_width, 46,
                                      color=(50, 46, 70), hover_color=(84, 74, 105),
                                      border_color=(205, 182, 135), font=font_md, icon_type="hint",
                                      orb_color=(245, 220, 155), separate_icon=True)
        self.btn_quit = Button("QUIT", cx, 524, button_width, 46,
                               color=(46, 28, 66), hover_color=(125, 38, 48),
                               border_color=(225, 135, 42),
                               font=font_md, icon_type="skull", separate_icon=True)
        self.avatar_choice = "boy"
        self._frame = 0
        self._web_overlay = _get_startup_web_overlay()
        self._actions = [
            "play", "avatar", "shop", "trophies", "grimoire", "how_to_play", "quit"
        ]
        self._btns = [
            self.btn_play, self.btn_avatar, self.btn_shop, self.btn_trophies,
            self.btn_grimoire, self.btn_how_to_play, self.btn_quit,
        ]
        self._kb_idx = 0        # keyboard-focused button index
        self.atmosphere = MenuAtmosphere()
        self._fade_alpha = 255
        self._transition_target = None
        self._transition_time = 0.0
        self._ready_action = None
        self._face_glow = pygame.Surface((112, 78), pygame.SRCALPHA)
        for radius in range(37, 5, -4):
            alpha = int(75 * (1 - radius / 42) ** 1.5)
            pygame.draw.circle(self._face_glow, (255, 202, 76, alpha), (56, 38), radius)
        self._fade_veil = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._sync_kb()

    def _sync_kb(self):
        """Mark the keyboard-selected button."""
        for i, b in enumerate(self._btns):
            b.selected = (i == self._kb_idx)

    def handle_event(self, event):
        if self._transition_target is not None:
            return None

        # Keyboard nav
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_DOWN, pygame.K_s, pygame.K_TAB):
                self._kb_idx = (self._kb_idx + 1) % len(self._btns)
                self._sync_kb()
            elif event.key in (pygame.K_UP, pygame.K_w):
                self._kb_idx = (self._kb_idx - 1) % len(self._btns)
                self._sync_kb()
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                return self._activate(self._fire(self._kb_idx), self._btns[self._kb_idx])
        # Mouse: update keyboard focus to whatever is hovered
        if event.type == pygame.MOUSEMOTION:
            for i, b in enumerate(self._btns):
                if b.is_hovered():
                    self._kb_idx = i
                    self._sync_kb()
        # Clicks
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 0) == 1:
            for action, button in zip(self._actions, self._btns):
                if button.rect.collidepoint(event.pos):
                    return self._activate(action, button)
        return None

    def _activate(self, action, button):
        if action == "quit":
            return "quit"
        self.atmosphere.emit_button(button.rect, 18)
        self._transition_target = action
        self._transition_time = 0.0
        return "transition"

    def _fire(self, idx):
        return self._actions[idx]

    def update(self, dt):
        self.atmosphere.update(dt, self._btns)
        for button in self._btns:
            button.update(dt)
        if self._transition_target is None:
            self._fade_alpha = max(0, self._fade_alpha - dt * 0.34)
            return
        self._transition_time += dt
        self._fade_alpha = min(255, int(self._transition_time * 0.82))
        if self._transition_time >= 320:
            self._fade_alpha = 255
            self._ready_action = self._transition_target
            self._transition_target = None

    def consume_transition(self):
        action = self._ready_action
        self._ready_action = None
        return action

    def draw(self, surface):
        self._frame += 1
        _draw_spooky_backdrop(
            surface, frame=self._frame, show_vampire=False, show_ghost=False,
            road_detail=True,
        )
        self.atmosphere.draw_sky(surface)
        _draw_startup_atmosphere(surface, self._frame, self.font_sm, self._web_overlay)
        self.atmosphere.draw_ground(surface, self.font_sm)

        bob = int(math.sin(self.atmosphere.time * 2.1) * 6)
        cx  = SCREEN_W // 2
        py  = int(SCREEN_H * 0.19) + bob

        # Detailed Jack-o'-lantern centerpiece
        glow_strength = int(50 + 25 * (0.5 + 0.5 * math.sin(self.atmosphere.time * 7)))
        self._face_glow.set_alpha(glow_strength)
        surface.blit(self._face_glow, (cx - 56, py - 31))
        pygame.draw.ellipse(surface, (215, 95, 18),  (cx - 64, py - 46, 128, 96))
        pygame.draw.ellipse(surface, (242, 122, 28), (cx - 44, py - 46, 88, 96))
        pygame.draw.ellipse(surface, (255, 148, 42), (cx - 22, py - 46, 44, 96))
        # Curved green stem
        pygame.draw.polygon(surface, (62, 118, 44), [(cx - 8, py - 44), (cx + 6, py - 44), (cx + 14, py - 64), (cx + 2, py - 66)])
        # Glowing eyes, nose & grin
        candle = int(220 + 35 * (0.5 + 0.5 * math.sin(self.atmosphere.time * 8)))
        candle_color = (255, candle, 105)
        pygame.draw.polygon(surface, candle_color, [(cx - 32, py - 8), (cx - 18, py - 24), (cx - 8, py - 8)])
        pygame.draw.polygon(surface, candle_color, [(cx + 32, py - 8), (cx + 18, py - 24), (cx + 8, py - 8)])
        pygame.draw.polygon(surface, candle_color, [(cx - 5, py + 2), (cx + 5, py + 2), (cx, py - 5)])
        pygame.draw.arc(surface, candle_color, pygame.Rect(cx - 32, py - 2, 64, 28), math.pi + 0.2, 2 * math.pi - 0.2, 5)

        # A playful companion ghost traces a small figure-eight beside the pumpkin.
        mouse_x, mouse_y = _logical_mouse_pos()
        ghost_x = cx + 78 + int(math.sin(self.atmosphere.time * 1.2) * 17)
        ghost_y = py - 28 + int(math.sin(self.atmosphere.time * 2.4) * 8)
        ghost_x += max(-3, min(3, int((mouse_x - ghost_x) / 70)))
        if abs(mouse_x - ghost_x) < 90 and abs(mouse_y - ghost_y) < 70:
            ghost_y -= 4
        draw_ghost(surface, ghost_x, ghost_y, frame=self._frame, speaking=False)
        pygame.draw.ellipse(surface, (64, 48, 65), (ghost_x - 17, ghost_y + 20, 34, 7))

        # Embossed, outlined title with independent word bobbing.
        ty = int(SCREEN_H * 0.36)
        trick_y = ty + int(math.sin(self.atmosphere.time * 1.8) * 3)
        think_y = ty + int(math.sin(self.atmosphere.time * 1.8 + 1.2) * 3)
        trick_rect = self._draw_title_word(surface, "TRICK", cx - 138, trick_y,
                                           (245, 128, 32), (255, 198, 104), (83, 37, 30))
        for dx, drip_h in [(-38, 9), (-12, 12), (14, 8), (36, 11)]:
            rx = trick_rect.centerx + dx
            ry = trick_rect.bottom - 3
            pygame.draw.rect(surface, (232, 108, 128), (rx - 2, ry, 4, drip_h), border_radius=2)
            pygame.draw.circle(surface, (232, 108, 128), (rx, ry + drip_h), 2)
        draw_text(surface, "or", cx - 6, ty + 2, self.font_md, WHITE, center=True)
        self._draw_title_word(surface, "THINK", cx + 138, think_y,
                              (252, 224, 88), (183, 246, 255), (45, 54, 74))

        draw_text(surface,
                  "A haunted world of Maths & Coding",
                  cx, int(SCREEN_H * 0.44), self.font_sm, (235, 240, 255), center=True)

        # Character pairs frame the menu: boy + boy ghost on left, girl + girl ghost on right.
        left_x = 112
        right_x = SCREEN_W - left_x
        pair_y = int(SCREEN_H * 0.72) + int(math.sin(self.atmosphere.time * 2.2) * 4)
        left_near = math.hypot(mouse_x - left_x, mouse_y - pair_y) < 75
        right_near = math.hypot(mouse_x - right_x, mouse_y - pair_y) < 75
        breath = 0.5 + 0.5 * math.sin(self.atmosphere.time * 2.2)
        shadow_w = int(118 + breath * 8)
        pygame.draw.ellipse(surface, (16, 15, 30),
                            (left_x - shadow_w // 2, pair_y + 64, shadow_w, 11 + int(breath * 3)))
        pygame.draw.ellipse(surface, (16, 15, 30),
                            (right_x - shadow_w // 2, pair_y + 64, shadow_w, 11 + int(breath * 3)))
        left_char_x, char_y = left_x - 52, pair_y - 36
        right_char_x = right_x - 52
        draw_player(surface, left_char_x, char_y, facing_right=True,
                    frame=self._frame + int(left_near) * 3, avatar="boy", scale=1.75)
        if (self.atmosphere.time + 0.4) % 4.2 < 0.12:
            self._draw_hero_blink(surface, left_char_x, char_y)
        draw_ghost(surface, left_x + 42, pair_y - 12 - (4 if left_near else 0), frame=self._frame,
                   speaking=False, avatar="boy", scale=1.35)
        draw_player(surface, right_char_x, char_y, facing_right=True,
                    frame=self._frame + int(right_near) * 3, avatar="girl", scale=1.75)
        if (self.atmosphere.time + 2.5) % 4.2 < 0.12:
            self._draw_hero_blink(surface, right_char_x, char_y)
        draw_ghost(surface, right_x + 42, pair_y - 12 - (4 if right_near else 0), frame=self._frame,
                   speaking=False, avatar="girl", scale=1.35)

        for button in self._btns:
            button.draw(surface)
        self.atmosphere.draw_particles(surface, self.font_sm)

        # Bottom dark control hint bar
        pygame.draw.rect(surface, (16, 16, 32), (0, SCREEN_H - 36, SCREEN_W, 36))
        draw_text(surface,
                  "Arrow keys / WASD to move  •  Enter a house to play  •  H for hint",
                  cx, SCREEN_H - 18, self.font_sm, (220, 225, 240), center=True)

        if self._fade_alpha > 0:
            self._fade_veil.fill((5, 6, 18, int(self._fade_alpha)))
            surface.blit(self._fade_veil, (0, 0))

    @staticmethod
    def _draw_hero_blink(surface, x, y):
        eye_y = y + 42
        for eye_x in (x + 33, x + 50):
            pygame.draw.line(surface, (105, 54, 65), (eye_x - 3, eye_y), (eye_x + 3, eye_y), 2)

    def _draw_title_word(self, surface, word, cx, cy, color, highlight, outline):
        image = self.font_lg.render(word, True, color)
        rect = image.get_rect(center=(cx, cy))
        shadow = self.font_lg.render(word, True, (12, 8, 24))
        surface.blit(shadow, shadow.get_rect(center=(cx + 3, cy + 5)))
        edge = self.font_lg.render(word, True, outline)
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2),
                       (-1, -1), (1, -1), (-1, 1), (1, 1)):
            surface.blit(edge, edge.get_rect(center=(cx + dx, cy + dy)))
        surface.blit(image, rect)
        shine = self.font_lg.render(word, True, highlight)
        shine.set_alpha(72)
        surface.blit(shine, shine.get_rect(center=(cx - 1, cy - 1)))
        return rect

# ── Avatar / character picker ─────────────────
class AvatarScreen:
    def __init__(self, font_sm, font_md, font_lg, current="boy"):
        self.font_sm = font_sm
        self.font_md = font_md
        self.font_lg = font_lg
        self.avatar_choice = current
        self._frame = 0
        self._web_overlay = _get_startup_web_overlay()
        card_w, card_h = 300, 300
        card_y = 205
        self.cards = {
            "boy": pygame.Rect(150, card_y, card_w, card_h),
            "girl": pygame.Rect(SCREEN_W - 150 - card_w, card_y, card_w, card_h),
        }
        self.btn_play = Button("PLAY", 350, 562, 300, 58,
                               color=(66, 36, 98), hover_color=(96, 52, 138),
                               border_color=(142, 92, 190), font=font_md,
                               icon_type="pumpkin")
        self.btn_back = Button("BACK TO MENU", 674, 562, 300, 58,
                               color=(46, 28, 66), hover_color=(125, 38, 48),
                               border_color=(225, 135, 42), font=font_md,
                               icon_type="skull")

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 0) == 1:
            for avatar, rect in self.cards.items():
                if rect.collidepoint(event.pos):
                    self.avatar_choice = avatar
                    return avatar
        if self.btn_play.is_clicked(event):
            return "play"
        if self.btn_back.is_clicked(event):
            return "back"
        return None

    def draw(self, surface):
        self._frame += 1
        _draw_spooky_backdrop(
            surface, frame=self._frame, show_vampire=False, show_ghost=True,
            road_detail=True,
        )
        _draw_startup_atmosphere(surface, self._frame, self.font_sm, self._web_overlay)

        draw_text(surface, "CHOOSE YOUR CHARACTER",
                  SCREEN_W // 2, 125, self.font_lg,
                  (255, 196, 92), center=True)
        draw_text(surface, "Select a haunted hero and companion",
                  SCREEN_W // 2, 165, self.font_md,
                  (225, 220, 235), center=True)

        mouse_pos = _logical_mouse_pos()
        for avatar, rect in self.cards.items():
            selected = avatar == self.avatar_choice
            hovered = rect.collidepoint(mouse_pos)
            border = (255, 190, 72) if selected else ((178, 126, 180) if hovered else (105, 74, 132))
            if selected or hovered:
                pulse = int(18 + 12 * (0.5 + 0.5 * math.sin(pygame.time.get_ticks() * 0.008)))
                halo = pygame.Surface((rect.width + 24, rect.height + 24), pygame.SRCALPHA)
                pygame.draw.rect(halo, (255, 190, 92, pulse),
                                 (8, 8, rect.width + 8, rect.height + 8), border_radius=12)
                surface.blit(halo, (rect.left - 12, rect.top - 12))
            pygame.draw.rect(surface, (18, 15, 32), rect.move(0, 6), border_radius=10)
            pygame.draw.rect(surface, border, rect, 4, border_radius=10)
            pygame.draw.rect(surface, (50, 36, 78), rect.inflate(-12, -12), border_radius=7)

            label = "GHOST BOY" if avatar == "boy" else "GHOST GIRL"
            draw_text(surface, label, rect.centerx, rect.top + 30,
                      self.font_md, (255, 236, 190), center=True)

            draw_player(surface, rect.left + 54, rect.top + 78,
                        facing_right=True, frame=self._frame,
                        avatar=avatar, scale=2.1)
            draw_ghost(surface, rect.right - 92, rect.top + 95,
                       frame=self._frame, speaking=selected,
                       avatar=avatar, scale=1.45)

            status = "SELECTED" if selected else "SELECT"
            status_color = (255, 195, 72) if selected else (220, 212, 232)
            draw_text(surface, status, rect.centerx, rect.bottom - 34,
                      self.font_md, status_color, center=True)

        self.btn_play.draw(surface)
        self.btn_back.draw(surface)


# ── Difficulty picker ─────────────────────────
class DifficultyScreen:
    _PALETTE = ((68, 174, 112), (239, 145, 66), (157, 73, 118))
    _RUNE_GLYPHS = ("π", "∑", "λ", "{}", "0", "1")

    def __init__(self, font_sm, font_md, font_lg):
        cx = SCREEN_W // 2
        self.font_sm = font_sm
        self.font_md = font_md
        self.font_lg = font_lg
        self._frame  = 0
        self._kb_idx = 0
        self._web_overlay = _get_startup_web_overlay()

        styles = [
            # Beginner: sprout badge with green orb
            ((34, 96, 46),  (48, 128, 62),  (76, 168, 86),  "beginner",     (72, 212, 88)),
            # Intermediate: pumpkin badge with amber orb
            ((224, 126, 24), (245, 148, 38), (255, 185, 68), "intermediate", (242, 175, 58)),
            # Advanced: skull badge with red orb
            ((118, 22, 26), (152, 32, 36),  (185, 48, 52),  "advanced",     (225, 58, 58)),
        ]

        self.btns = []
        for i, d in enumerate(DIFFICULTIES):
            col, hov, brd, icon, orb = styles[i % len(styles)]
            self.btns.append(
                Button(d, cx, int(SCREEN_H * 0.41) + i * 96, 360, 68,
                       color=col, hover_color=hov, border_color=brd,
                       font=font_md, icon_type=icon, orb_color=orb)
            )
        self._sync_kb()

        self.time = 0.0
        self._intro_time = 0.0
        self._selection_age = 10.0
        self._ambient_color = [float(c) for c in self._PALETTE[0]]
        self._particles = []
        self._rings = []
        self._runes = []
        self._rune_timer = 0.25
        self._ember_timer = 0.0
        self._lightning_timer = 0.4
        self._lightning = []
        self._description_from = 0
        self._description_age = 0.4
        self._pending_confirmation = None
        self._confirmation_age = 0.0
        self._ready_confirmation = None
        self._flash = 0.0
        self._village_fx = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._effect_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._flash_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._fog_layers = [
            pygame.Surface((SCREEN_W + 260, 56), pygame.SRCALPHA),
            pygame.Surface((SCREEN_W + 260, 70), pygame.SRCALPHA),
        ]
        self._sheen_layer = pygame.Surface((400, 90), pygame.SRCALPHA)
        self._ghost_layer = pygame.Surface((72, 76), pygame.SRCALPHA)
        self._descriptions = (
            "Beginner: a gentle warm-up for brave new thinkers",
            "Intermediate: trickier puzzles with a little more bite",
            "Advanced: formidable riddles for the fearless",
        )
        self._description_surfaces = [
            self.font_sm.render(text, True, (225, 230, 245))
            for text in self._descriptions
        ]

    def set_current_difficulty(self, difficulty):
        try:
            self._kb_idx = DIFFICULTIES.index(difficulty)
        except ValueError:
            self._kb_idx = 0
        self._sync_kb()
        self.time = 0.0
        self._intro_time = 0.0
        self._selection_age = 10.0
        self._ambient_color = [float(c) for c in self._PALETTE[self._kb_idx]]
        self._particles.clear()
        self._rings.clear()
        self._runes.clear()
        self._lightning.clear()
        self._pending_confirmation = None
        self._ready_confirmation = None
        self._flash = 0.0
        self._description_from = self._kb_idx
        self._description_age = 0.4

    def _sync_kb(self):
        for i, b in enumerate(self.btns):
            b.selected = (i == self._kb_idx)

    def _emit_particles(self, x, y, count, glyphs=(), color=None, radial=True):
        palette = color or tuple(int(c) for c in self._ambient_color)
        symbols = tuple(glyphs)
        for index in range(count):
            angle = (math.tau * index / max(1, count)) + random.uniform(-0.2, 0.2)
            speed = random.uniform(32, 108) if radial else random.uniform(10, 42)
            glyph = random.choice(symbols) if symbols and random.random() < 0.65 else ""
            self._particles.append([
            float(x), float(y), math.cos(angle) * speed,
            math.sin(angle) * speed - (12 if not radial else 0),
            random.uniform(0.42, 0.92), glyph, palette,
            ])

    def _set_selection(self, index):
        if index == self._kb_idx:
            return
        self._description_from = self._kb_idx
        self._description_age = 0.0
        self._kb_idx = index
        self._sync_kb()
        self._selection_age = 0.0
        rect = self.btns[index].rect
        tint = self._PALETTE[index]
        self._rings.append([rect.centerx, rect.centery, 0.0, 0.46, tint])
        self._emit_particles(rect.centerx, rect.centery, 16,
                         ("π", "∑", "0", "1", "*"), tint)
        if index == 0:
            self._emit_particles(SCREEN_W - 115, SCREEN_H - 165, 6,
                             ("*", "π"), tint, radial=False)

    def _begin_confirmation(self):
        if self._pending_confirmation is not None:
            return None
        rect = self.btns[self._kb_idx].rect
        self._pending_confirmation = DIFFICULTIES[self._kb_idx]
        self._confirmation_age = 0.0
        self._flash = 0.32
        self._rings.append([rect.centerx, rect.centery, 0.0, 0.62,
                        (255, 242, 190)])
        self._emit_particles(rect.centerx, rect.centery, 34,
                         ("π", "∑", "∫", "0", "1"),
                         (255, 222, 130))
        return "confirming"

    def consume_confirmation(self):
        selected = self._ready_confirmation
        self._ready_confirmation = None
        return selected

    def handle_event(self, event):
        if self._pending_confirmation is not None:
            return None
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_DOWN, pygame.K_s, pygame.K_TAB):
                self._set_selection((self._kb_idx + 1) % len(self.btns))
            elif event.key in (pygame.K_UP, pygame.K_w):
                self._set_selection((self._kb_idx - 1) % len(self.btns))
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                return self._begin_confirmation()
        if event.type == pygame.MOUSEMOTION:
            for i, btn in enumerate(self.btns):
                if btn.is_hovered():
                    self._set_selection(i)
        for i, btn in enumerate(self.btns):
            if btn.is_clicked(event):
                self._set_selection(i)
                return self._begin_confirmation()
        return None

    def update(self, dt):
        seconds = max(0.0, min(float(dt), 0.1))
        self.time += seconds
        self._intro_time += seconds
        self._selection_age += seconds
        self._description_age = min(0.38, self._description_age + seconds)
        self._flash = max(0.0, self._flash - seconds)
        for button in self.btns:
            button.update(seconds * 1000)

        target = self._PALETTE[self._kb_idx]
        blend = 1.0 - math.exp(-seconds * 2.8)
        for channel in range(3):
            self._ambient_color[channel] += (target[channel] - self._ambient_color[channel]) * blend

        for particle in self._particles:
            particle[0] += particle[2] * seconds
            particle[1] += particle[3] * seconds
            particle[3] += 36 * seconds
            particle[4] -= seconds
        self._particles = [p for p in self._particles if p[4] > 0]
        for ring in self._rings:
            ring[2] += seconds
        self._rings = [r for r in self._rings if r[2] < r[3]]

        self._rune_timer -= seconds
        if self._rune_timer <= 0:
            self._runes.append([
            random.uniform(72, SCREEN_W - 72), random.uniform(SCREEN_H * 0.74, SCREEN_H * 0.91),
            random.choice(self._RUNE_GLYPHS), random.uniform(12, 23), random.uniform(2.4, 4.0),
            ])
            self._rune_timer = random.uniform(0.38, 0.78)
        for rune in self._runes:
            rune[1] -= rune[3] * seconds
            rune[4] -= seconds
        self._runes = [r for r in self._runes if r[4] > 0]

        if self._kb_idx == 1:
            self._ember_timer -= seconds
            if self._ember_timer <= 0:
                rect = self.btns[1].rect
                self._emit_particles(random.uniform(rect.left + 25, rect.right - 25),
                                     rect.bottom - 8, 1, (), (255, 164, 75), radial=False)
                self._ember_timer = 0.22

        self._update_lightning(seconds)
        if self._pending_confirmation is not None:
            self._confirmation_age += seconds
            if self._confirmation_age >= 0.48:
                self._ready_confirmation = self._pending_confirmation
                self._pending_confirmation = None

    def _update_lightning(self, seconds):
        self._lightning_timer -= seconds
        if self._kb_idx == 2 and self._lightning_timer <= 0:
            rect = self.btns[2].rect
            side = random.randrange(4)
            if side == 0:
                x, y, dx, dy = rect.left + random.randrange(20, rect.width - 20), rect.top, 0, 1
            elif side == 1:
                x, y, dx, dy = rect.right, rect.top + random.randrange(12, rect.height - 12), -1, 0
            elif side == 2:
                x, y, dx, dy = rect.left + random.randrange(20, rect.width - 20), rect.bottom, 0, -1
            else:
                x, y, dx, dy = rect.left, rect.top + random.randrange(12, rect.height - 12), 1, 0
            points = [(x, y)]
            for step in range(1, 5):
                points.append((x + dx * step * 6 + random.randrange(-4, 5),
                               y + dy * step * 5 + random.randrange(-4, 5)))
            self._lightning.append([points, 0.0])
            self._lightning_timer = random.uniform(0.42, 1.05)
        for bolt in self._lightning:
            bolt[1] += seconds
        self._lightning = [bolt for bolt in self._lightning if bolt[1] < 0.18]

    def _draw_environment(self, surface):
        self._village_fx.fill((0, 0, 0, 0))
        tint = tuple(int(c) for c in self._ambient_color)

        # Two counter-drifting tinted fog banks pass across the cemetery fence.
        fog_specs = ((int(SCREEN_H * 0.66), 56, 32, 15.0),
                 (int(SCREEN_H * 0.75), 70, 26, -10.0))
        for index, (band_y, height, alpha, speed) in enumerate(fog_specs):
            fog = self._fog_layers[index]
            fog.fill((0, 0, 0, 0))
            for puff in range(8):
                x = puff * 190 + int(math.sin(self.time * 0.42 + puff) * 18)
                y = int(height * 0.22 + math.sin(self.time * 0.8 + puff * 1.7) * 6)
                pygame.draw.ellipse(fog, (*tint, alpha), (x, y, 225, int(height * 0.65)))
            tile_w = fog.get_width()
            offset = int(self.time * speed) % tile_w
            surface.blit(fog, (-offset, band_y))
            surface.blit(fog, (-offset + tile_w, band_y))

        ground_y = int(SCREEN_H * 0.60)
        houses = ((76, 82, 50), (365, 72, 43), (820, 104, 57))
        for index, (x, width, height) in enumerate(houses):
            base = ground_y + 17
            top = base - height
            flicker = 0.72 + 0.28 * (0.5 + 0.5 * math.sin(self.time * (7 + index) + index))
            for wx in (x + 11, x + width - 24):
                alpha = int(95 + 90 * flicker)
                pygame.draw.rect(self._village_fx, (255, 180, 90, alpha),
                                 (wx, top + 28, 10, 13))
                pygame.draw.circle(self._village_fx, (255, 226, 146, int(160 * flicker)),
                                   (wx + 3, top + 31), 2)

            chimney_x = x + width - 18
            for puff in range(3):
                age = (self.time * 0.55 + index * 0.33 + puff * 0.62) % 1.8
                smoke_x = int(chimney_x + math.sin(age * 3 + index) * 5)
                smoke_y = int(top - 3 - age * 26)
                radius = max(2, int(2 + age * 2))
                smoke_alpha = int(42 * (1 - age / 1.8))
                pygame.draw.circle(self._village_fx, (166, 174, 194, smoke_alpha),
                                   (smoke_x, smoke_y), radius)

        # Tinted streetlamp halos and wind-swaying branch tips.
        glow_alpha = int(18 + 14 * (0.5 + 0.5 * math.sin(self.time * 6)))
        for lamp_x in (int(SCREEN_W * 0.24), int(SCREEN_W * 0.76)):
            pygame.draw.circle(self._village_fx, (*tint, glow_alpha),
                           (lamp_x, int(SCREEN_H * 0.70)), 48)
        sway = math.sin(self.time * 0.8) * 6
        for tx, direction in ((48, -1), (SCREEN_W - 58, 1)):
            base_y = int(SCREEN_H * 0.62)
            pygame.draw.line(self._village_fx, (19, 18, 33, 180),
                         (tx, base_y - 122),
                         (int(tx + direction * (47 + sway)), base_y - 176), 7)
            pygame.draw.line(self._village_fx, (19, 18, 33, 175),
                         (tx + direction * 24, base_y - 151),
                         (int(tx + direction * (64 + sway)), base_y - 147), 4)

        # A tiny black cat crosses the moonlit sky; its tail curls in the breeze.
        cat_x = int((self.time * 38) % (SCREEN_W + 90)) - 45
        cat_y = 150 + int(math.sin(self.time * 1.4) * 4)
        pygame.draw.ellipse(self._village_fx, (12, 11, 25, 220), (cat_x, cat_y, 23, 10))
        pygame.draw.circle(self._village_fx, (12, 11, 25, 220), (cat_x + 21, cat_y + 2), 6)
        pygame.draw.polygon(self._village_fx, (12, 11, 25, 220), [
            (cat_x + 16, cat_y - 2), (cat_x + 17, cat_y - 9), (cat_x + 21, cat_y - 3),
            (cat_x + 22, cat_y - 3), (cat_x + 27, cat_y - 9), (cat_x + 27, cat_y),
        ])
        tail_points = [
            (cat_x, cat_y + 5), (cat_x - 6, cat_y + 2),
            (cat_x - 10, cat_y - int(4 + 4 * math.sin(self.time * 3))),
        ]
        pygame.draw.lines(self._village_fx, (12, 11, 25, 220), False, tail_points, 2)

        surface.blit(self._village_fx, (0, 0))
        for rune_x, rune_y, glyph, _, lifetime in self._runes:
            alpha = int(130 * min(1.0, lifetime / 0.4))
            image = self.font_sm.render(glyph, True, tint)
            image.set_alpha(alpha)
            surface.blit(image, image.get_rect(center=(int(rune_x), int(rune_y))))

    def _card_motion(self, index):
        delay = index * 0.16
        progress = max(0.0, min(1.0, (self._intro_time - delay) / 0.62))
        ease = 1 - (1 - progress) ** 3
        ease += 0.085 * math.sin(progress * math.pi * 3) * (1 - progress)
        direction = -1 if index % 2 == 0 else 1
        offset_x = int(direction * SCREEN_W * (1 - ease))
        entrance_scale = 0.88 + 0.12 * min(1.0, progress)
        offset_y = int(math.sin(progress * math.pi * 3) * (1 - progress) * 5)
        active = index == self._kb_idx
        focus = self.btns[index]._focus
        levitate = int(math.sin(self.time * 2.5 + index) * 3 * focus) if active else 0
        motion_scale = entrance_scale * (1 + 0.015 * focus)
        icon_bob = 0.0
        if index == 1:
            icon_bob = math.sin(self.time * 4.5) * 2.5 * focus
        visual_rect = self.btns[index].rect.copy()
        total_scale = (1 + focus * 0.035) * motion_scale
        visual_rect.size = (int(visual_rect.width * total_scale),
                        int(visual_rect.height * total_scale))
        visual_rect.center = (self.btns[index].rect.centerx + offset_x,
                          self.btns[index].rect.centery + offset_y + levitate)
        visual_rect.y -= int(focus * 5)
        return offset_x, offset_y + levitate, motion_scale, icon_bob, visual_rect

    def _draw_sheen(self, surface, rect):
        self._sheen_layer.fill((0, 0, 0, 0))
        phase = (self.time % 2.0) / 2.0
        sweep_x = int(-65 + phase * (rect.width + 130))
        pygame.draw.polygon(self._sheen_layer, (255, 255, 255, 34), [
            (sweep_x, 0), (sweep_x + 24, 0),
            (sweep_x - 6, self._sheen_layer.get_height()),
            (sweep_x - 30, self._sheen_layer.get_height()),
        ])
        old_clip = surface.get_clip()
        surface.set_clip(rect)
        surface.blit(self._sheen_layer, (rect.left, rect.top - 10))
        surface.set_clip(old_clip)

    def _draw_cards_and_effects(self, surface):
        for index, button in enumerate(self.btns):
            offset_x, offset_y, scale, icon_bob, visual_rect = self._card_motion(index)
            focus = button._focus
            orb_pulse = (0.3 + 0.7 * focus) if index == self._kb_idx else 0.18
            button.draw(surface, motion_scale=scale, offset_x=offset_x,
                    offset_y=offset_y, icon_bob=icon_bob,
                    orb_pulse=orb_pulse)
            if index == self._kb_idx and focus > 0.35:
                self._draw_sheen(surface, visual_rect)

        self._effect_layer.fill((0, 0, 0, 0))
        for x, y, age, duration, color in self._rings:
            progress = age / duration
            radius = int(8 + progress * 66)
            alpha = max(0, int(190 * (1 - progress)))
            pygame.draw.circle(self._effect_layer, (*color, alpha),
                           (int(x), int(y)), radius, 2)
        for x, y, _, _, life, glyph, color in self._particles:
            alpha = max(0, min(255, int(255 * min(1.0, life / 0.35))))
            if glyph:
                image = self.font_sm.render(glyph, True, color)
                image.set_alpha(alpha)
                self._effect_layer.blit(image, image.get_rect(center=(int(x), int(y))))
            else:
                pygame.draw.circle(self._effect_layer, (*color, alpha),
                                   (int(x), int(y)), 2)

        for points, age in self._lightning:
            alpha = int(235 * (1 - age / 0.18))
            pygame.draw.lines(self._effect_layer, (255, 102, 166, alpha), False, points, 2)
            pygame.draw.lines(self._effect_layer, (255, 220, 244, alpha), False, points, 1)
        surface.blit(self._effect_layer, (0, 0))

        if self._flash > 0:
            alpha = int(105 * min(1.0, self._flash / 0.12))
            self._flash_layer.fill((255, 223, 157, alpha))
            surface.blit(self._flash_layer, (0, 0))

    def _draw_ghost_companion(self, surface):
        reaction = max(0.0, 1.0 - self._selection_age / 0.9)
        x = SCREEN_W - 112 + int(math.sin(self.time * (1.7 if self._kb_idx != 2 else 3.2)) * 14)
        y = SCREEN_H - 164 + int(math.sin(self.time * (3.4 if self._kb_idx != 2 else 6.2)) * 9)
        angle = 0.0
        frame_rate = 60
        if self._kb_idx == 0:
            y -= int(abs(math.sin(self.time * 8)) * 8 * reaction)
            angle = math.sin(self.time * 9) * 30 * reaction
        elif self._kb_idx == 1:
            y -= int(abs(math.sin(self.time * 5)) * 5)
        else:
            x += int(math.sin(self.time * 32) * 3)
            angle = math.sin(self.time * 18) * 4
            frame_rate = 90

        self._ghost_layer.fill((0, 0, 0, 0))
        draw_ghost(self._ghost_layer, 14, 15, frame=int(self.time * frame_rate),
               speaking=self._kb_idx == 1, happy=self._kb_idx == 0)
        if self._kb_idx == 2:
            pygame.draw.ellipse(self._ghost_layer, (255, 255, 255),
                                (26, 34, 5, 7))
            pygame.draw.ellipse(self._ghost_layer, (255, 255, 255),
                                (40, 34, 5, 7))
            pygame.draw.circle(self._ghost_layer, (51, 42, 78), (29, 38), 2)
            pygame.draw.circle(self._ghost_layer, (51, 42, 78), (43, 38), 2)
            pygame.draw.circle(self._ghost_layer, (128, 218, 255), (52, 16), 3)
        ghost = pygame.transform.rotate(self._ghost_layer, angle)
        surface.blit(ghost, ghost.get_rect(center=(x, y)))

        if self._kb_idx == 1:
            orbit = self.time * 2.8
            rune_x = x + int(math.cos(orbit) * 28)
            rune_y = y - 10 + int(math.sin(orbit) * 15)
            pi = self.font_md.render("π", True, (255, 224, 120))
            surface.blit(pi, pi.get_rect(center=(rune_x, rune_y)))
        elif self._kb_idx == 0 and reaction > 0:
            sparkle_x = x + int(math.sin(self.time * 7) * 24)
            sparkle_y = y - 24 + int(math.cos(self.time * 8) * 12)
            pygame.draw.line(surface, (255, 234, 151), (sparkle_x - 4, sparkle_y),
                         (sparkle_x + 4, sparkle_y), 2)
            pygame.draw.line(surface, (255, 234, 151), (sparkle_x, sparkle_y - 4),
                         (sparkle_x, sparkle_y + 4), 2)
        elif self._kb_idx == 2 and reaction > 0:
            pygame.draw.lines(surface, (226, 118, 237), False,
                          [(x - 3, y - 39), (x + 1, y - 34),
                           (x - 2, y - 30), (x + 4, y - 26)], 2)

    def draw(self, surface):
        self._frame += 1
        _draw_spooky_backdrop(
            surface, frame=self._frame, show_vampire=False, show_ghost=False,
            road_detail=True,
        )
        _draw_startup_atmosphere(surface, self._frame, self.font_sm, self._web_overlay)
        self._draw_environment(surface)

        cx = SCREEN_W // 2
        header_y = int(SCREEN_H * 0.23) + int(math.sin(self.time * 1.8) * 3)
        draw_text(surface, "Choose your difficulty",
              cx, header_y, self.font_lg, (252, 224, 88), center=True, shadow=True)

        progress = min(1.0, self._description_age / 0.32)
        old_image = self._description_surfaces[self._description_from]
        new_image = self._description_surfaces[self._kb_idx]
        old_image.set_alpha(int(255 * (1 - progress)))
        new_image.set_alpha(int(255 * progress))
        surface.blit(old_image, old_image.get_rect(
            center=(cx - int(progress * 12), int(SCREEN_H * 0.30))))
        surface.blit(new_image, new_image.get_rect(
            center=(cx + int((1 - progress) * 12), int(SCREEN_H * 0.30))))

        self._draw_cards_and_effects(surface)
        self._draw_ghost_companion(surface)

        hint_alpha = int(172 + 70 * (0.5 + 0.5 * math.sin(self.time * 2.4)))
        hint = self.font_sm.render("UP/DOWN or mouse to choose  •  ENTER to confirm", True,
                               (213, 218, 237))
        hint.set_alpha(hint_alpha)
        surface.blit(hint, hint.get_rect(center=(cx, int(SCREEN_H * 0.88))))
        bob = int(math.sin(self.time * 4.2) * 3)
        for arrow_x, upward in ((cx - 184, True), (cx - 169, False)):
            arrow_y = int(SCREEN_H * 0.88) + bob
            if upward:
                points = [(arrow_x, arrow_y - 5), (arrow_x - 4, arrow_y + 1),
                          (arrow_x + 4, arrow_y + 1)]
            else:
                points = [(arrow_x, arrow_y + 5), (arrow_x - 4, arrow_y - 1),
                          (arrow_x + 4, arrow_y - 1)]
            pygame.draw.polygon(surface, (255, 204, 104), points)


# ── Game Over ─────────────────────────────────
class GameOverScreen:
    def __init__(self, score, font_sm, font_md, font_lg):
        self.score     = score
        cx             = SCREEN_W // 2
        self.btn_retry = Button("Try Again", cx, 380, 280, 60,
                                color=(66, 36, 98), hover_color=(96, 52, 138),
                                border_color=(142, 92, 190),
                                font=font_md, icon_type="pumpkin")
        self.btn_menu  = Button("Main Menu", cx, 458, 280, 60,
                                color=(46, 28, 66), hover_color=(125, 38, 48),
                                border_color=(225, 135, 42),
                                font=font_md, icon_type="skull")
        self.font_sm   = font_sm
        self.font_lg   = font_lg
        self._frame    = 0

    def handle_event(self, event):
        if self.btn_retry.is_clicked(event): return "retry"
        if self.btn_menu.is_clicked(event):  return "menu"
        return None

    def draw(self, surface):
        self._frame += 1
        _draw_spooky_backdrop(surface, frame=self._frame, show_vampire=True, show_ghost=True)
        cx = SCREEN_W // 2
        draw_text(surface, "GAME OVER",
                  cx, 175, self.font_lg, RED, center=True)
        draw_text(surface, f"Final Score:  {self.score}",
                  cx, 260, self.font_lg, YELLOW, center=True)
        draw_text(surface,
                  "The ghost got your candy... better luck next time!",
                  cx, 315, self.font_sm, GHOST_WHITE, center=True)
        self.btn_retry.draw(surface)
        self.btn_menu.draw(surface)


# ── Victory ───────────────────────────────────
class WinScreen:
    def __init__(self, score, font_sm, font_md, font_lg, levels_cleared=len(SUBJECTS)):
        self.score    = score
        self.levels_cleared = levels_cleared
        cx            = SCREEN_W // 2
        self.btn_menu = Button("Main Menu", cx, 476, 280, 60,
                               color=(66, 36, 98), hover_color=(96, 52, 138),
                               border_color=(252, 224, 88),
                               font=font_md, icon_type="pumpkin")
        self.font_sm  = font_sm
        self.font_md  = font_md
        self.font_lg  = font_lg
        self._frame   = 0
        colors = (YELLOW, ORANGE, PURPLE, GHOST_WHITE, (110, 230, 160))
        self._confetti = [
            [
                random.randrange(SCREEN_W),
                random.randrange(SCREEN_H),
                random.uniform(1.8, 4.2),
                random.randint(4, 8),
                random.choice(colors),
                random.random() * math.tau,
            ]
            for _ in range(72)
        ]

    def handle_event(self, event):
        if self.btn_menu.is_clicked(event): return "menu"
        return None

    def draw(self, surface):
        self._frame += 1
        _draw_spooky_backdrop(surface, frame=self._frame, show_vampire=True, show_ghost=True)
        for i, piece in enumerate(self._confetti):
            piece[0] += math.sin(self._frame * 0.08 + piece[5]) * 0.8
            piece[1] += piece[2]
            if piece[1] > SCREEN_H:
                piece[0] = random.randrange(SCREEN_W)
                piece[1] = -piece[3]
            x, y, size = int(piece[0]), int(piece[1]), piece[3]
            if i % 3:
                pygame.draw.rect(surface, piece[4], (x, y, size, max(2, size // 2)),
                                 border_radius=2)
            else:
                pygame.draw.circle(surface, piece[4], (x, y), max(2, size // 2))

        cx = SCREEN_W // 2
        panel = pygame.Rect(128, 48, 768, 374)
        pulse = (math.sin(self._frame * 0.045) + 1) / 2
        glow = pygame.Surface((panel.width + 28, panel.height + 28), pygame.SRCALPHA)
        for inset, alpha in ((14, 10 + int(pulse * 10)), (8, 15 + int(pulse * 12))):
            pygame.draw.rect(
                glow, (255, 202, 91, alpha),
                (14 - inset, 14 - inset, panel.width + inset * 2, panel.height + inset * 2),
                3, border_radius=26,
            )
        surface.blit(glow, (panel.x - 14, panel.y - 14))

        panel_surface = pygame.Surface(panel.size, pygame.SRCALPHA)
        pygame.draw.rect(panel_surface, (17, 16, 39, 236), panel_surface.get_rect(), border_radius=22)
        pygame.draw.rect(panel_surface, (111, 73, 123, 245), panel_surface.get_rect(), 2, border_radius=22)
        pygame.draw.rect(
            panel_surface, (245, 196, 89, 205),
            panel_surface.get_rect().inflate(-10, -10), 1, border_radius=18,
        )
        surface.blit(panel_surface, panel.topleft)

        badge = pygame.Rect(cx - 118, 65, 236, 27)
        pygame.draw.rect(surface, (74, 47, 94), badge, border_radius=13)
        pygame.draw.rect(surface, (246, 196, 88), badge, 1, border_radius=13)
        draw_text(surface, "ADVENTURE COMPLETE", badge.centerx, badge.centery,
                  self.font_sm, (255, 225, 148), center=True)

        title_y = 126
        draw_text(surface, "YOU WIN!", cx + 3, title_y + 4, self.font_lg,
                  (86, 47, 68), center=True)
        draw_text(surface, "YOU WIN!", cx, title_y, self.font_lg,
                  (255, 220, 105), center=True)
        draw_text(surface, "THE CURSE IS BROKEN", cx, 169, self.font_sm,
                  GHOST_WHITE, center=True)
        pygame.draw.line(surface, (119, 88, 125), (222, 194), (802, 194), 1)

        medal_x, medal_y = 322, 294
        medal_glow = pygame.Surface((190, 190), pygame.SRCALPHA)
        pygame.draw.circle(
            medal_glow, (255, 198, 76, 22 + int(pulse * 24)),
            (95, 95), 82, 9,
        )
        surface.blit(medal_glow, (medal_x - 95, medal_y - 95))
        pygame.draw.circle(surface, (38, 29, 66), (medal_x, medal_y), 70)
        pygame.draw.circle(surface, (255, 211, 104), (medal_x, medal_y), 70, 3)
        pygame.draw.circle(surface, (133, 87, 130), (medal_x, medal_y), 61, 2)

        for side in (-1, 1):
            leaf_color = (116, 196, 139)
            for index in range(4):
                leaf_y = medal_y + 31 - index * 13
                leaf_x = medal_x + side * (43 - index * 4)
                leaf = pygame.Rect(leaf_x - 4, leaf_y - 7, 9, 15)
                pygame.draw.ellipse(surface, leaf_color, leaf)

        gold = (255, 210, 102)
        pygame.draw.polygon(surface, gold, [
            (medal_x - 31, medal_y - 29), (medal_x - 49, medal_y - 35),
            (medal_x - 48, medal_y - 9), (medal_x - 29, medal_y - 1),
        ])
        pygame.draw.polygon(surface, gold, [
            (medal_x + 31, medal_y - 29), (medal_x + 49, medal_y - 35),
            (medal_x + 48, medal_y - 9), (medal_x + 29, medal_y - 1),
        ])
        pygame.draw.polygon(surface, (255, 222, 130), [
            (medal_x - 29, medal_y - 34), (medal_x + 29, medal_y - 34),
            (medal_x + 22, medal_y - 4), (medal_x + 10, medal_y + 9),
            (medal_x - 10, medal_y + 9), (medal_x - 22, medal_y - 4),
        ])
        pygame.draw.polygon(surface, (209, 137, 54), [
            (medal_x - 17, medal_y + 10), (medal_x + 17, medal_y + 10),
            (medal_x + 12, medal_y + 23), (medal_x - 12, medal_y + 23),
        ])
        pygame.draw.rect(surface, gold, (medal_x - 5, medal_y + 21, 10, 14), border_radius=2)
        pygame.draw.rect(surface, (255, 222, 130), (medal_x - 20, medal_y + 34, 40, 8), border_radius=3)
        pygame.draw.rect(surface, (209, 137, 54), (medal_x - 27, medal_y + 43, 54, 8), border_radius=3)
        candy_y = medal_y - 14
        pygame.draw.polygon(surface, (230, 93, 93), [
            (medal_x - 17, candy_y - 7), (medal_x - 28, candy_y - 12),
            (medal_x - 25, candy_y), (medal_x - 28, candy_y + 12),
            (medal_x - 17, candy_y + 7),
        ])
        pygame.draw.polygon(surface, (230, 93, 93), [
            (medal_x + 17, candy_y - 7), (medal_x + 28, candy_y - 12),
            (medal_x + 25, candy_y), (medal_x + 28, candy_y + 12),
            (medal_x + 17, candy_y + 7),
        ])
        pygame.draw.circle(surface, (255, 116, 120), (medal_x, candy_y), 18)
        pygame.draw.line(surface, (255, 226, 190),
                         (medal_x - 5, candy_y - 13), (medal_x + 5, candy_y + 13), 3)

        star_points = []
        for point in range(10):
            angle = -math.pi / 2 + point * math.pi / 5
            radius = 15 if point % 2 == 0 else 7
            star_points.append((
                medal_x + math.cos(angle) * radius,
                medal_y - 52 + math.sin(angle) * radius,
            ))
        pygame.draw.polygon(surface, (255, 232, 153), star_points)

        stats_x = 630
        draw_text(surface, "HAUNTED HOUSES CLEARED", stats_x, 228,
                  self.font_sm, (196, 183, 219), center=True)
        draw_text(surface, f"{self.levels_cleared} / {len(SUBJECTS)}",
                  stats_x, 263, self.font_lg, (255, 220, 105), center=True)
        pygame.draw.line(surface, (119, 88, 125), (492, 291), (768, 291), 1)
        draw_text(surface, "FINAL SCORE", stats_x, 318,
                  self.font_sm, (196, 183, 219), center=True)
        draw_text(surface, f"{self.score:,}", stats_x, 350,
                  self.font_md, (255, 180, 95), center=True)

        draw_text(surface, "Specto's candy stash is yours!", cx, 394,
                  self.font_sm, GHOST_WHITE, center=True)
        self.btn_menu.draw(surface)