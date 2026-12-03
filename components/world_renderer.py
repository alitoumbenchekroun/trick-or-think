# ─────────────────────────────────────────────
#  world_renderer.py  –  upgraded themed worlds & sub-houses
# ─────────────────────────────────────────────
import pygame
import math
from .settings import *
from .renderer import (
    draw_text, draw_candy_scoreboard, difficulty_potion_colors,
    draw_dropdown_indicator,
)
from .font_manager import get_font

_READY          = False
_F_COURIER_14_B = None
_F_COURIER_13   = None
_F_COURIER_12_B = None
_F_COURIER_11_B = None
_F_COURIER_10   = None
_F_COURIER_9    = None
_F_COURIER_15_B = None
_F_COURIER_32_B = None
_F_ARIAL_9_B    = None
_F_ARIAL_14_B   = None
_F_SIGN_14      = None

_STATIC_WORLD_BG = {}
_SUBHOUSE_CACHE  = {}
_SUB_HOUSE_SCALE = 1.08
_MATRIX_GLYPHS   = {}
_BIT_GLYPHS      = {}
_GATE_LABELS     = {}
_SCANLINES       = None


def _init_world_caches():
    global _READY, _F_COURIER_14_B, _F_COURIER_13, _F_COURIER_12_B
    global _F_COURIER_11_B, _F_COURIER_10, _F_COURIER_9, _F_COURIER_15_B
    global _F_COURIER_32_B, _F_ARIAL_9_B, _F_ARIAL_14_B
    global _F_SIGN_14, _SCANLINES
    if _READY:
        return
    pygame.font.init()
    _F_COURIER_14_B = pygame.font.SysFont("Courier New", 14, bold=True)
    _F_COURIER_13   = pygame.font.SysFont("Courier New", 13)
    _F_COURIER_12_B = pygame.font.SysFont("Courier New", 12, bold=True)
    _F_COURIER_11_B = pygame.font.SysFont("Courier New", 11, bold=True)
    _F_COURIER_10   = pygame.font.SysFont("Courier New", 10)
    _F_COURIER_9    = pygame.font.SysFont("Courier New", 9)
    _F_COURIER_15_B = pygame.font.SysFont("Courier New", 15, bold=True)
    _F_COURIER_32_B = pygame.font.SysFont("Courier New", 32, bold=True)
    _F_ARIAL_9_B    = pygame.font.SysFont("Arial", 9, bold=True)
    _F_ARIAL_14_B   = pygame.font.SysFont("Arial", 14, bold=True)
    _F_SIGN_14      = get_font(14, bold=True)

    for ch in "01234+-*:=xy":
        for phase in range(15):
            col = (155, 255, 175) if phase == 0 else (0, max(50, 220 - phase * 11), 45)
            img = _F_COURIER_14_B.render(ch, True, col).convert_alpha()
            img.set_alpha(230 if phase == 0 else max(35, 185 - phase * 10))
            _MATRIX_GLYPHS[(ch, phase)] = img

    for bit in ("0", "1"):
        for phase in range(20):
            col = (160, 255, 220) if phase == 0 else (0, max(45, 175 - phase * 6), max(40, 125 - phase * 4))
            img = _F_COURIER_15_B.render(bit, True, col).convert_alpha()
            img.set_alpha(220 if phase == 0 else max(40, 180 - phase * 7))
            _BIT_GLYPHS[(bit, phase)] = img

    for lbl in ("AND", "OR", "NOT"):
        _GATE_LABELS[lbl] = _F_ARIAL_9_B.render(lbl, True, (110, 255, 145))

    _SCANLINES = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
    for y in range(0, SCREEN_H, 4):
        pygame.draw.line(_SCANLINES, (0, 0, 0, 34), (0, y), (SCREEN_W, y), 1)

    _READY = True

def draw_world_background(surface: pygame.Surface, theme: str, frame: int = 0):
    _init_world_caches()
    _THEME_MAP = {
        "matrix":     _draw_matrix_world,
        "blueprint":  _draw_blueprint_world,
        "circuit":    _draw_circuit_world,
        "casino":     _draw_casino_world,
        "terminal":   _draw_terminal_world,
        "bitworld":   _draw_bitworld,
        "sequences":  _draw_sequences_world,
        "arithmetic": _draw_arithmetic_world,
        "functions":  _draw_functions_world,
        "calculus":   _draw_calculus_world,
        "linear_algebra": _draw_linear_algebra_world,
    }
    fn = _THEME_MAP.get(theme)
    if fn:
        fn(surface, frame)
    else:
        surface.fill((20, 20, 40))

# ── 1. Matrix / Algebra World ──────────────
def _draw_matrix_world(surface: pygame.Surface, frame: int):
    if "matrix" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((5, 4, 16))

        # Spooky moon & mist behind the algebraic grid
        moon = pygame.Surface((130, 130), pygame.SRCALPHA)
        pygame.draw.circle(moon, (60, 220, 110, 22), (65, 65), 60)
        pygame.draw.circle(moon, (150, 255, 180, 45), (65, 65), 34)
        pygame.draw.circle(moon, (205, 255, 220, 175), (65, 65), 22)
        bg.blit(moon, (SCREEN_W // 2 - 65, 78))

        grid_y = int(SCREEN_H * 0.64)
        glow = pygame.Surface((SCREEN_W, 140), pygame.SRCALPHA)
        for y in range(140):
            a = int((y / 140) * 52)
            pygame.draw.line(glow, (0, 200, 75, a), (0, y), (SCREEN_W, y))
        bg.blit(glow, (0, grid_y - 140))

        pygame.draw.rect(bg, (4, 24, 11), (0, grid_y, SCREEN_W, SCREEN_H - grid_y))
        pygame.draw.line(bg, (30, 235, 105), (0, grid_y), (SCREEN_W, grid_y), 2)

        vanish_x = SCREEN_W // 2
        for gx in range(-SCREEN_W, SCREEN_W * 2, 72):
            pygame.draw.line(bg, (0, 95, 36), (vanish_x + (gx - vanish_x) // 3, grid_y), (gx, SCREEN_H), 1)
        for row_i, gy in enumerate([grid_y + 16, grid_y + 38, grid_y + 68, grid_y + 108, grid_y + 160, grid_y + 220]):
            if gy < SCREEN_H:
                pygame.draw.line(bg, (0, 75 + row_i * 14, 30), (0, gy), (SCREEN_W, gy), 1)

        _STATIC_WORLD_BG["matrix"] = bg

    surface.blit(_STATIC_WORLD_BG["matrix"], (0, 0))

    col_w = 36
    chars = "01234+-*:=xy"
    n_chars = len(chars)
    rows = int(SCREEN_H * 0.64) // 20
    f4 = frame // 4
    for col in range(SCREEN_W // col_w + 1):
        x = col * col_w + 8
        base = col * 11 + (frame // 2)
        for row in range(rows):
            phase = (base - row) % 48
            if phase < 15:
                char = chars[(col * 3 + row + f4) % n_chars]
                surface.blit(_MATRIX_GLYPHS[(char, phase)], (x, 42 + row * 20))

    # Drifting algebraic formulas in the upper chamber
    formulas = [
        ("y = mx + b", 230, 118, 0.0),
        ("x² - 4 = 0", 675, 122, 1.7),
        ("det(A) != 0", 360, 215, 2.9),
        ("f(x) = a*xⁿ", 620, 212, 4.1),
    ]
    for eq, fx, fy, ph in formulas:
        dy = int(math.sin(frame * 0.04 + ph) * 5)
        pill = pygame.Surface((118, 22), pygame.SRCALPHA)
        pygame.draw.rect(pill, (0, 28, 12, 165), (0, 0, 118, 22), border_radius=6)
        pygame.draw.rect(pill, (0, 185, 75, 110), (0, 0, 118, 22), 1, border_radius=6)
        txt = _F_COURIER_11_B.render(eq, True, (125, 255, 155))
        pill.blit(txt, (59 - txt.get_width() // 2, 4))
        surface.blit(pill, (fx - 59, fy + dy))

    _draw_matrix_bracket(surface, 85, 165, frame)
    _draw_matrix_bracket(surface, SCREEN_W - 85, 165, frame + 30)


def _draw_matrix_bracket(surface, cx, cy, frame):
    symbols = ["+", "-", "*", "1", "0", "x", "y", "2", "n"]
    panel = pygame.Surface((96, 74), pygame.SRCALPHA)
    pygame.draw.rect(panel, (0, 25, 10, 150), (0, 0, 96, 74), border_radius=6)
    surface.blit(panel, (cx - 48, cy - 37))

    bracket_col = (20, 220, 85)
    for sx_dir in (-1, 1):
        bx = cx + sx_dir * 38
        pygame.draw.line(surface, bracket_col, (bx, cy - 28), (bx, cy + 28), 2)
        pygame.draw.line(surface, bracket_col, (bx, cy - 28), (bx - sx_dir * 10, cy - 28), 2)
        pygame.draw.line(surface, bracket_col, (bx, cy + 28), (bx - sx_dir * 10, cy + 28), 2)

    f20 = frame // 20
    for row in range(3):
        for col in range(3):
            idx = (row * 3 + col + f20) % 9
            img = _F_COURIER_13.render(symbols[idx], True, (95, 250, 130))
            surface.blit(img, (cx - 24 + col * 22, cy - 22 + row * 17))


# ── 2. Blueprint / Geometry World ──────────
def _draw_blueprint_world(surface: pygame.Surface, frame: int):
    if "blueprint" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((8, 25, 66))
        for gx in range(0, SCREEN_W, 40):
            col = (58, 112, 218) if gx % 200 == 0 else (25, 60, 140)
            pygame.draw.line(bg, col, (gx, 0), (gx, SCREEN_H), 2 if gx % 200 == 0 else 1)
        for gy in range(0, SCREEN_H, 40):
            col = (58, 112, 218) if gy % 200 == 0 else (25, 60, 140)
            pygame.draw.line(bg, col, (0, gy), (SCREEN_W, gy), 2 if gy % 200 == 0 else 1)

        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (11, 35, 88), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (125, 190, 255), (0, ground_y), (SCREEN_W, ground_y), 2)
        for gx in range(0, SCREEN_W, 40):
            pygame.draw.line(bg, (28, 70, 160), (gx, ground_y), (gx, SCREEN_H), 1)
        for gy in range(ground_y, SCREEN_H, 20):
            pygame.draw.line(bg, (28, 70, 160), (0, gy), (SCREEN_W, gy), 1)

        # Drafting title block + axis crosshairs
        pygame.draw.rect(bg, (14, 42, 102), (16, 48, 186, 52), border_radius=4)
        pygame.draw.rect(bg, (110, 175, 255), (16, 48, 186, 52), 1, border_radius=4)
        bg.blit(_F_COURIER_10.render("SCALE 1:1  //  GEO-02", True, (150, 205, 255)), (24, 57))
        bg.blit(_F_COURIER_9.render("ANGLES: 90° / 180° / PI*r^2", True, (110, 170, 240)), (24, 77))

        pygame.draw.line(bg, (55, 115, 215), (SCREEN_W // 2, 95), (SCREEN_W // 2, ground_y - 10), 1)
        pygame.draw.line(bg, (55, 115, 215), (220, 215), (SCREEN_W - 220, 215), 1)
        _STATIC_WORLD_BG["blueprint"] = bg

    surface.blit(_STATIC_WORLD_BG["blueprint"], (0, 0))

    bob = int(math.sin(frame * 0.03) * 6)
    cx1, cy1 = 150, 210 + bob
    pygame.draw.circle(surface, (115, 190, 255), (cx1, cy1), 58, 2)
    pygame.draw.circle(surface, (65, 130, 225), (cx1, cy1), 40, 1)
    pygame.draw.line(surface, (95, 165, 255), (cx1, cy1 - 66), (cx1, cy1 + 66), 1)
    pygame.draw.line(surface, (95, 165, 255), (cx1 - 66, cy1), (cx1 + 66, cy1), 1)
    rad_ang = -frame * 0.025
    pygame.draw.line(surface, (190, 230, 255), (cx1, cy1),
                     (cx1 + int(58 * math.cos(rad_ang)), cy1 + int(58 * math.sin(rad_ang))), 2)

    pts = [(850, 170 - bob), (790, 265 - bob), (910, 265 - bob)]
    pygame.draw.polygon(surface, (115, 190, 255), pts, 2)
    pygame.draw.rect(surface, (145, 210, 255), (790, 253 - bob, 12, 12), 1)
    surface.blit(_F_COURIER_10.render("a^2+b^2=c^2", True, (150, 210, 255)), (814, 148 - bob))



# ── 3. Circuit / Logic World ───────────────
def _draw_circuit_world(surface: pygame.Surface, frame: int):
    if "circuit" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((6, 19, 12))
        traces = [
            (0, 95, 300, 95), (300, 95, 300, 215), (300, 215, 600, 215),
            (600, 215, 600, 95), (600, 95, 1024, 95),
            (0, 360, 200, 360), (200, 360, 200, 280), (200, 280, 500, 280),
            (500, 280, 500, 380), (500, 380, 1024, 380),
            (100, 40, 100, 360), (720, 40, 720, 380), (880, 95, 880, 380),
        ]
        for x1, y1, x2, y2 in traces:
            pygame.draw.line(bg, (0, 110, 48), (x1, y1), (x2, y2), 2)

        for px, py in [(300, 95), (300, 215), (600, 215), (600, 95),
                       (200, 360), (200, 280), (500, 280), (500, 380),
                       (100, 280), (720, 280), (880, 280)]:
            pygame.draw.circle(bg, (0, 220, 90), (px, py), 5)
            pygame.draw.circle(bg, (0, 85, 35), (px, py), 5, 1)

        _draw_and_gate(bg, 420, 95)
        _draw_or_gate(bg, 420, 215)
        _draw_not_gate(bg, 720, 95)

        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (6, 28, 16), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (25, 215, 95), (0, ground_y), (SCREEN_W, ground_y), 2)
        for gx in range(24, SCREEN_W, 64):
            pygame.draw.rect(bg, (0, 95, 38), (gx, ground_y + 10, 24, 10), border_radius=2)
            pygame.draw.circle(bg, (40, 220, 105), (gx + 12, ground_y + 15), 2)
        _STATIC_WORLD_BG["circuit"] = bg

    surface.blit(_STATIC_WORLD_BG["circuit"], (0, 0))

    # Multi-trace animated signal pulses
    p1_x = (frame * 5) % SCREEN_W
    pygame.draw.circle(surface, (130, 255, 150), (p1_x, 95), 5)
    pygame.draw.circle(surface, (235, 255, 235), (p1_x, 95), 2)

    p2_x = SCREEN_W - ((frame * 4) % SCREEN_W)
    pygame.draw.circle(surface, (90, 245, 185), (p2_x, 360), 4)

    p3_y = 60 + ((frame * 3) % 280)
    pygame.draw.circle(surface, (170, 255, 120), (720, p3_y), 4)



def _draw_and_gate(surface, cx, cy):
    col = (20, 215, 85)
    pygame.draw.rect(surface, (8, 34, 18), (cx - 22, cy - 14, 38, 28), border_radius=4)
    pygame.draw.line(surface, col, (cx - 20, cy - 12), (cx - 20, cy + 12), 2)
    pygame.draw.line(surface, col, (cx - 20, cy - 12), (cx + 2, cy - 12), 2)
    pygame.draw.line(surface, col, (cx - 20, cy + 12), (cx + 2, cy + 12), 2)
    pygame.draw.arc(surface, col, (cx - 8, cy - 12, 24, 24), -math.pi / 2, math.pi / 2, 2)
    surface.blit(_GATE_LABELS["AND"], (cx - 15, cy - 7))


def _draw_or_gate(surface, cx, cy):
    col = (20, 215, 85)
    pygame.draw.rect(surface, (8, 34, 18), (cx - 24, cy - 14, 40, 28), border_radius=4)
    pts = [(cx - 20, cy - 12), (cx + 14, cy), (cx - 20, cy + 12)]
    pygame.draw.polygon(surface, col, pts, 2)
    pygame.draw.arc(surface, col, (cx - 32, cy - 12, 24, 24), -math.pi / 2, math.pi / 2, 2)
    surface.blit(_GATE_LABELS["OR"], (cx - 11, cy - 7))


def _draw_not_gate(surface, cx, cy):
    col = (20, 215, 85)
    pygame.draw.rect(surface, (8, 34, 18), (cx - 18, cy - 13, 34, 26), border_radius=4)
    pts = [(cx - 14, cy - 10), (cx + 8, cy), (cx - 14, cy + 10)]
    pygame.draw.polygon(surface, col, pts, 2)
    pygame.draw.circle(surface, col, (cx + 11, cy), 3, 2)
    surface.blit(_GATE_LABELS["NOT"], (cx - 13, cy - 7))


# ── 4. Casino / Probability World ──────────
def _draw_casino_world(surface: pygame.Surface, frame: int):
    if "casino" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((26, 8, 18))

        lattice_col = (44, 15, 28)
        step = 64
        for x in range(-SCREEN_H, SCREEN_W + SCREEN_H, step):
            pygame.draw.line(bg, lattice_col, (x, 36), (x + SCREEN_H, SCREEN_H), 1)
            pygame.draw.line(bg, lattice_col, (x, 36), (x - SCREEN_H, SCREEN_H), 1)

        spot = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        for sx in (210, SCREEN_W // 2, SCREEN_W - 210):
            pygame.draw.polygon(
                spot, (255, 200, 95, 20),
                [(sx - 24, 36), (sx + 24, 36), (sx + 175, int(SCREEN_H * 0.66)), (sx - 175, int(SCREEN_H * 0.66))]
            )
        bg.blit(spot, (0, 0))

        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (38, 14, 24), (0, ground_y - 46, SCREEN_W, 46))
        pygame.draw.line(bg, (175, 132, 48), (0, ground_y - 46), (SCREEN_W, ground_y - 46), 2)

        bx, by, bw, bh = SCREEN_W // 2 - 145, 96, 290, 132
        pygame.draw.rect(bg, (16, 24, 22), (bx, by, bw, bh), border_radius=10)
        pygame.draw.rect(bg, (215, 175, 62), (bx, by, bw, bh), 2, border_radius=10)
        pygame.draw.rect(bg, (95, 75, 28), (bx + 4, by + 4, bw - 8, bh - 8), 1, border_radius=7)

        axis_y = by + bh - 26
        axis_x = bx + bw // 2
        pygame.draw.line(bg, (80, 130, 110), (bx + 20, axis_y), (bx + bw - 20, axis_y), 1)
        pygame.draw.line(bg, (80, 130, 110), (axis_x, by + 24), (axis_x, axis_y), 1)

        curve_pts = []
        for px in range(bx + 24, bx + bw - 24, 3):
            z = (px - axis_x) / 42.0
            bell_h = math.exp(-0.5 * z * z) * 68
            curve_pts.append((px, int(axis_y - bell_h)))

        sigma_pts = [(axis_x - 42, axis_y)] + [p for p in curve_pts if axis_x - 42 <= p[0] <= axis_x + 42] + [(axis_x + 42, axis_y)]
        if len(sigma_pts) > 2:
            shade = pygame.Surface((bw, bh), pygame.SRCALPHA)
            local_pts = [(p[0] - bx, p[1] - by) for p in sigma_pts]
            pygame.draw.polygon(shade, (255, 200, 60, 58), local_pts)
            bg.blit(shade, (bx, by))

        if len(curve_pts) > 1:
            pygame.draw.lines(bg, (255, 215, 75), False, curve_pts, 2)

        lbl_bell = _F_COURIER_10.render("P(X) ~ N(mu, sigma^2)   |   Sum = 7", True, (220, 235, 210))
        bg.blit(lbl_bell, (bx + bw // 2 - lbl_bell.get_width() // 2, by + 10))
        lbl_mu = _F_COURIER_9.render("-2s      -1s       mu      +1s      +2s", True, (140, 185, 165))
        bg.blit(lbl_mu, (bx + bw // 2 - lbl_mu.get_width() // 2, axis_y + 5))

        _draw_3d_die(bg, 825, 155, 44, pips=6)
        _draw_3d_die(bg, 885, 182, 44, pips=1)
        _draw_chip_stack(bg, 775, 205, 5, (195, 38, 48))
        _draw_chip_stack(bg, 932, 208, 4, (35, 38, 52))
        _draw_chip_stack(bg, 954, 212, 3, (215, 165, 35))

        pygame.draw.rect(bg, (68, 32, 20), (0, ground_y - 6, SCREEN_W, 12))
        pygame.draw.line(bg, (225, 180, 65), (0, ground_y - 6), (SCREEN_W, ground_y - 6), 2)
        pygame.draw.rect(bg, (10, 58, 32), (0, ground_y + 6, SCREEN_W, SCREEN_H - ground_y - 6))

        vanish_x = SCREEN_W // 2
        for gx in range(-200, SCREEN_W + 201, 128):
            pygame.draw.line(bg, (14, 72, 40), (vanish_x + (gx - vanish_x) // 2, ground_y + 6), (gx, SCREEN_H), 1)
        pygame.draw.line(bg, (180, 145, 50), (40, ground_y + 24), (SCREEN_W - 40, ground_y + 24), 1)
        _draw_card_suits_row(bg, ground_y + 122)

        _STATIC_WORLD_BG["casino"] = bg

    surface.blit(_STATIC_WORLD_BG["casino"], (0, 0))

    t = frame * 0.08
    for i in range(18, SCREEN_W - 10, 36):
        glow_on = math.sin(t + i * 0.08) > 0
        bulb_col = (255, 225, 110) if glow_on else (120, 75, 25)
        pygame.draw.circle(surface, bulb_col, (i, 41), 3)

    _draw_roulette(surface, 135, 182, frame)
    _draw_spinning_coin(surface, 695, 162, frame)


def _draw_roulette(surface, cx, cy, frame):
    r = 56
    pygame.draw.circle(surface, (58, 26, 18), (cx, cy), r + 6)
    pygame.draw.circle(surface, (215, 175, 55), (cx, cy), r + 6, 2)
    pygame.draw.circle(surface, (18, 18, 22), (cx, cy), r)

    for i in range(18):
        angle = math.radians(i * 20 + frame * 1.1)
        if i == 0:
            col = (20, 155, 65)
        elif i % 2 == 0:
            col = (195, 35, 42)
        else:
            col = (22, 22, 28)
        pts = [
            (cx, cy),
            (cx + int((r - 6) * math.cos(angle)), cy + int((r - 6) * math.sin(angle))),
            (cx + int((r - 6) * math.cos(angle + math.radians(20))),
             cy + int((r - 6) * math.sin(angle + math.radians(20)))),
        ]
        pygame.draw.polygon(surface, col, pts)

    pygame.draw.circle(surface, (215, 175, 55), (cx, cy), r - 6, 1)
    pygame.draw.circle(surface, (35, 25, 20), (cx, cy), 18)
    pygame.draw.circle(surface, (225, 185, 60), (cx, cy), 18, 2)
    for k in range(4):
        sa = math.radians(k * 90 + frame * 1.1)
        pygame.draw.line(surface, (235, 200, 80),
                         (cx - int(10 * math.cos(sa)), cy - int(10 * math.sin(sa))),
                         (cx + int(10 * math.cos(sa)), cy + int(10 * math.sin(sa))), 2)

    ball_angle = -frame * 0.065
    bx = cx + int((r - 3) * math.cos(ball_angle))
    by = cy + int((r - 3) * math.sin(ball_angle))
    pygame.draw.circle(surface, (250, 250, 255), (bx, by), 4)


def _draw_3d_die(surface, cx, cy, size=44, pips=6):
    half = size // 2
    depth = 8
    top_pts = [
        (cx - half, cy - half),
        (cx - half + depth, cy - half - depth),
        (cx + half + depth, cy - half - depth),
        (cx + half, cy - half),
    ]
    right_pts = [
        (cx + half, cy - half),
        (cx + half + depth, cy - half - depth),
        (cx + half + depth, cy + half - depth),
        (cx + half, cy + half),
    ]
    pygame.draw.polygon(surface, (220, 218, 212), top_pts)
    pygame.draw.polygon(surface, (185, 182, 175), right_pts)

    front = pygame.Rect(cx - half, cy - half, size, size)
    pygame.draw.rect(surface, (248, 246, 240), front, border_radius=5)
    pygame.draw.rect(surface, (140, 135, 125), front, 1, border_radius=5)

    off = size // 4
    if pips == 1:
        pygame.draw.circle(surface, (200, 35, 40), (cx, cy), 5)
    else:
        for dx in (-off, off):
            for dy in (-off, 0, off):
                pygame.draw.circle(surface, (25, 25, 32), (cx + dx, cy + dy), 3)


def _draw_chip_stack(surface, cx, base_y, count, color):
    for i in range(count):
        cy = base_y - i * 6
        pygame.draw.ellipse(surface, color, (cx - 14, cy - 5, 28, 10))
        pygame.draw.ellipse(surface, (245, 235, 210), (cx - 14, cy - 5, 28, 10), 1)
        pygame.draw.line(surface, (245, 235, 210), (cx - 6, cy - 4), (cx - 6, cy + 4), 1)
        pygame.draw.line(surface, (245, 235, 210), (cx + 6, cy - 4), (cx + 6, cy + 4), 1)


def _draw_spinning_coin(surface, cx, cy, frame):
    bob = int(math.sin(frame * 0.05) * 5)
    w = max(4, int(abs(math.cos(frame * 0.06)) * 28))
    rect = pygame.Rect(cx - w // 2, cy - 14 + bob, w, 28)
    pygame.draw.ellipse(surface, (245, 195, 45), rect)
    pygame.draw.ellipse(surface, (255, 235, 130), rect, 2)


def _draw_card_suits_row(surface, y):
    col = (16, 82, 46)
    positions = [160, 390, 634, 864]
    cx = positions[0]
    pygame.draw.polygon(surface, col, [(cx, y - 12), (cx + 10, y), (cx, y + 12), (cx - 10, y)])
    cx = positions[1]
    pygame.draw.circle(surface, col, (cx, y - 5), 5)
    pygame.draw.circle(surface, col, (cx - 5, y + 2), 5)
    pygame.draw.circle(surface, col, (cx + 5, y + 2), 5)
    pygame.draw.polygon(surface, col, [(cx, y + 1), (cx - 4, y + 11), (cx + 4, y + 11)])
    cx = positions[2]
    pygame.draw.circle(surface, col, (cx - 4, y - 3), 5)
    pygame.draw.circle(surface, col, (cx + 4, y - 3), 5)
    pygame.draw.polygon(surface, col, [(cx - 9, y - 1), (cx + 9, y - 1), (cx, y + 10)])
    cx = positions[3]
    pygame.draw.circle(surface, col, (cx - 4, y + 2), 5)
    pygame.draw.circle(surface, col, (cx + 4, y + 2), 5)
    pygame.draw.polygon(surface, col, [(cx - 9, y + 1), (cx + 9, y + 1), (cx, y - 10)])
    pygame.draw.polygon(surface, col, [(cx, y + 2), (cx - 4, y + 11), (cx + 4, y + 11)])


# ── 5. Terminal / Python World ──────────────
def _draw_terminal_world(surface: pygame.Surface, frame: int):
    win_x, win_y, win_w, win_h = 60, 82, SCREEN_W - 120, int(SCREEN_H * 0.44)

    if "terminal" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((10, 10, 18))
        pygame.draw.rect(bg, (18, 20, 30), (win_x, win_y, win_w, win_h), border_radius=8)
        pygame.draw.rect(bg, (85, 155, 95), (win_x, win_y, win_w, win_h), 2, border_radius=8)
        pygame.draw.rect(bg, (34, 38, 56), (win_x, win_y, win_w, 24), border_top_left_radius=8, border_top_right_radius=8)
        for i, col in enumerate([(220, 75, 75), (225, 175, 70), (75, 200, 85)]):
            pygame.draw.circle(bg, col, (win_x + 14 + i * 18, win_y + 12), 5)
        title_bar = _F_COURIER_10.render("haunt_shell.py — 80x24", True, (150, 175, 165))
        bg.blit(title_bar, (win_x + win_w // 2 - title_bar.get_width() // 2, win_y + 7))

        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (13, 15, 24), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (95, 215, 105), (0, ground_y), (SCREEN_W, ground_y), 2)
        img_01 = _F_COURIER_10.render("01", True, (32, 42, 62))
        for gx in range(0, SCREEN_W, 60):
            bg.blit(img_01, (gx, ground_y + 6))
        _STATIC_WORLD_BG["terminal"] = bg

    surface.blit(_STATIC_WORLD_BG["terminal"], (0, 0))

    code_lines = [
        ">>> def ghost_haunt(spook_level):",
        "...     if spook_level > 9000:",
        "...         return 'BOO!'",
        "...     return spook_level ** 2",
        ">>>",
        ">>> ghost_haunt(42)",
        "1764",
        ">>> for x in range(3):",
        "...     print('Trick or Treat!')",
        "Trick or Treat!",
        "Trick or Treat!",
        "Trick or Treat!",
        ">>> import math",
        ">>> math.pi",
        "3.141592653589793",
        ">>> [x**2 for x in range(5)]",
        "[0, 1, 4, 9, 16]",
    ]
    scroll_offset = (frame // 3) % len(code_lines)
    for i in range(11):
        idx = (scroll_offset + i) % len(code_lines)
        line = code_lines[idx]
        col = (115, 245, 120) if line.startswith(">>>") else \
              (165, 175, 225) if line.startswith("...") else \
              (235, 225, 150) if "Trick" in line or "BOO" in line else \
              (215, 225, 235)
        ln_surf = _F_COURIER_9.render(f"{idx + 1:02d}", True, (80, 95, 120))
        surface.blit(ln_surf, (win_x + 10, win_y + 34 + i * 19))
        img = _F_COURIER_13.render(line, True, col)
        surface.blit(img, (win_x + 34, win_y + 32 + i * 19))

    if (frame // 20) % 2 == 0:
        pygame.draw.rect(surface, (115, 245, 120), (win_x + 34, win_y + 32 + 10 * 19, 8, 14))

    surface.blit(_SCANLINES, (0, 0))


# ── 6. Bitworld / Binary World ──────────────
def _draw_bitworld(surface: pygame.Surface, frame: int):
    if "bitworld" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((4, 12, 9))
        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (6, 22, 14), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (35, 235, 165), (0, ground_y), (SCREEN_W, ground_y), 2)
        for gx in range(0, SCREEN_W, 32):
            pygame.draw.line(bg, (0, 62, 34), (gx, ground_y), (gx, SCREEN_H), 1)
        for gy in range(ground_y, SCREEN_H, 16):
            pygame.draw.line(bg, (0, 62, 34), (0, gy), (SCREEN_W, gy), 1)
        _STATIC_WORLD_BG["bitworld"] = bg

    surface.blit(_STATIC_WORLD_BG["bitworld"], (0, 0))

    cols = SCREEN_W // 22
    rows = int(SCREEN_H * 0.64) // 20
    f8 = frame // 8
    for col in range(cols):
        base = col * 5 + (frame // 2)
        col_xor = col ^ f8
        for row in range(rows):
            phase = (base - row) % 40
            if phase < 20:
                bit = "1" if ((col_xor ^ row) & 1) else "0"
                surface.blit(_BIT_GLYPHS[(bit, phase)], (col * 22 + 4, 42 + row * 20))

    _draw_bit_panel(surface, 60, 165, frame)
    _draw_bit_panel(surface, 760, 165, frame + 16)

    # XOR bridge connector between left and right 8-bit registers
    pygame.draw.line(surface, (20, 140, 105), (236, 179), (SCREEN_W // 2 - 58, 179), 1)
    pygame.draw.line(surface, (20, 140, 105), (SCREEN_W // 2 + 58, 179), (760, 179), 1)

    hex_val = f"0x{(frame % 256):02X}"
    img = _F_COURIER_32_B.render(hex_val, True, (55, 245, 185))
    surface.blit(img, (SCREEN_W // 2 - img.get_width() // 2, 162))



def _draw_bit_panel(surface, cx, cy, frame):
    for i in range(8):
        bit = (frame >> (7 - i)) & 1
        bx = cx + i * 22
        col = (15, 225, 95) if bit else (0, 52, 22)
        pygame.draw.rect(surface, col, (bx, cy, 18, 28), border_radius=3)
        pygame.draw.rect(surface, (25, 130, 65), (bx, cy, 18, 28), 1, border_radius=3)
        img = _F_COURIER_11_B.render(str(bit), True, (18, 22, 20) if bit else (15, 115, 50))
        surface.blit(img, (bx + 5, cy + 7))

# ── 7. Sequences & Series World (Golden Spiral Astral Observatory) ─────────
def _draw_sequences_world(surface: pygame.Surface, frame: int):
    if "sequences" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((16, 10, 34))
        pygame.draw.rect(bg, (26, 16, 54), (0, int(SCREEN_H * 0.25), SCREEN_W, int(SCREEN_H * 0.40)))

        # Golden-ratio Fibonacci tiling & spiral in the sky
        cx, cy = SCREEN_W // 2, 185
        fib_rects = [
            (cx - 89, cy - 55, 55, 55),
            (cx - 89, cy,      34, 34),
            (cx - 55, cy + 13, 21, 21),
            (cx - 47, cy,      13, 13),
            (cx - 55, cy,       8,  8),
            (cx - 34, cy - 55, 89, 89),
        ]
        for rx, ry, rw, rh in fib_rects:
            pygame.draw.rect(bg, (95, 65, 165), (rx, ry, rw, rh), 1)

        # Glowing golden spiral curve
        spiral_pts = []
        for deg in range(0, 540, 6):
            rad = math.radians(deg)
            r = 4.0 * math.exp(0.00535 * deg)
            sx = cx - 48 + int(r * math.cos(rad))
            sy = cy + 6 + int(r * math.sin(rad))
            spiral_pts.append((sx, sy))
        if len(spiral_pts) > 1:
            pygame.draw.lines(bg, (235, 185, 75), False, spiral_pts, 2)

        # Series convergence formulas
        bg.blit(_F_COURIER_11_B.render("Σ (1/2)^n = 2", True, (215, 175, 255)), (110, 125))
        bg.blit(_F_COURIER_11_B.render("F_n = F_{n-1} + F_{n-2}", True, (245, 200, 95)), (SCREEN_W - 265, 125))
        bg.blit(_F_COURIER_10.render("lim (F_{n+1}/F_n) = φ ≈ 1.618", True, (175, 145, 225)), (SCREEN_W // 2 - 90, 82))

        # Astral stone terrace floor
        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (22, 14, 46), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (210, 155, 255), (0, ground_y), (SCREEN_W, ground_y), 2)
        for gx in range(0, SCREEN_W, 48):
            pygame.draw.line(bg, (48, 32, 92), (gx, ground_y), (gx, SCREEN_H), 1)
        _STATIC_WORLD_BG["sequences"] = bg

    surface.blit(_STATIC_WORLD_BG["sequences"], (0, 0))

    # Orbiting golden-ratio nodes
    cx, cy = SCREEN_W // 2 - 48, 191
    for i in range(4):
        ang = frame * 0.025 + i * (math.pi / 2)
        ox = cx + int(math.cos(ang) * 78)
        oy = cy + int(math.sin(ang) * 44)
        pygame.draw.circle(surface, (245, 195, 75), (ox, oy), 4)
        pygame.draw.circle(surface, (255, 245, 190), (ox, oy), 2)


# ── 8. Arithmetic in Z World (Clockwork Prime Vault) ──────────────────────
def _draw_arithmetic_world(surface: pygame.Surface, frame: int):
    if "arithmetic" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((22, 14, 10))
        pygame.draw.rect(bg, (34, 22, 15), (0, int(SCREEN_H * 0.22), SCREEN_W, int(SCREEN_H * 0.44)))

        # Giant modular arithmetic clock face in center
        cx, cy, r = SCREEN_W // 2, 195, 92
        pygame.draw.circle(bg, (16, 11, 8), (cx, cy), r + 8)
        pygame.draw.circle(bg, (215, 155, 55), (cx, cy), r + 8, 2)
        pygame.draw.circle(bg, (110, 75, 32), (cx, cy), r - 12, 1)
        for m in range(12):
            ang = math.radians(m * 30 - 90)
            tx = cx + int((r - 22) * math.cos(ang))
            ty = cy + int((r - 22) * math.sin(ang))
            lbl = _F_COURIER_11_B.render(str(m), True, (245, 195, 85))
            bg.blit(lbl, (tx - lbl.get_width() // 2, ty - lbl.get_height() // 2))

        bg.blit(_F_COURIER_11_B.render("a ≡ b (mod n)", True, (245, 190, 80)), (115, 130))
        bg.blit(_F_COURIER_11_B.render("gcd(a,b) = au + bv", True, (245, 190, 80)), (SCREEN_W - 260, 130))
        bg.blit(_F_COURIER_10.render("PRIMES: 2, 3, 5, 7, 11, 13, 17, 19, 23...", True, (185, 135, 65)), (SCREEN_W // 2 - 125, 78))

        # Brass & stone vault floor
        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (28, 18, 12), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (235, 175, 65), (0, ground_y), (SCREEN_W, ground_y), 2)
        for gx in range(20, SCREEN_W, 56):
            pygame.draw.rect(bg, (54, 36, 22), (gx, ground_y + 12, 36, 14), border_radius=3)
        _STATIC_WORLD_BG["arithmetic"] = bg

    surface.blit(_STATIC_WORLD_BG["arithmetic"], (0, 0))

    # Sweeping modular clock hand
    cx, cy = SCREEN_W // 2, 195
    hand_ang = frame * 0.03
    hx = cx + int(62 * math.cos(hand_ang))
    hy = cy + int(62 * math.sin(hand_ang))
    pygame.draw.line(surface, (255, 215, 95), (cx, cy), (hx, hy), 2)
    pygame.draw.circle(surface, (255, 225, 120), (cx, cy), 5)


# ── 9. Functions World (Cartesian Oscilloscope Lab) ───────────────────────
def _draw_functions_world(surface: pygame.Surface, frame: int):
    if "functions" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((8, 18, 32))

        # Cartesian grid
        for gx in range(0, SCREEN_W, 36):
            pygame.draw.line(bg, (16, 36, 62), (gx, 40), (gx, int(SCREEN_H * 0.64)), 1)
        for gy in range(40, int(SCREEN_H * 0.64), 36):
            pygame.draw.line(bg, (16, 36, 62), (0, gy), (SCREEN_W, gy), 1)

        # Bold X and Y axes
        ax_y = 210
        ax_x = SCREEN_W // 2
        pygame.draw.line(bg, (75, 155, 235), (60, ax_y), (SCREEN_W - 60, ax_y), 2)
        pygame.draw.line(bg, (75, 155, 235), (ax_x, 65), (ax_x, int(SCREEN_H * 0.62)), 2)

        # Static parabola f(x) = x^2
        para_pts = []
        for dx in range(-140, 141, 4):
            px = ax_x + dx
            py = ax_y - int((dx * dx) / 145.0)
            if 65 <= py <= int(SCREEN_H * 0.62):
                para_pts.append((px, py))
        if len(para_pts) > 1:
            pygame.draw.lines(bg, (245, 155, 75), False, para_pts, 2)

        bg.blit(_F_COURIER_11_B.render("f(x) = sin(x + t)", True, (95, 225, 255)), (95, 92))
        bg.blit(_F_COURIER_11_B.render("g(x) = a·x² + b", True, (245, 175, 95)), (SCREEN_W - 220, 92))

        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (10, 24, 42), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (85, 195, 255), (0, ground_y), (SCREEN_W, ground_y), 2)
        _STATIC_WORLD_BG["functions"] = bg

    surface.blit(_STATIC_WORLD_BG["functions"], (0, 0))

    # Live animated sine wave across the Cartesian plane
    ax_y = 210
    wave_pts = []
    for px in range(70, SCREEN_W - 70, 6):
        wy = ax_y + int(46 * math.sin((px * 0.025) + frame * 0.05))
        wave_pts.append((px, wy))
    if len(wave_pts) > 1:
        pygame.draw.lines(surface, (85, 235, 255), False, wave_pts, 2)


# ── 10. Calculus & Limits World (Differential Sanctuary) ──────────────────
def _draw_calculus_world(surface: pygame.Surface, frame: int):
    if "calculus" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((18, 10, 28))
        pygame.draw.rect(bg, (30, 16, 46), (0, int(SCREEN_H * 0.22), SCREEN_W, int(SCREEN_H * 0.44)))

        # Riemann sum rectangles + smooth curve
        base_y = 285
        start_x = SCREEN_W // 2 - 180
        pygame.draw.line(bg, (165, 115, 225), (start_x - 20, base_y), (start_x + 380, base_y), 2)
        pygame.draw.line(bg, (165, 115, 225), (start_x, 95), (start_x, base_y + 15), 2)

        for i in range(9):
            rx = start_x + i * 38
            t = (i + 0.5) / 9.0
            rh = int(35 + 125 * math.sin(t * math.pi * 0.85))
            pygame.draw.rect(bg, (62, 32, 96), (rx, base_y - rh, 36, rh))
            pygame.draw.rect(bg, (195, 130, 255), (rx, base_y - rh, 36, rh), 1)

        curve_pts = []
        for dx in range(0, 345, 5):
            t = dx / 342.0
            cy = base_y - int(35 + 125 * math.sin(t * math.pi * 0.85))
            curve_pts.append((start_x + dx, cy))
        if len(curve_pts) > 1:
            pygame.draw.lines(bg, (255, 185, 95), False, curve_pts, 2)

        bg.blit(_F_COURIER_11_B.render("∫ f(x) dx = F(b) - F(a)", True, (225, 165, 255)), (95, 110))
        bg.blit(_F_COURIER_11_B.render("lim (Δy/Δx) = dy/dx", True, (255, 195, 105)), (SCREEN_W - 255, 110))

        ground_y = int(SCREEN_H * 0.64)
        pygame.draw.rect(bg, (24, 12, 38), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))
        pygame.draw.line(bg, (205, 135, 255), (0, ground_y), (SCREEN_W, ground_y), 2)
        _STATIC_WORLD_BG["calculus"] = bg

    surface.blit(_STATIC_WORLD_BG["calculus"], (0, 0))

    # Sliding tangent line along the curve
    base_y = 285
    start_x = SCREEN_W // 2 - 180
    t = 0.5 + 0.42 * math.sin(frame * 0.025)
    px = start_x + int(t * 342)
    py = base_y - int(35 + 125 * math.sin(t * math.pi * 0.85))
    slope = -125 * math.pi * 0.85 * math.cos(t * math.pi * 0.85) / 342.0
    pygame.draw.line(surface, (125, 255, 185), (px - 42, int(py - slope * 42)), (px + 42, int(py + slope * 42)), 2)
    pygame.draw.circle(surface, (255, 240, 140), (px, py), 5)

    decor_time = pygame.time.get_ticks() / 1000.0
    floaters = (
        ("∫", 115, 225, (225, 165, 255)),
        ("dx", 245, 332, (125, 235, 215)),
        ("Δx", 850, 230, (255, 195, 105)),
        ("π", 940, 320, (165, 205, 255)),
    )
    for index, (symbol, anchor_x, anchor_y, color) in enumerate(floaters):
        phase = decor_time * 1.7 + index * 1.6
        x = anchor_x + int(math.cos(phase) * 4)
        y = anchor_y + int(math.sin(phase) * 7)
        glyph = _F_COURIER_15_B.render(symbol, True, color)
        glyph.set_alpha(int(145 + 60 * (0.5 + 0.5 * math.sin(phase * 1.3))))
        surface.blit(glyph, glyph.get_rect(center=(x, y)))

        sparkle_size = 1 + int(2 * (0.5 + 0.5 * math.sin(phase * 2)))
        sparkle_x, sparkle_y = x + 17, y - 11
        pygame.draw.line(
            surface, color, (sparkle_x - sparkle_size, sparkle_y),
            (sparkle_x + sparkle_size, sparkle_y), 1,
        )
        pygame.draw.line(
            surface, color, (sparkle_x, sparkle_y - sparkle_size),
            (sparkle_x, sparkle_y + sparkle_size), 1,
        )

# ── 11. Linear Algebra World (Vector Space & Eigen-Matrix Chamber) ────────
def _draw_linear_algebra_world(surface: pygame.Surface, frame: int):
    if "linear_algebra" not in _STATIC_WORLD_BG:
        bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()
        bg.fill((12, 16, 42))

        hy = int(SCREEN_H * 0.64)
        for y in range(0, hy, 2):
            t = y / max(1, hy)
            pygame.draw.rect(bg, (int(12 + 22 * t), int(16 + 32 * t), int(42 + 76 * t)), (0, y, SCREEN_W, 2))

        # Sheared linear-transformation grid in upper sky
        origin_x, origin_y = SCREEN_W // 2, int(hy * 0.56)
        grid_col = (44, 72, 136)
        for i in range(-8, 9):
            p1 = (origin_x + i * 38 - 6 * 16, origin_y + i * (-8) - 6 * (-28))
            p2 = (origin_x + i * 38 + 6 * 16, origin_y + i * (-8) + 6 * (-28))
            pygame.draw.line(bg, grid_col, p1, p2, 1)

            q1 = (origin_x - 8 * 38 + i * 16, origin_y - 8 * (-8) + i * (-28))
            q2 = (origin_x + 8 * 38 + i * 16, origin_y + 8 * (-8) + i * (-28))
            pygame.draw.line(bg, grid_col, q1, q2, 1)

        # Eigen-vectors radiating from origin
        eigen_vectors = [
            ((150, -55), (90, 220, 255), "λ1 v1"),
            ((-135, -75), (255, 130, 210), "λ2 v2"),
            ((85, -105), (140, 255, 180), "Av = λv"),
        ]
        for (vx, vy), acol, label in eigen_vectors:
            ex, ey = origin_x + vx, origin_y + vy
            pygame.draw.line(bg, acol, (origin_x, origin_y), (ex, ey), 2)
            ang = math.atan2(vy, vx)
            p_left = (int(ex - 10 * math.cos(ang - 0.4)), int(ey - 10 * math.sin(ang - 0.4)))
            p_right = (int(ex - 10 * math.cos(ang + 0.4)), int(ey - 10 * math.sin(ang + 0.4)))
            pygame.draw.polygon(bg, acol, [(ex, ey), p_left, p_right])
            bg.blit(_F_COURIER_11_B.render(label, True, acol), (ex + 8, ey - 8))

        # Floating transformation matrices
        matrices = [
            (130, 78,  [["cos θ", "-sin θ"], ["sin θ", "cos θ"]], (120, 210, 255)),
            (740, 70,  [["λ1", "0"], ["0", "λ2"]],               (235, 160, 255)),
            (465, 52,  [["1", "k"], ["0", "1"]],                  (130, 245, 200)),
        ]
        for mx, my, rows, mcol in matrices:
            bw, bh = 88, 44
            pygame.draw.lines(bg, mcol, False, [(mx + 6, my), (mx, my), (mx, my + bh), (mx + 6, my + bh)], 2)
            pygame.draw.lines(bg, mcol, False, [(mx + bw - 6, my), (mx + bw, my), (mx + bw, my + bh), (mx + bw - 6, my + bh)], 2)
            for r_i, row in enumerate(rows):
                for c_i, val in enumerate(row):
                    txt = _F_COURIER_10.render(val, True, mcol)
                    bg.blit(txt, (mx + 24 + c_i * 40 - txt.get_width() // 2, my + 8 + r_i * 19))

        # Vector floor
        pygame.draw.rect(bg, (18, 22, 44), (0, hy, SCREEN_W, SCREEN_H - hy))
        pygame.draw.line(bg, (110, 210, 255), (0, hy), (SCREEN_W, hy), 2)
        for gy in range(hy, SCREEN_H, 24):
            pygame.draw.line(bg, (34, 48, 86), (0, gy), (SCREEN_W, gy), 1)
        for gx in range(-200, SCREEN_W + 200, 70):
            pygame.draw.line(bg, (34, 48, 86), (gx, hy), (gx + 95, SCREEN_H), 1)

        _STATIC_WORLD_BG["linear_algebra"] = bg

    surface.blit(_STATIC_WORLD_BG["linear_algebra"], (0, 0))

    # Animated rotating basis vector in the sky
    hy = int(SCREEN_H * 0.64)
    ox, oy = SCREEN_W // 2, int(hy * 0.56)
    ang = frame * 0.025
    vx, vy = ox + int(95 * math.cos(ang)), oy + int(55 * math.sin(ang))
    pygame.draw.line(surface, (255, 225, 110), (ox, oy), (vx, vy), 2)
    pygame.draw.circle(surface, (255, 235, 145), (vx, vy), 4)

# ══════════════════════════════════════════════
#  Themed Sub-House Architecture (per world)
#  Each theme is a distinct structure — not a
#  reskinned house.
# ══════════════════════════════════════════════

def _render_sub_house_surface(sub: dict, visited: bool, theme: str, locked: bool):
    _init_world_caches()
    # Canvas is 198 wide × 198 tall; structural origin is at (12, 10).
    cw, ch = 198, 198
    surf = pygame.Surface((cw, ch), pygame.SRCALPHA)
    ox, oy = 12, 10          # drawing origin within canvas

    col  = sub["color"]
    if visited:
        col = tuple(max(28, int(c * 0.58)) for c in col)
    trim = _theme_trim_color(theme, col)
    dim  = tuple(max(10, int(c * 0.46)) for c in col)
    lit  = tuple(min(255, int(c * 1.22) + 14) for c in col)
    win_c = (50, 60, 76) if visited else _theme_win_color(theme)

    # -- shadow underfoot
    pygame.draw.ellipse(surf, (0, 0, 0, 90), (ox + 2, oy + 142, 142, 18))

    if theme == "matrix":
        # ── Matrix node: a tall monitor kiosk with LED strips ──────────────
        # Base plinth
        pygame.draw.rect(surf, (10, 28, 14), (ox + 20, oy + 130, 106, 20), border_radius=4)
        pygame.draw.rect(surf, trim, (ox + 20, oy + 130, 106, 20), 1, border_radius=4)
        # Stepped plinth highlight
        pygame.draw.line(surf, lit, (ox + 22, oy + 131), (ox + 124, oy + 131), 1)

        # Main body / cabinet
        pygame.draw.rect(surf, col, (ox + 30, oy + 42, 86, 90))
        for ll in range(oy + 50, oy + 130, 9):
            pygame.draw.line(surf, dim, (ox + 32, ll), (ox + 114, ll), 1)
            pygame.draw.line(surf, lit, (ox + 32, ll + 1), (ox + 114, ll + 1), 1)
        pygame.draw.rect(surf, (10, 18, 10), (ox + 30, oy + 42, 86, 90), 2)

        # Monitor screen
        sc_x, sc_y, sc_w, sc_h = ox + 36, oy + 46, 74, 50
        pygame.draw.rect(surf, (4, 20, 8), (sc_x, sc_y, sc_w, sc_h), border_radius=5)
        pygame.draw.rect(surf, trim, (sc_x, sc_y, sc_w, sc_h), 1, border_radius=5)
        # Fake matrix rain lines on screen
        for ci, ch_ in enumerate(["x=1", "0101", "Σ=∞", "y²"]):
            img = _F_COURIER_9.render(ch_, True, (40, 220, 85))
            surf.blit(img, (sc_x + 4 + ci * 18, sc_y + 6 + ci * 10))
        # Scan-line overlay on screen
        for sl in range(sc_y, sc_y + sc_h, 3):
            pygame.draw.line(surf, (0, 0, 0, 40), (sc_x, sl), (sc_x + sc_w, sl), 1)

        # LED strips left and right of cabinet
        for ledy in range(oy + 50, oy + 128, 8):
            led_col = (0, 220, 70) if (ledy // 8) % 3 != 1 else (0, 100, 35)
            pygame.draw.rect(surf, led_col, (ox + 29, ledy, 3, 5))
            pygame.draw.rect(surf, led_col, (ox + 114, ledy, 3, 5))

        # Antenna on top
        pygame.draw.line(surf, trim, (ox + 73, oy + 42), (ox + 73, oy + 24), 2)
        pygame.draw.circle(surf, trim, (ox + 73, oy + 22), 4)
        pygame.draw.circle(surf, (200, 255, 215), (ox + 73, oy + 22), 2)

        # Bracket-frame top header
        for bx2, dir2 in ((ox + 30, 1), (ox + 116, -1)):
            pygame.draw.line(surf, trim, (bx2, oy + 42), (bx2 + dir2 * 10, oy + 42), 2)
            pygame.draw.line(surf, trim, (bx2, oy + 42), (bx2, oy + 52), 2)

        # Sign plaque
        _sign(surf, ox + 30, oy + 103, 86, sub, trim, visited)
        w, h = 86, 90

    
    elif theme == "blueprint":
        # ── Blueprint: drafting-table / theodolite tower ───────────────────
        # Ground pad
        pygame.draw.rect(surf, (20, 46, 90), (ox + 12, oy + 134, 118, 14), border_radius=3)
        pygame.draw.rect(surf, trim, (ox + 12, oy + 134, 118, 14), 1, border_radius=3)

        # Main body: blueprint paper roll + frame
        pygame.draw.rect(surf, (22, 50, 110), (ox + 24, oy + 38, 94, 98), border_radius=6)
        # Paper grid lines
        for gg in range(oy + 46, oy + 134, 10):
            pygame.draw.line(surf, (40, 80, 170), (ox + 26, gg), (ox + 116, gg), 1)
        for ggg in range(ox + 32, ox + 118, 12):
            pygame.draw.line(surf, (40, 80, 170), (ggg, oy + 40), (ggg, oy + 134), 1)
        pygame.draw.rect(surf, trim, (ox + 24, oy + 38, 94, 98), 2, border_radius=6)
        # Edge highlight
        pygame.draw.line(surf, lit, (ox + 25, oy + 39), (ox + 117, oy + 39), 1)

        # Drafted shape inscribed on the face
        cx_, cy_ = ox + 71, oy + 84
        r_ = 24
        pygame.draw.circle(surf, (90, 165, 255), (cx_, cy_), r_, 1)
        pts_ = [(cx_, cy_ - r_), (cx_ + int(r_ * 0.86), cy_ + r_ // 2), (cx_ - int(r_ * 0.86), cy_ + r_ // 2)]
        pygame.draw.polygon(surf, (90, 165, 255), pts_, 1)
        # Dimension ticks
        pygame.draw.line(surf, (90, 165, 255), (cx_ - r_ - 6, cy_), (cx_ + r_ + 6, cy_), 1)
        pygame.draw.line(surf, (90, 165, 255), (cx_ - r_, cy_ - 4), (cx_ - r_, cy_ + 4), 1)
        pygame.draw.line(surf, (90, 165, 255), (cx_ + r_, cy_ - 4), (cx_ + r_, cy_ + 4), 1)

        # Title banner at the top of the scroll
        pygame.draw.rect(surf, (10, 28, 70), (ox + 24, oy + 38, 94, 16), border_top_left_radius=6, border_top_right_radius=6)
        pygame.draw.line(surf, trim, (ox + 24, oy + 54), (ox + 118, oy + 54), 1)

        # Side ruler marks
        for ri in range(5):
            ry_ = oy + 60 + ri * 14
            pygame.draw.line(surf, (90, 165, 255), (ox + 24, ry_), (ox + 24 + (10 if ri % 2 == 0 else 5), ry_), 1)
            pygame.draw.line(surf, (90, 165, 255), (ox + 118, ry_), (ox + 118 - (10 if ri % 2 == 0 else 5), ry_), 1)

        # Tripod legs below
        for lx2, ly2 in ((ox + 36, oy + 134), (ox + 71, oy + 134), (ox + 106, oy + 134)):
            pygame.draw.line(surf, (25, 65, 125), (ox + 71, oy + 136), (lx2, oy + 148), 2)
        for lx2 in (ox + 36, ox + 71, ox + 106):
            pygame.draw.circle(surf, trim, (lx2, oy + 149), 4)
            pygame.draw.circle(surf, (12, 24, 56), (lx2, oy + 149), 4, 1)

        _sign(surf, ox + 24, oy + 102, 94, sub, trim, visited)
        w, h = 94, 98

    elif theme == "circuit":
        # ── Circuit: logic gate enclosure / server rack unit ──────────────
        # Rack chassis
        pygame.draw.rect(surf, (10, 26, 14), (ox + 16, oy + 28, 110, 110), border_radius=5)
        # Horizontal unit separators
        for uu in range(oy + 38, oy + 136, 20):
            pygame.draw.line(surf, (0, 80, 36), (ox + 18, uu), (ox + 124, uu), 1)
        pygame.draw.rect(surf, trim, (ox + 16, oy + 28, 110, 110), 2, border_radius=5)
        pygame.draw.line(surf, lit, (ox + 17, oy + 29), (ox + 125, oy + 29), 1)

        # Row 1: gate symbols in the top unit
        gate_y = oy + 32
        # AND gate
        _draw_and_gate(surf, ox + 46, gate_y + 8)
        # OR gate
        _draw_or_gate(surf, ox + 80, gate_y + 8)
        # NOT bubble
        _draw_not_gate(surf, ox + 112, gate_y + 8)

        # Row 2: indicator LEDs
        led_y = oy + 70
        for li, lc in enumerate([(0, 220, 70), (220, 60, 60), (220, 170, 40), (0, 180, 220)]):
            pygame.draw.circle(surf, lc, (ox + 30 + li * 24, led_y), 5)
            pygame.draw.circle(surf, (255, 255, 220), (ox + 30 + li * 24, led_y), 2)
        # Row 2: trace bus
        pygame.draw.rect(surf, (0, 110, 48), (ox + 20, led_y + 10, 102, 4), border_radius=2)
        for ni in range(0, 102, 10):
            pygame.draw.line(surf, (0, 180, 80), (ox + 20 + ni, led_y + 10), (ox + 20 + ni, led_y + 14), 1)

        # Row 3: eight-segment display
        seg_y = oy + 96
        pygame.draw.rect(surf, (4, 14, 8), (ox + 22, seg_y, 50, 24), border_radius=3)
        pygame.draw.rect(surf, (0, 180, 70), (ox + 22, seg_y, 50, 24), 1, border_radius=3)
        seg_img = _F_COURIER_11_B.render("AND", True, (0, 220, 90))
        surf.blit(seg_img, (ox + 26, seg_y + 5))

        # Side I/O pins (input stubs on the left)
        for pi in range(4):
            py_ = oy + 50 + pi * 20
            pygame.draw.line(surf, (0, 150, 60), (ox + 10, py_), (ox + 16, py_), 2)
            pygame.draw.circle(surf, (0, 220, 90), (ox + 10, py_), 3)
        # Output pins on right
        for pi in range(2):
            py_ = oy + 60 + pi * 30
            pygame.draw.line(surf, (0, 150, 60), (ox + 126, py_), (ox + 132, py_), 2)
            pygame.draw.circle(surf, (0, 220, 90), (ox + 132, py_), 3)

        # Chassis base
        pygame.draw.rect(surf, (6, 20, 10), (ox + 16, oy + 136, 110, 10), border_radius=3)
        pygame.draw.rect(surf, dim, (ox + 16, oy + 136, 110, 10), 1, border_radius=3)

        _sign(surf, ox + 16, oy + 108, 110, sub, trim, visited)
        w, h = 110, 110

    elif theme == "casino":
        # ── Casino: glowing tent / gaming booth ───────────────────────────
        # Booth body
        pygame.draw.rect(surf, col, (ox + 18, oy + 56, 106, 88), border_radius=6)
        # Vertical awning stripes
        for si in range(0, 106, 14):
            stripe_col = lit if (si // 14) % 2 == 0 else dim
            pygame.draw.rect(surf, stripe_col, (ox + 18 + si, oy + 56, min(14, 106 - si), 20))
        pygame.draw.rect(surf, (20, 18, 32), (ox + 18, oy + 56, 106, 88), 2, border_radius=6)
        # Wall wood-grain lines
        for wl in range(oy + 76, oy + 142, 8):
            pygame.draw.line(surf, dim, (ox + 20, wl), (ox + 122, wl), 1)
        pygame.draw.line(surf, lit, (ox + 19, oy + 57), (ox + 123, oy + 57), 1)

        # Tent roof (scalloped marquee)
        tent_pts = [(ox + 10, oy + 56)]
        for ti in range(0, 125, 14):
            mid_x = ox + 10 + ti + 7
            tent_pts.append((mid_x, oy + 44 if (ti // 14) % 2 == 0 else oy + 56))
        tent_pts.append((ox + 134, oy + 56))
        pygame.draw.polygon(surf, dim, tent_pts)
        pygame.draw.lines(surf, (220, 170, 50), False, tent_pts, 2)

        # Bulb lights along marquee edge
        for bx3 in range(ox + 10, ox + 136, 14):
            bc = (255, 220, 100) if (bx3 // 14) % 2 == 0 else (220, 160, 50)
            pygame.draw.circle(surf, bc, (bx3, oy + 56), 4)

        # Two dice in the window make the probability booth distinct from a generic casino.
        pygame.draw.rect(surf, (10, 44, 24), (ox + 48, oy + 70, 48, 36), border_radius=4)
        pygame.draw.rect(surf, (200, 160, 40), (ox + 48, oy + 70, 48, 36), 1, border_radius=4)
        window_pips = {
            2: ((4, 4), (10, 10)),
            5: ((4, 4), (10, 4), (7, 7), (4, 10), (10, 10)),
        }
        for die_x, face in ((ox + 54, 2), (ox + 76, 5)):
            die_rect = pygame.Rect(die_x, oy + 81, 14, 14)
            pygame.draw.rect(surf, (245, 240, 230), die_rect, border_radius=3)
            pygame.draw.rect(surf, (200, 160, 40), die_rect, 1, border_radius=3)
            for pip_x, pip_y in window_pips[face]:
                pygame.draw.circle(surf, (30, 30, 40),
                                   (die_x + pip_x, oy + 81 + pip_y), 1)

        # Suit symbols on facade
        for si2, sym2 in enumerate(["♦", "♣"]):
            si_img = _F_COURIER_11_B.render(sym2, True, (225, 175, 55))
            surf.blit(si_img, (ox + 22 + si2 * 86, oy + 112))

        # Ground platform
        pygame.draw.rect(surf, (40, 30, 20), (ox + 10, oy + 142, 122, 10), border_radius=3)
        pygame.draw.rect(surf, (200, 160, 40), (ox + 10, oy + 142, 122, 10), 1, border_radius=3)
        for bb in range(ox + 20, ox + 130, 16):
            pygame.draw.circle(surf, (225, 185, 55), (bb, oy + 147), 3)

        _sign(surf, ox + 18, oy + 100, 106, sub, trim, visited)
        w, h = 106, 88

    elif theme == "linear_algebra":
        # ── Linear Algebra: 3D Isometric Eigen-Observatory & Tensor Vault ──
        # 1. Stepped architectural stone plinth with glowing cyan trim
        pygame.draw.rect(surf, (14, 22, 46), (ox + 10, oy + 134, 122, 14), border_radius=3)
        pygame.draw.rect(surf, trim, (ox + 10, oy + 134, 122, 14), 1, border_radius=3)
        pygame.draw.rect(surf, (22, 34, 68), (ox + 16, oy + 128, 110, 7), border_radius=2)
        pygame.draw.line(surf, lit, (ox + 17, oy + 128), (ox + 125, oy + 128), 1)

        # 2. 3D Extruded Right Side Wall (in deep shadow for true volume)
        dx_3d, dy_3d = 14, -8
        front_x, front_w = ox + 20, 92
        wall_top, wall_bot = oy + 44, oy + 128
        side_pts = [
            (front_x + front_w, wall_top),
            (front_x + front_w + dx_3d, wall_top + dy_3d),
            (front_x + front_w + dx_3d, wall_bot + dy_3d),
            (front_x + front_w, wall_bot),
        ]
        pygame.draw.polygon(surf, (16, 26, 56), side_pts)
        # Side architectural ribs
        for ry_s in range(wall_top + 14, wall_bot - 8, 14):
            pygame.draw.line(surf, (38, 68, 128), (front_x + front_w, ry_s), (front_x + front_w + dx_3d, ry_s + dy_3d), 1)
        pygame.draw.polygon(surf, (12, 18, 38), side_pts, 2)

        # 3. Main Front Facade with chamfered corner pilasters
        pygame.draw.rect(surf, col, (front_x, wall_top, front_w, wall_bot - wall_top))
        for ry_f in range(wall_top + 12, wall_bot - 8, 12):
            pygame.draw.line(surf, dim, (front_x + 4, ry_f), (front_x + front_w - 4, ry_f), 1)
        pygame.draw.rect(surf, (14, 22, 46), (front_x, wall_top, front_w, wall_bot - wall_top), 2)

        # Twin glowing matrix-bracket pilasters on left & right facade edges
        for px_b, dir_b in ((front_x + 5, 1), (front_x + front_w - 5, -1)):
            pygame.draw.line(surf, (120, 225, 255), (px_b, wall_top + 6), (px_b, wall_bot - 28), 2)
            pygame.draw.line(surf, (120, 225, 255), (px_b, wall_top + 6), (px_b + dir_b * 7, wall_top + 6), 2)
            pygame.draw.line(surf, (120, 225, 255), (px_b, wall_bot - 28), (px_b + dir_b * 7, wall_bot - 28), 2)

        # 4. 3D Pitched Roof + Side Roof Slope + Eigen-Vector Spire
        peak = (front_x + front_w // 2, oy + 18)
        back_peak = (peak[0] + dx_3d, peak[1] + dy_3d)
        left_eave = (front_x - 6, wall_top + 2)
        right_eave = (front_x + front_w + 6, wall_top + 2)
        back_right_eave = (right_eave[0] + dx_3d, right_eave[1] + dy_3d)

        pygame.draw.polygon(surf, (24, 42, 86), [peak, back_peak, back_right_eave, right_eave])
        pygame.draw.polygon(surf, (12, 18, 38), [peak, back_peak, back_right_eave, right_eave], 2)
        pygame.draw.polygon(surf, lit, [left_eave, peak, right_eave])
        pygame.draw.line(surf, (170, 235, 255), left_eave, peak, 2)
        pygame.draw.line(surf, (170, 235, 255), peak, right_eave, 2)

        # Eigen-vector glowing spire & crystal node
        pygame.draw.line(surf, (255, 135, 215), peak, (peak[0], oy + 3), 2)
        pygame.draw.polygon(surf, (255, 165, 230), [
            (peak[0], oy), (peak[0] - 5, oy + 6), (peak[0], oy + 10), (peak[0] + 5, oy + 6)
        ])

        # 5. Recessed Holographic Tensor Display Screen (upper facade)
        scr_x, scr_y, scr_w, scr_h = front_x + 14, wall_top + 8, front_w - 28, 38
        pygame.draw.rect(surf, (8, 16, 36), (scr_x, scr_y, scr_w, scr_h), border_radius=4)
        pygame.draw.rect(surf, (95, 215, 255), (scr_x, scr_y, scr_w, scr_h), 1, border_radius=4)
        # Mini coordinate axes + vector arrows inside screen
        cx_s, cy_s = scr_x + scr_w // 2, scr_y + scr_h // 2 + 2
        pygame.draw.line(surf, (45, 95, 165), (scr_x + 6, cy_s), (scr_x + scr_w - 6, cy_s), 1)
        pygame.draw.line(surf, (45, 95, 165), (cx_s, scr_y + 4), (cx_s, scr_y + scr_h - 4), 1)
        pygame.draw.line(surf, (95, 245, 255), (cx_s, cy_s), (cx_s + 18, cy_s - 10), 2)
        pygame.draw.line(surf, (255, 140, 220), (cx_s, cy_s), (cx_s - 14, cy_s - 12), 2)
        lbl_m = _F_COURIER_9.render("det(A)", True, (165, 230, 255))
        surf.blit(lbl_m, (scr_x + 4, scr_y + 2))

        # 6. Illuminated Portal Doorway below screen
        door_w, door_h = 22, 24
        dx_d = front_x + front_w // 2 - door_w // 2
        dy_d = wall_bot - door_h - 24
        pygame.draw.rect(surf, (10, 22, 48), (dx_d - 2, dy_d - 2, door_w + 4, door_h + 2), border_top_left_radius=4, border_top_right_radius=4)
        pygame.draw.rect(surf, win_c, (dx_d, dy_d, door_w, door_h), border_top_left_radius=3, border_top_right_radius=3)
        pygame.draw.line(surf, (18, 32, 68), (dx_d + door_w // 2, dy_d), (dx_d + door_w // 2, dy_d + door_h), 1)

        _sign(surf, front_x - 4, oy + 104, front_w + 8, sub, trim, visited)
        w, h = front_w, 98

    elif theme == "terminal":
        # ── Terminal: floating console window ─────────────────────────────
        # Drop shadow
        shadow = pygame.Surface((112, 118), pygame.SRCALPHA)
        pygame.draw.rect(shadow, (0, 0, 0, 65), (4, 4, 108, 114), border_radius=10)
        surf.blit(shadow, (ox + 18, oy + 30))

        # Window frame
        pygame.draw.rect(surf, (20, 26, 24), (ox + 20, oy + 28, 108, 114), border_radius=9)
        pygame.draw.rect(surf, trim, (ox + 20, oy + 28, 108, 114), 2, border_radius=9)

        # Title bar
        pygame.draw.rect(surf, (30, 40, 36), (ox + 20, oy + 28, 108, 20),
                         border_top_left_radius=9, border_top_right_radius=9)
        pygame.draw.line(surf, (50, 70, 60), (ox + 20, oy + 48), (ox + 128, oy + 48), 1)
        # Traffic-light dots
        for i_, tc in enumerate(((200, 70, 70), (200, 165, 65), (70, 185, 80))):
            pygame.draw.circle(surf, tc, (ox + 32 + i_ * 16, oy + 38), 5)
        # Window title text
        title_img = _F_COURIER_9.render(sub["id"].split("_")[-1] + ".py", True, (120, 160, 140))
        surf.blit(title_img, (ox + 70 - title_img.get_width() // 2, oy + 32))

        # Scrolling code lines
        code_snippets = [
            ">>> def run():",
            "...   pass",
            ">>> for x in",
            "...   range(∞):",
            ">>> import boo",
        ]
        for li, cs in enumerate(code_snippets):
            col_ = (100, 230, 110) if cs.startswith(">>>") else (150, 170, 215)
            img_ = _F_COURIER_9.render(cs, True, col_)
            surf.blit(img_, (ox + 26, oy + 52 + li * 14))

        # Blinking block cursor at the end of last line
        last_w = _F_COURIER_9.size(code_snippets[-1])[0]
        pygame.draw.rect(surf, trim, (ox + 26 + last_w + 2, oy + 52 + 4 * 14, 6, 10))

        # Bottom status bar
        pygame.draw.rect(surf, (10, 50, 30), (ox + 20, oy + 122, 108, 20),
                         border_bottom_left_radius=9, border_bottom_right_radius=9)
        status = _F_COURIER_9.render("ln:1  col:0  utf8", True, (80, 160, 100))
        surf.blit(status, (ox + 24, oy + 126))

        # Floating close-bracket accent bars
        pygame.draw.rect(surf, trim, (ox + 18, oy + 32, 3, 110), border_radius=2)

        _sign(surf, ox + 20, oy + 102, 108, sub, trim, visited)
        w, h = 108, 114

    elif theme == "sequences":
        # ── Sequences: Golden-Ratio Astral Obelisk & Observatory Dome ─────
        pygame.draw.rect(surf, (24, 16, 48), (ox + 14, oy + 132, 114, 16), border_radius=4)
        pygame.draw.rect(surf, trim, (ox + 14, oy + 132, 114, 16), 1, border_radius=4)

        # Tapered obelisk tower
        tower_pts = [(ox + 26, oy + 132), (ox + 34, oy + 46), (ox + 108, oy + 46), (ox + 116, oy + 132)]
        pygame.draw.polygon(surf, col, tower_pts)
        pygame.draw.polygon(surf, trim, tower_pts, 2)

        # Observatory dome & finial spire
        pygame.draw.arc(surf, trim, (ox + 34, oy + 18, 74, 56), 0, math.pi, 3)
        pygame.draw.line(surf, (245, 200, 85), (ox + 71, oy + 18), (ox + 71, oy + 4), 2)
        pygame.draw.circle(surf, (255, 225, 110), (ox + 71, oy + 4), 4)

        # Golden spiral & Σ glyph window
        pygame.draw.circle(surf, (16, 10, 34), (ox + 71, oy + 74), 22)
        pygame.draw.circle(surf, (235, 185, 75), (ox + 71, oy + 74), 22, 2)
        sig_img = _F_COURIER_15_B.render("Σ φ", True, (255, 215, 95))
        surf.blit(sig_img, (ox + 71 - sig_img.get_width() // 2, oy + 66))

        _sign(surf, ox + 20, oy + 104, 102, sub, trim, visited)
        w, h = 102, 102

    elif theme == "arithmetic":
        # ── Arithmetic: Clockwork Prime Vault & Brass Gear Shrine ─────────
        pygame.draw.rect(surf, (32, 20, 14), (ox + 14, oy + 132, 114, 16), border_radius=4)
        pygame.draw.rect(surf, trim, (ox + 14, oy + 132, 114, 16), 1, border_radius=4)

        # Heavy vault housing
        pygame.draw.rect(surf, col, (ox + 22, oy + 42, 98, 92), border_radius=8)
        pygame.draw.rect(surf, trim, (ox + 22, oy + 42, 98, 92), 2, border_radius=8)

        # Brass gear crest on roof
        gx, gy = ox + 71, oy + 32
        pygame.draw.circle(surf, (215, 155, 55), (gx, gy), 16)
        pygame.draw.circle(surf, (28, 18, 12), (gx, gy), 7)
        for deg in range(0, 360, 45):
            rad = math.radians(deg)
            pygame.draw.line(surf, (245, 195, 85),
                             (gx + int(13 * math.cos(rad)), gy + int(13 * math.sin(rad))),
                             (gx + int(20 * math.cos(rad)), gy + int(20 * math.sin(rad))), 3)

        # Circular vault door with modular clock ticks
        pygame.draw.circle(surf, (20, 14, 10), (ox + 71, oy + 76), 24)
        pygame.draw.circle(surf, (235, 180, 65), (ox + 71, oy + 76), 24, 2)
        mod_img = _F_COURIER_11_B.render("mod n", True, (255, 210, 95))
        surf.blit(mod_img, (ox + 71 - mod_img.get_width() // 2, oy + 70))

        _sign(surf, ox + 20, oy + 104, 102, sub, trim, visited)
        w, h = 102, 98

    elif theme == "functions":
        # ── Functions: Cartesian Oscilloscope Pod & Dual-Axis Dish ────────
        pygame.draw.rect(surf, (12, 28, 48), (ox + 14, oy + 132, 114, 16), border_radius=4)
        pygame.draw.rect(surf, trim, (ox + 14, oy + 132, 114, 16), 1, border_radius=4)

        # Rounded lab pod
        pygame.draw.rect(surf, col, (ox + 20, oy + 40, 102, 94), border_radius=12)
        pygame.draw.rect(surf, trim, (ox + 20, oy + 40, 102, 94), 2, border_radius=12)

        # Parabolic dish on roof
        pygame.draw.arc(surf, (115, 215, 255), (ox + 46, oy + 14, 50, 32), math.pi, 2 * math.pi, 3)
        pygame.draw.line(surf, trim, (ox + 71, oy + 30), (ox + 71, oy + 16), 2)
        pygame.draw.circle(surf, (255, 220, 110), (ox + 71, oy + 15), 3)

        # Oscilloscope screen showing f(x) wave
        pygame.draw.rect(surf, (6, 18, 32), (ox + 28, oy + 48, 86, 48), border_radius=6)
        pygame.draw.rect(surf, (85, 195, 255), (ox + 28, oy + 48, 86, 48), 1, border_radius=6)
        wave = [(ox + 34 + i * 6, oy + 72 + int(12 * math.sin(i * 0.7))) for i in range(13)]
        pygame.draw.lines(surf, (95, 240, 255), False, wave, 2)
        fx_img = _F_COURIER_10.render("f(x)->y", True, (255, 185, 85))
        surf.blit(fx_img, (ox + 34, oy + 51))

        _sign(surf, ox + 20, oy + 104, 102, sub, trim, visited)
        w, h = 102, 98

    elif theme == "calculus":
        # ── Calculus: Integral Sanctuary & Differential Archway ───────────
        pygame.draw.rect(surf, (26, 14, 42), (ox + 14, oy + 132, 114, 16), border_radius=4)
        pygame.draw.rect(surf, trim, (ox + 14, oy + 132, 114, 16), 1, border_radius=4)

        # Gothic arched sanctuary walls
        pygame.draw.rect(surf, col, (ox + 22, oy + 46, 98, 88), border_top_left_radius=24, border_top_right_radius=24)
        pygame.draw.rect(surf, trim, (ox + 22, oy + 46, 98, 88), 2, border_top_left_radius=24, border_top_right_radius=24)

        # Twin integral-scroll pillars flanking the facade
        for px_col in (ox + 26, ox + 108):
            pygame.draw.rect(surf, lit, (px_col, oy + 52, 8, 78), border_radius=3)

        # Central stained-glass integral rose window
        pygame.draw.circle(surf, (18, 10, 32), (ox + 71, oy + 74), 22)
        pygame.draw.circle(surf, (255, 185, 95), (ox + 71, oy + 74), 22, 2)
        calc_img = _F_COURIER_14_B.render("∫ dx", True, (235, 175, 255))
        surf.blit(calc_img, (ox + 71 - calc_img.get_width() // 2, oy + 66))

        _sign(surf, ox + 20, oy + 104, 102, sub, trim, visited)
        w, h = 102, 96

    else:  # bitworld
        # ── Bitworld: 8-bit register monument ─────────────────────────────
        # Stone base
        pygame.draw.rect(surf, (14, 38, 24), (ox + 14, oy + 132, 114, 16), border_radius=4)
        pygame.draw.rect(surf, trim, (ox + 14, oy + 132, 114, 16), 1, border_radius=4)
        pygame.draw.line(surf, lit, (ox + 15, oy + 133), (ox + 127, oy + 133), 1)

        # Main body
        pygame.draw.rect(surf, col, (ox + 20, oy + 36, 102, 98), border_radius=5)
        for sl in range(oy + 44, oy + 132, 9):
            pygame.draw.line(surf, dim, (ox + 22, sl), (ox + 120, sl), 1)
        pygame.draw.rect(surf, (10, 20, 14), (ox + 20, oy + 36, 102, 98), 2, border_radius=5)
        pygame.draw.line(surf, lit, (ox + 21, oy + 37), (ox + 121, oy + 37), 1)

        # Hex display panel
        pygame.draw.rect(surf, (4, 16, 10), (ox + 26, oy + 42, 90, 24), border_radius=3)
        pygame.draw.rect(surf, (0, 180, 110), (ox + 26, oy + 42, 90, 24), 1, border_radius=3)
        hex_img = _F_COURIER_11_B.render("0xCAFE", True, (60, 240, 180))
        surf.blit(hex_img, (ox + 71 - hex_img.get_width() // 2, oy + 48))

        # 8-bit register row
        for bi in range(8):
            bit = (bi + 2) & 1
            bc_ = (20, 220, 100) if bit else (0, 50, 22)
            bx_ = ox + 26 + bi * 11
            by_ = oy + 72
            pygame.draw.rect(surf, bc_, (bx_, by_, 9, 14), border_radius=2)
            pygame.draw.rect(surf, (20, 120, 60), (bx_, by_, 9, 14), 1, border_radius=2)
            bit_img = _F_COURIER_9.render(str(bit), True, (10, 20, 14) if bit else (10, 80, 36))
            surf.blit(bit_img, (bx_ + 1, by_ + 2))

        # XOR gate on face
        _draw_or_gate(surf, ox + 71, oy + 100)
        pygame.draw.line(surf, (0, 150, 90), (ox + 54, oy + 100), (ox + 60, oy + 100), 1)
        pygame.draw.line(surf, (0, 150, 90), (ox + 83, oy + 100), (ox + 90, oy + 100), 1)

        # Side LED column
        for li2 in range(6):
            lc2 = (20, 230, 115) if li2 % 2 == 0 else (0, 100, 44)
            pygame.draw.rect(surf, lc2, (ox + 18, oy + 44 + li2 * 14, 4, 10), border_radius=2)
        for li2 in range(6):
            lc2 = (20, 230, 115) if li2 % 2 == 1 else (0, 100, 44)
            pygame.draw.rect(surf, lc2, (ox + 120, oy + 44 + li2 * 14, 4, 10), border_radius=2)

        _sign(surf, ox + 20, oy + 108, 102, sub, trim, visited)
        w, h = 102, 98

    # ── Visited check-mark badge ──────────────────────────────────────────
    if visited:
        bx_v = ox + w - 6
        by_v = oy + 4
        pygame.draw.circle(surf, GREEN, (bx_v, by_v), 10)
        pygame.draw.circle(surf, (12, 60, 24), (bx_v, by_v), 10, 2)
        pygame.draw.lines(surf, WHITE, False,
                          [(bx_v - 5, by_v + 1), (bx_v - 1, by_v + 5), (bx_v + 5, by_v - 4)], 2)

    if locked:
        darkness = pygame.Surface(surf.get_size())
        darkness.fill((68, 68, 76))
        surf.blit(darkness, (0, 0), special_flags=pygame.BLEND_RGB_MULT)

        lock_cx, lock_cy = ox + 73, oy + 82
        pygame.draw.rect(surf, (185, 185, 195),
                         (lock_cx - 7, lock_cy - 15, 14, 20),
                         2, border_radius=6)
        pygame.draw.rect(surf, (48, 48, 58),
                         (lock_cx - 11, lock_cy - 4, 22, 18),
                         border_radius=3)
        pygame.draw.rect(surf, (185, 185, 195),
                         (lock_cx - 11, lock_cy - 4, 22, 18),
                         1, border_radius=3)
        pygame.draw.circle(surf, (210, 210, 220), (lock_cx, lock_cy + 1), 2)
        pygame.draw.line(surf, (210, 210, 220),
                         (lock_cx, lock_cy + 2), (lock_cx, lock_cy + 6), 2)

    # Ignore the translucent ground shadow so hover frames follow the structure.
    return surf, ox, oy, surf.get_bounding_rect(min_alpha=128)


def _sign(surf, sx, sy, sw, sub, trim, visited):
    """Shared plaque drawn at the bottom of any sub-house."""
    pygame.draw.rect(surf, (20, 14, 34), (sx, sy, sw, 36), border_radius=6)
    pygame.draw.rect(surf, trim, (sx, sy, sw, 36), 1, border_radius=6)
    em_img  = _F_SIGN_14.render(sub["emoji"], True, trim if not visited else GREY)
    lbl_img = _F_ARIAL_14_B.render(sub["label"], True, WHITE if not visited else LIGHT_GREY)
    surf.blit(em_img,  (sx + sw // 2 - em_img.get_width() // 2,  sy + 1))
    surf.blit(lbl_img, (sx + sw // 2 - lbl_img.get_width() // 2, sy + 18))

def _draw_sub_house_hover(surface, bounds: pygame.Rect, theme: str, visited: bool):
    """Unique non-rectangular hover signifier tailored to each world theme."""
    t = pygame.time.get_ticks() * 0.006
    pulse = 0.5 + 0.5 * math.sin(t)
    bob = int(math.sin(t) * 4)

    theme_style = {
        "matrix":     ((45, 245, 115),  "x="),
        "blueprint":  ((125, 200, 255), "Δ"),
        "circuit":    ((65, 245, 125),  "⚡"),
        "casino":     ((255, 210, 75),  "♦"),
        "terminal":   ((120, 245, 120), ">_"),
        "bitworld":   ((55, 245, 185),  "01"),
        "sequences":  ((220, 165, 255), "Σ φ"),
        "arithmetic": ((245, 190, 75),  "mod"),
        "functions":  ((95, 225, 255),  "f(x)"),
        "calculus":   ((215, 145, 255), "∫dx"),
        "linear_algebra": ((110, 210, 255), "Av=λv"),
    }.get(theme, ((255, 205, 85), "*"))

    col, badge_txt = theme_style
    if visited:
        col = (110, 225, 145)

    rx, ry, rw, rh = bounds.inflate(12, 12)

    # Soft ambient glow behind the sub-house
    aura = pygame.Surface((rw + 16, rh + 16), pygame.SRCALPHA)
    pygame.draw.rect(aura, (*col, int(18 + pulse * 22)), (4, 4, rw + 8, rh + 8), border_radius=14)
    surface.blit(aura, (rx - 8, ry - 8))

    if theme in ("matrix", "terminal", "bitworld"):
        # Corner brackets (no full rectangle box)
        arm = 14
        for cx_pt, dx_dir in ((rx, 1), (rx + rw, -1)):
            for cy_pt, dy_dir in ((ry, 1), (ry + rh, -1)):
                pygame.draw.line(surface, col, (cx_pt, cy_pt), (cx_pt + dx_dir * arm, cy_pt), 2)
                pygame.draw.line(surface, col, (cx_pt, cy_pt), (cx_pt, cy_pt + dy_dir * arm), 2)
    elif theme == "blueprint":
        # Drafting crosshair ticks along left/right edges + rounded arc corners
        mid_y = ry + rh // 2
        pygame.draw.line(surface, col, (rx - 6, mid_y), (rx + 4, mid_y), 2)
        pygame.draw.line(surface, col, (rx + rw - 4, mid_y), (rx + rw + 6, mid_y), 2)
        pygame.draw.arc(surface, col, (rx, ry, 24, 24), math.pi * 0.5, math.pi, 2)
        pygame.draw.arc(surface, col, (rx + rw - 24, ry, 24, 24), 0, math.pi * 0.5, 2)
    elif theme == "circuit":
        # Circuit trace brackets with glowing node dots
        arm = 16
        for cx_pt, dx_dir in ((rx, 1), (rx + rw, -1)):
            pygame.draw.line(surface, col, (cx_pt, ry), (cx_pt + dx_dir * arm, ry), 2)
            pygame.draw.line(surface, col, (cx_pt, ry), (cx_pt, ry + arm), 2)
            pygame.draw.circle(surface, (210, 255, 220), (cx_pt + dx_dir * arm, ry), 3)
            pygame.draw.line(surface, col, (cx_pt, ry + rh), (cx_pt + dx_dir * arm, ry + rh), 2)
            pygame.draw.line(surface, col, (cx_pt, ry + rh), (cx_pt, ry + rh - arm), 2)
    else:
        # Casino / default: ornate curved corner brackets
        pygame.draw.arc(surface, col, (rx, ry, 22, 22), math.pi * 0.5, math.pi, 2)
        pygame.draw.arc(surface, col, (rx + rw - 22, ry, 22, 22), 0, math.pi * 0.5, 2)
        pygame.draw.arc(surface, col, (rx, ry + rh - 22, 22, 22), math.pi, math.pi * 1.5, 2)
        pygame.draw.arc(surface, col, (rx + rw - 22, ry + rh - 22, 22, 22), math.pi * 1.5, math.pi * 2, 2)

    # Floating themed badge above the roof peak
    badge = _F_COURIER_11_B.render(badge_txt, True, col)
    bx = bounds.centerx - badge.get_width() // 2
    by = bounds.top - 22 + bob
    pill = pygame.Surface((badge.get_width() + 12, badge.get_height() + 6), pygame.SRCALPHA)
    pygame.draw.rect(pill, (14, 10, 26, 210), (0, 0, pill.get_width(), pill.get_height()), border_radius=7)
    pygame.draw.rect(pill, (*col, 180), (0, 0, pill.get_width(), pill.get_height()), 1, border_radius=7)
    pill.blit(badge, (6, 3))
    surface.blit(pill, (bx - 6, by - 3))

def draw_sub_house(surface: pygame.Surface,
                   x: int, y: int,
                   sub: dict,
                   hover: bool = False,
                   visited: bool = False,
                   theme: str = "matrix",
                   locked: bool = False):
    key = (theme, sub.get("id", sub["label"]), sub["label"], sub["emoji"],
           sub["color"], visited, locked)
    if key not in _SUBHOUSE_CACHE:
        surf, ox, oy, bounds = _render_sub_house_surface(sub, visited, theme, locked)
        scaled_size = (
            round(surf.get_width() * _SUB_HOUSE_SCALE),
            round(surf.get_height() * _SUB_HOUSE_SCALE),
        )
        scale_x = scaled_size[0] / surf.get_width()
        scale_y = scaled_size[1] / surf.get_height()
        surf = pygame.transform.smoothscale(surf, scaled_size)
        bounds = pygame.Rect(
            round(bounds.x * scale_x),
            round(bounds.y * scale_y),
            round(bounds.width * scale_x),
            round(bounds.height * scale_y),
        )
        ox = round((ox + 71) * scale_x) - 71
        oy = round((oy + 150) * scale_y) - 150
        _SUBHOUSE_CACHE[key] = (surf, ox, oy, bounds)

    surf, ox, oy, bounds = _SUBHOUSE_CACHE[key]
    draw_origin = (x - ox, y - oy)
    surface.blit(surf, draw_origin)

    if hover and not locked:
        glow_col = _theme_trim_color(theme, sub["color"])
        if visited:
            glow_col = (110, 235, 155)
        mask = pygame.mask.from_surface(surf, threshold=120)
        outline = mask.outline(every=2)
        if len(outline) >= 3:
            pulse = 0.65 + 0.35 * math.sin(pygame.time.get_ticks() * 0.006)
            halo = pygame.Surface(surf.get_size(), pygame.SRCALPHA)
            pygame.draw.lines(halo, (*glow_col, int(80 * pulse)), True, outline, 7)
            pygame.draw.lines(halo, (*glow_col, int(155 * pulse)), True, outline, 4)
            surface.blit(halo, draw_origin)
            shifted = [(draw_origin[0] + px, draw_origin[1] + py) for px, py in outline]
            rim_col = tuple(min(255, int(c + 60 * pulse)) for c in glow_col)
            pygame.draw.lines(surface, rim_col, True, shifted, 2)

def _theme_trim_color(theme: str, wall_col: tuple) -> tuple:
    return {
        "matrix":     (75, 240, 125),
        "blueprint":  (130, 195, 255),
        "circuit":    (65, 240, 120),
        "casino":     (240, 195, 75),
        "terminal":   (125, 240, 130),
        "bitworld":   (65, 235, 180),
        "sequences":  (215, 160, 255),
        "arithmetic": (240, 185, 70),
        "functions":  (95, 215, 255),
        "calculus":   (210, 140, 255),
        "linear_algebra": (110, 210, 255),
    }.get(theme, tuple(min(255, int(c * 1.35) + 25) for c in wall_col))

def _theme_door_color(theme: str) -> tuple:
    return {
        "matrix":    (0, 80, 20),
        "blueprint": (10, 30, 100),
        "circuit":   (10, 60, 20),
        "casino":    (80, 20, 10),
        "terminal":  (10, 40, 10),
        "bitworld":  (5, 50, 15),
    }.get(theme, (60, 40, 50))


def _theme_win_color(theme: str) -> tuple:
    return {
        "matrix":     (55, 235, 110),
        "blueprint":  (95, 170, 255),
        "circuit":    (55, 245, 125),
        "casino":     (255, 215, 75),
        "terminal":   (110, 245, 110),
        "bitworld":   (55, 235, 170),
        "sequences":  (245, 200, 95),
        "arithmetic": (255, 200, 85),
        "functions":  (95, 235, 255),
        "calculus":   (230, 165, 255),
        "linear_algebra": (95, 225, 255),
    }.get(theme, (120, 90, 160))

# ══════════════════════════════════════════════
#  Fun-Fact Popup & World HUD
# ══════════════════════════════════════════════

def fun_fact_duration_ms(text: str) -> int:
    return max(3000, len(text.split()) * 300)


def draw_fun_fact_popup(surface: pygame.Surface,
                        text: str, timer_ms: int,
                        font_sm, font_md,
                        total_ms: int | None = None):
    if timer_ms <= 0:
        return
    if total_ms is None:
        total_ms = fun_fact_duration_ms(text)

    fade_in  = 600
    fade_out = 800
    if timer_ms < fade_in:
        alpha = int(255 * timer_ms / fade_in)
    elif timer_ms > total_ms - fade_out:
        alpha = int(255 * (total_ms - timer_ms) / fade_out)
    else:
        alpha = 255

    words = text.split()
    max_width = 560
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if font_sm.size(test)[0] <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)

    lh = font_sm.get_linesize()
    bw = max_width + 48
    bh = len(lines) * lh + 64
    bx = SCREEN_W // 2 - bw // 2
    by = max(48, SCREEN_H // 2 - bh // 2 - 80)

    panel = pygame.Surface((bw, bh), pygame.SRCALPHA)
    pygame.draw.rect(panel, (24, 10, 44, 232), (0, 0, bw, bh), border_radius=16)
    pygame.draw.rect(panel, (175, 105, 240, 210), (0, 0, bw, bh), 2, border_radius=16)
    panel.set_alpha(alpha)
    surface.blit(panel, (bx, by))

    hdr_img = font_md.render("~ Specto says ~", True, (220, 190, 255))
    hdr_img.set_alpha(alpha)
    surface.blit(hdr_img, (bx + bw // 2 - hdr_img.get_width() // 2, by + 12))

    for i, line in enumerate(lines):
        line_surf = font_sm.render(line, True, WHITE)
        line_surf.set_alpha(alpha)
        surface.blit(line_surf, (bx + 24, by + 42 + i * lh))

    hint_surf = font_sm.render("This fact fades away automatically", True, (160, 160, 180))
    hint_surf.set_alpha(min(alpha, 160))
    surface.blit(hint_surf, (SCREEN_W // 2 - hint_surf.get_width() // 2, by + bh - 22))

_WORLD_HUD_PALETTES = {
    "matrix":     ((55, 235, 125),  (16, 42, 28)),
    "blueprint":  ((95, 185, 255),  (18, 36, 62)),
    "circuit":    ((75, 240, 130),  (16, 40, 24)),
    "casino":     ((245, 190, 65),  (48, 22, 30)),
    "terminal":   ((120, 245, 135), (20, 26, 22)),
    "bitworld":   ((65, 245, 190),  (14, 38, 32)),
    "sequences":  ((220, 165, 255), (30, 18, 54)),
    "arithmetic": ((245, 190, 75),  (42, 26, 16)),
    "functions":  ((95, 225, 255),  (14, 32, 54)),
    "calculus":   ((215, 145, 255), (34, 16, 48)),
    "linear_algebra": ((110, 210, 255), (18, 26, 56)),
}


def draw_world_hud_hint(surface, font_sm, world_label, difficulty, score, level,
                        theme="matrix", score_pulse=0.0):
    """Floating indoor HUD with a candy scorecard, world title, and level crest."""
    accent, bg_tint = _WORLD_HUD_PALETTES.get(theme, ((245, 190, 65), (32, 22, 44)))
    top_y = 8
    badge_h = 44
    font_tiny = get_font(12, bold=True)
    font_val = get_font(16, bold=True)
    font_marquee = get_font(19, bold=True)

    # ── 1. LEFT: Shared candy-count badge ─────────────────────────────────
    draw_candy_scoreboard(surface, score, accent=accent, bg_tint=bg_tint, pulse=score_pulse)

    # ── 2. CENTER: Illuminated Marquee Plaque ────────────────────────────
    mid_w = 360
    mid_x = (SCREEN_W - mid_w) // 2
    marquee = pygame.Surface((mid_w, badge_h + 4), pygame.SRCALPHA)
    pygame.draw.rect(marquee, (22, 14, 30, 235), (0, 0, mid_w, badge_h + 4), border_radius=12)
    pygame.draw.rect(marquee, (*bg_tint, 240), (4, 4, mid_w - 8, badge_h - 4), border_radius=9)
    pygame.draw.rect(marquee, (*accent, 235), (0, 0, mid_w, badge_h + 4), 2, border_radius=12)

    # Marquee stage bulbs along top & bottom rails
    pulse_phase = (pygame.time.get_ticks() // 280) % 2
    for idx, bx in enumerate(range(16, mid_w - 12, 22)):
        lit = (idx % 2) == pulse_phase
        bulb_col = (255, 245, 180) if lit else (*accent,)
        pygame.draw.circle(marquee, bulb_col, (bx, 5), 2)
        pygame.draw.circle(marquee, bulb_col, (bx, badge_h - 1), 2)
    surface.blit(marquee, (mid_x, top_y - 2))

    draw_text(
        surface, world_label.upper(),
        SCREEN_W // 2, top_y + badge_h // 2, font_marquee, accent, center=True, shadow=True
    )

    # ── 3. RIGHT: Crystal Ball & Level Crest ─────────────────────────────
    right_w = 216
    right_x = SCREEN_W - right_w - 20
    right_box = pygame.Surface((right_w, badge_h), pygame.SRCALPHA)
    pygame.draw.rect(right_box, (*bg_tint, 225), (0, 0, right_w, badge_h), border_radius=12)
    pygame.draw.rect(right_box, (*accent, 220), (0, 0, right_w, badge_h), 2, border_radius=12)
    surface.blit(right_box, (right_x, top_y))

    # Mini crystal ball on pedestal
    cbx, cby = right_x + 24, top_y + 20
    ball_color, ball_glow = difficulty_potion_colors(difficulty)
    pygame.draw.polygon(surface, (195, 150, 55), [(cbx - 9, cby + 13), (cbx + 9, cby + 13), (cbx + 6, cby + 8), (cbx - 6, cby + 8)])
    pygame.draw.circle(surface, ball_color, (cbx, cby), 10)
    pygame.draw.circle(surface, ball_glow, (cbx - 3, cby - 3), 3)
    pygame.draw.circle(surface, (*accent,), (cbx, cby), 10, 1)
    draw_dropdown_indicator(surface, right_x + 198, cby)

    draw_text(surface, f"LVL {level}", right_x + 124, top_y + 13, font_tiny, accent, center=True)
    draw_text(surface, difficulty.upper(), right_x + 124, top_y + 30, font_val, WHITE, center=True, shadow=True)

    # Bottom control hint bar
    draw_text(
        surface,
        "ENTER = enter  |  H = hint  |  click difficulty badge to change  |  ESC = back",
        SCREEN_W // 2, SCREEN_H - 18,
        font_sm, GREY, center=True,
    )    