# ─────────────────────────────────────────────
#  renderer.py  –  optimized pygame drawing helpers
# ─────────────────────────────────────────────
from collections import OrderedDict

import pygame
import math
import re
from .settings import *
from .font_manager import get_font, get_scaled_font

# ── Lazy module-level caches (initialized once) ──
_FONTS_READY = False
_FONT_HOUSE  = None
_LAMP_HALO   = None
_GHOST_GLOW  = None
_STREET_BG   = None
_MIST_RIBBONS = {}
_HOUSE_CACHE = {}
_HOUSE_GLOW_CACHE = {}
_HOUSE_SIGIL_CACHE = {}
_HOUSE_DYNAMIC_FX = None
_HOUSE_SYMBOLS = {
    "algebra": "x=",
    "logic": "T/F",
    "probability": "P",
    "python": ">>>",
    "binary": "01",
    "sequences": "Σ",
    "linear_algebra": "v",
    "functions": "f(x)",
    "calculus": "∫",
    "arithmetic_z": "ℤ",
}
_TEXT_RENDER_SCALE = 3
_TEXT_RENDER_CACHE_LIMIT = 256
_TEXT_RENDER_CACHE = OrderedDict()


def _ensure_caches():
    global _FONTS_READY, _FONT_HOUSE, _LAMP_HALO, _GHOST_GLOW
    if _FONTS_READY:
        return
    pygame.font.init()
    _FONT_HOUSE = get_font(11, bold=True)

    _LAMP_HALO = pygame.Surface((70, 70), pygame.SRCALPHA)
    pygame.draw.circle(_LAMP_HALO, (255, 200, 80, 45), (35, 35), 32)

    # Soft radial glow: concentric circles from faint (outside) to strong (centre).
    _GHOST_GLOW = pygame.Surface((76, 76), pygame.SRCALPHA)
    for r in range(36, 3, -2):
        alpha = int(62 * (1 - r / 36) ** 1.5)
        pygame.draw.circle(_GHOST_GLOW, (140, 235, 255, alpha), (38, 38), r)

    _FONTS_READY = True


def _draw_overbars(image, text, visible_text, font, color, scale):
    overbar = "\u0304"
    for index, char in enumerate(text):
        if char != overbar:
            continue
        base_index = len(text[:index].replace(overbar, "")) - 1
        if base_index < 0:
            continue
        metrics = font.metrics(visible_text[base_index])
        if not metrics or metrics[0] is None:
            continue
        min_x, max_x, _, max_y, _ = metrics[0]
        prefix_width = font.size(visible_text[:base_index])[0]
        line_y = max(0, font.get_ascent() - max_y - scale)
        pygame.draw.line(
            image, color,
            (prefix_width + min_x - scale, line_y),
            (prefix_width + max_x + scale, line_y),
            max(1, scale),
        )


def render_text_surface(text, font, color=WHITE):
    color = tuple(color)
    key = (id(font), text, color)
    image = _TEXT_RENDER_CACHE.get(key)
    if image is not None:
        _TEXT_RENDER_CACHE.move_to_end(key)
        return image

    overbar = "\u0304"
    visible_text = text.replace(overbar, "")
    scaled_font = get_scaled_font(font, _TEXT_RENDER_SCALE)
    if scaled_font and visible_text:
        image = scaled_font.render(visible_text, True, color)
        _draw_overbars(image, text, visible_text, scaled_font, color, _TEXT_RENDER_SCALE)
        target_size = font.size(visible_text)
        image = pygame.transform.smoothscale(
            image, (max(1, target_size[0]), max(1, font.get_height()))
        )
    elif visible_text:
        image = font.render(visible_text, True, color)
        _draw_overbars(image, text, visible_text, font, color, 1)
    else:
        image = pygame.Surface((1, max(1, font.get_height())), pygame.SRCALPHA)

    _TEXT_RENDER_CACHE[key] = image
    if len(_TEXT_RENDER_CACHE) > _TEXT_RENDER_CACHE_LIMIT:
        _TEXT_RENDER_CACHE.popitem(last=False)
    return image

def draw_text(surface, text, x, y, font, color, center=False, shadow=False, bracket_color=None):
    s_text = str(text)
    if "[[" in s_text and _MATRIX_RE.search(s_text):
        surf = _render_line_with_matrices(s_text, font, color, bracket_color or color)
        rect = surf.get_rect(center=(x, y)) if center else surf.get_rect(topleft=(x, y))
        surface.blit(surf, rect)
        return rect

    if shadow:
        sh_surf = font.render(s_text, True, (0, 0, 0))
        sh_rect = sh_surf.get_rect(center=(x + 2, y + 2)) if center else sh_surf.get_rect(topleft=(x + 2, y + 2))
        surface.blit(sh_surf, sh_rect)

    surf = font.render(s_text, True, color)
    rect = surf.get_rect(center=(x, y)) if center else surf.get_rect(topleft=(x, y))
    surface.blit(surf, rect)
    return rect

def _text_width(font, text):
    return font.size(text.replace("\u0304", ""))[0]


_MATRIX_RE = re.compile(
    r"\[\s*\[[^\[\]]+\](?:\s*,\s*\[[^\[\]]+\])+\s*\]"
    r"|\[\[[^\[\]]+;[^\[\]]+\]\]"
)


def _parse_matrix_token(token: str):
    """Parses '[[1, 2], [3, 4]]' or '[[1, 2; 3, 4]]' into [['1', '2'], ['3', '4']]."""
    if not (token.startswith("[[") and token.endswith("]]")):
        return None
    inner = token[1:-1].strip()
    if inner.startswith("[") and inner.endswith("]"):
        raw_rows = re.findall(r"\[([^\[\]]+)\]", inner)
        rows = [[c.strip() for c in r.split(",")] for r in raw_rows if r.strip()]
        if len(rows) >= 2:
            return rows
    if ";" in inner:
        content = inner.strip("[]").strip()
        rows = [[c.strip() for c in row.split(",")] for row in content.split(";") if row.strip()]
        return rows if len(rows) >= 2 else None
    return None


def _render_matrix_block(rows, font, color, bracket_color=None):
    """Renders a true 2D mathematical matrix with crisp vector square brackets."""
    if bracket_color is None:
        bracket_color = color
    n_rows = len(rows)
    n_cols = max((len(r) for r in rows), default=0)
    cell_surfs = [
        [font.render(cell.strip(), True, color).convert_alpha() for cell in row]
        for row in rows
    ]

    col_widths = [0] * n_cols
    for r in cell_surfs:
        for c_idx, surf in enumerate(r):
            col_widths[c_idx] = max(col_widths[c_idx], surf.get_width())

    row_h = font.get_linesize()
    col_gap, row_gap, pad_x, pad_y = 14, 2, 9, 3
    inner_w = sum(col_widths) + col_gap * max(0, n_cols - 1)
    inner_h = n_rows * row_h + row_gap * max(0, n_rows - 1)
    total_w, total_h = inner_w + pad_x * 2, inner_h + pad_y * 2

    out = pygame.Surface((max(1, total_w), max(1, total_h)), pygame.SRCALPHA)
    pygame.draw.rect(out, (0, 0, 0, 75), (2, 1, total_w - 4, total_h - 2), border_radius=5)

    hook = 5
    bx_l, bx_r = 2, total_w - 3
    by_t, by_b = 2, total_h - 3
    pygame.draw.lines(out, bracket_color, False, [(bx_l + hook, by_t), (bx_l, by_t), (bx_l, by_b), (bx_l + hook, by_b)], 2)
    pygame.draw.lines(out, bracket_color, False, [(bx_r - hook, by_t), (bx_r, by_t), (bx_r, by_b), (bx_r - hook, by_b)], 2)

    cur_y = pad_y
    for r in cell_surfs:
        cur_x = pad_x
        for c_idx, surf in enumerate(r):
            cw = col_widths[c_idx]
            out.blit(surf, (cur_x + (cw - surf.get_width()) // 2, cur_y + (row_h - surf.get_height()) // 2))
            cur_x += cw + col_gap
        cur_y += row_h + row_gap
    return out


def _render_line_with_matrices(text, font, color, bracket_color=None):
    tokens = re.split(f"({_MATRIX_RE.pattern})", text)
    segments = []
    for tok in tokens:
        if not tok:
            continue
        mat_rows = _parse_matrix_token(tok)
        if mat_rows is not None:
            segments.append(_render_matrix_block(mat_rows, font, color, bracket_color or color))
        else:
            segments.append(font.render(tok, True, color).convert_alpha())

    if not segments:
        return font.render("", True, color).convert_alpha()

    max_h = max(s.get_height() for s in segments)
    total_w = sum(s.get_width() for s in segments)
    out = pygame.Surface((max(1, total_w), max(1, max_h)), pygame.SRCALPHA)
    cur_x = 0
    for seg in segments:
        out.blit(seg, (cur_x, (max_h - seg.get_height()) // 2))
        cur_x += seg.get_width()
    return out


def draw_wrapped_text(surface, text, x, y, font, color, max_width=400, line_gap=4, bracket_color=None):
    """Wraps text and automatically renders any [[a, b], [c, d]] or [[a, b; c, d]] as a 2D bracketed matrix."""
    lines = []
    for paragraph in str(text).splitlines():
        raw_words = re.findall(_MATRIX_RE.pattern + r"|\S+", paragraph)
        cur = ""
        for word in raw_words:
            candidate = f"{cur} {word}".strip() if cur else word
            cand_w = _render_line_with_matrices(candidate, font, color, bracket_color).get_width()
            if cand_w <= max_width or not cur:
                cur = candidate
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)

    cur_y = y
    for line in lines:
        line_surf = _render_line_with_matrices(line, font, color, bracket_color)
        surface.blit(line_surf, (x, cur_y))
        cur_y += max(font.get_linesize(), line_surf.get_height()) + line_gap
    return cur_y


def _draw_pumpkin(surface, cx, cy, r=10):
    pygame.draw.ellipse(surface, (230, 110, 20), (cx - r, cy - int(r * 0.8), r * 2, int(r * 1.6)))
    pygame.draw.ellipse(surface, (255, 145, 35), (cx - int(r * 0.55), cy - int(r * 0.8), int(r * 1.1), int(r * 1.6)))
    pygame.draw.rect(surface, (60, 110, 40), (cx - 2, cy - int(r * 1.1), 4, 5))
    pygame.draw.polygon(surface, (255, 230, 90), [(cx - 5, cy - 2), (cx - 2, cy - 5), (cx - 1, cy - 1)])
    pygame.draw.polygon(surface, (255, 230, 90), [(cx + 5, cy - 2), (cx + 2, cy - 5), (cx + 1, cy - 1)])
    pygame.draw.arc(surface, (255, 230, 90), (cx - 5, cy - 1, 10, 6), math.pi, 2 * math.pi, 2)


def _draw_streetlamp(surface, x, y):
    """Victorian wrought-iron streetlamp with layered warm amber glow and ground pool."""
    # Ground light pool
    pool = pygame.Surface((130, 36), pygame.SRCALPHA)
    pygame.draw.ellipse(pool, (255, 195, 75, 28), (0, 0, 130, 36))
    pygame.draw.ellipse(pool, (255, 220, 110, 38), (28, 7, 74, 22))
    surface.blit(pool, (x - 65, y - 14))

    # Multi-layered radial lantern halo
    halo = pygame.Surface((130, 130), pygame.SRCALPHA)
    pygame.draw.circle(halo, (255, 175, 50, 22), (65, 65), 60)
    pygame.draw.circle(halo, (255, 205, 80, 42), (65, 65), 38)
    pygame.draw.circle(halo, (255, 235, 140, 75), (65, 65), 20)
    surface.blit(halo, (x - 65, y - 134))

    # Fluted cast-iron base & pedestal
    pygame.draw.rect(surface, (24, 26, 38), (x - 7, y - 4, 14, 5), border_radius=2)
    pygame.draw.polygon(surface, (32, 35, 50), [(x - 5, y - 4), (x + 5, y - 4), (x + 3, y - 16), (x - 3, y - 16)])
    pygame.draw.line(surface, (58, 64, 88), (x - 2, y - 14), (x - 2, y - 4), 1)

    # Tapered iron post with highlight edge & crossbar
    pygame.draw.rect(surface, (28, 30, 44), (x - 2, y - 62, 5, 48))
    pygame.draw.line(surface, (62, 68, 92), (x - 1, y - 62), (x - 1, y - 16), 1)
    pygame.draw.line(surface, (24, 26, 38), (x - 9, y - 60), (x + 9, y - 60), 2)
    pygame.draw.circle(surface, (42, 46, 64), (x - 9, y - 60), 2)
    pygame.draw.circle(surface, (42, 46, 64), (x + 9, y - 60), 2)

    # Glass lantern cage + warm glowing core
    glass_pts = [(x - 7, y - 76), (x + 7, y - 76), (x + 5, y - 62), (x - 5, y - 62)]
    pygame.draw.polygon(surface, (255, 210, 85), glass_pts)
    pygame.draw.polygon(surface, (255, 248, 195), [(x - 4, y - 73), (x + 4, y - 73), (x + 3, y - 64), (x - 3, y - 64)])
    pygame.draw.polygon(surface, (22, 24, 34), glass_pts, 2)
    pygame.draw.line(surface, (22, 24, 34), (x, y - 76), (x, y - 62), 1)

    # Tiered Victorian cap & finial spire
    pygame.draw.polygon(surface, (22, 24, 34), [(x - 10, y - 76), (x + 10, y - 76), (x + 6, y - 82), (x - 6, y - 82)])
    pygame.draw.polygon(surface, (36, 40, 56), [(x - 6, y - 82), (x + 6, y - 82), (x, y - 89)])
    pygame.draw.line(surface, (55, 60, 82), (x, y - 89), (x, y - 93), 2)


def _draw_street_bench(surface, cx, base_y, broken=False):
    """Weathered wooden park/street bench, optionally broken or sagging."""
    wood_dark  = (58, 38, 30)
    wood_mid   = (86, 56, 42)
    wood_light = (112, 76, 56)
    iron_col   = (28, 30, 42)

    if not broken:
        # Larger backrest and seat for clear street visibility.
        for by in (base_y - 27, base_y - 20):
            pygame.draw.rect(surface, wood_mid, (cx - 30, by, 60, 5), border_radius=2)
            pygame.draw.line(surface, wood_light, (cx - 28, by), (cx + 28, by), 1)
        pygame.draw.rect(surface, wood_light, (cx - 32, base_y - 12, 64, 6), border_radius=2)
        pygame.draw.rect(surface, wood_dark, (cx - 32, base_y - 6, 64, 3))
        for lx in (cx - 24, cx + 24):
            pygame.draw.line(surface, iron_col, (lx, base_y - 27), (lx, base_y), 3)
            pygame.draw.line(surface, iron_col, (lx - 4, base_y), (lx + 5, base_y), 3)
    else:
        # Tilted/broken backrest & cracked seat with a missing/dropped slat
        pygame.draw.line(surface, wood_mid, (cx - 30, base_y - 25), (cx + 4, base_y - 21), 5)
        pygame.draw.line(surface, wood_dark, (cx + 8, base_y - 20), (cx + 28, base_y - 16), 4)
        # Slanted seat & loose plank on the ground
        pygame.draw.line(surface, wood_light, (cx - 32, base_y - 10), (cx + 28, base_y - 6), 6)
        pygame.draw.line(surface, wood_mid, (cx - 10, base_y + 3), (cx + 20, base_y + 7), 4)
        # Bent/shortened iron legs
        pygame.draw.line(surface, iron_col, (cx - 24, base_y - 24), (cx - 26, base_y), 3)
        pygame.draw.line(surface, iron_col, (cx + 22, base_y - 22), (cx + 26, base_y - 3), 3)

def _draw_wood_fence(surface, start_x, end_x, fence_y, scale=1.0):
    """Weathered timber picket fence with wood grain, nail heads, and warm top bevels."""
    post_w = max(6, int(8 * scale))
    post_h = max(18, int(25 * scale))
    gap    = max(12, int(15 * scale))

    # Horizontal stringer rails with shadow & highlight
    rail1_y = fence_y + int(7 * scale)
    rail2_y = fence_y + int(17 * scale)
    for ry in (rail1_y, rail2_y):
        pygame.draw.rect(surface, (42, 28, 24), (start_x, ry, end_x - start_x, int(4 * scale)))
        pygame.draw.line(surface, (88, 62, 50), (start_x, ry), (end_x, ry), 1)

    for i, fx in enumerate(range(start_x, end_x, gap)):
        shade = (i * 17) % 14 - 7
        base_col  = (max(30, 76 + shade), max(20, 52 + shade), max(18, 44 + shade))
        light_col = (min(255, base_col[0] + 24), min(255, base_col[1] + 20), min(255, base_col[2] + 16))
        dark_col  = (max(15, base_col[0] - 24), max(10, base_col[1] - 20), max(10, base_col[2] - 18))

        tip_h = int(5 * scale)
        pygame.draw.rect(surface, base_col, (fx, fence_y, post_w, post_h))
        pygame.draw.polygon(surface, base_col, [
            (fx, fence_y), (fx + post_w // 2, fence_y - tip_h), (fx + post_w, fence_y)
        ])
        # Left bevel highlight & right edge shadow
        pygame.draw.line(surface, light_col, (fx + 1, fence_y), (fx + 1, fence_y + post_h - 1), 1)
        pygame.draw.line(surface, light_col, (fx, fence_y), (fx + post_w // 2, fence_y - tip_h), 1)
        pygame.draw.line(surface, dark_col,  (fx + post_w - 1, fence_y), (fx + post_w - 1, fence_y + post_h - 1), 1)
        # Vertical wood grain & iron nails
        pygame.draw.line(surface, dark_col, (fx + post_w // 2, fence_y + 4), (fx + post_w // 2, fence_y + post_h - 4), 1)
        pygame.draw.circle(surface, (28, 24, 26), (fx + post_w // 2, rail1_y + 1), 1)
        pygame.draw.circle(surface, (28, 24, 26), (fx + post_w // 2, rail2_y + 1), 1)


def _draw_haunted_tree(surface, x, base_y, scale=1.0, flip=False, fog_tint=False):
    """Gnarled twisted dead oak tree with roots, knots, and tapering crooked branches."""
    s = -1 if flip else 1
    trunk_col = (34, 38, 62) if fog_tint else (20, 18, 30)
    bark_hi   = (52, 58, 88) if fog_tint else (38, 34, 54)

    def _pt(dx, dy):
        return (int(x + dx * scale * s), int(base_y + dy * scale))

    # Flared gnarled roots gripping the ground
    for root_pts, w in [
        ([_pt(-4, -12), _pt(-16, -3), _pt(-28, 3)], 5),
        ([_pt(0, -10),  _pt(-4, 0),   _pt(-8, 6)],  4),
        ([_pt(5, -12),  _pt(18, -2),  _pt(30, 4)],  5),
    ]:
        pygame.draw.lines(surface, trunk_col, False, root_pts, max(2, int(w * scale)))

    # Main twisted S-curve trunk
    trunk_spine = [_pt(0, 0), _pt(-5, -34), _pt(4, -72), _pt(-3, -112), _pt(2, -148)]
    widths = [16, 13, 10, 7, 4]
    for i in range(len(trunk_spine) - 1):
        pygame.draw.line(surface, trunk_col, trunk_spine[i], trunk_spine[i + 1], max(2, int(widths[i] * scale)))
        pygame.draw.line(surface, bark_hi,
                         (trunk_spine[i][0] - s * 2, trunk_spine[i][1]),
                         (trunk_spine[i + 1][0] - s * 2, trunk_spine[i + 1][1]), 1)

    # Hollow knot on trunk
    knot = _pt(-1, -56)
    pygame.draw.ellipse(surface, (12, 10, 20) if not fog_tint else (26, 30, 50),
                        (knot[0] - int(3 * scale), knot[1] - int(5 * scale), int(6 * scale), int(10 * scale)))

    # Crooked main limbs & spindly twigs
    branches = [
        ([_pt(-2, -78),  _pt(-26, -98),  _pt(-48, -124), _pt(-62, -118)], 6),
        ([_pt(-26, -98), _pt(-34, -128), _pt(-28, -146)], 3),
        ([_pt(-48, -124), _pt(-56, -144)], 2),
        ([_pt(2, -96),   _pt(28, -118),  _pt(52, -142),  _pt(66, -134)], 5),
        ([_pt(28, -118), _pt(38, -146),  _pt(32, -162)], 3),
        ([_pt(52, -142), _pt(60, -162)], 2),
        ([_pt(-2, -124), _pt(-16, -154), _pt(-24, -176)], 3),
        ([_pt(2, -146),  _pt(12, -172),  _pt(6, -190)],  3),
    ]
    for pts, bw in branches:
        for j in range(len(pts) - 1):
            seg_w = max(1, int((bw - j * 1.1) * scale))
            pygame.draw.line(surface, trunk_col, pts[j], pts[j + 1], seg_w)


def _draw_tombstone(surface, cx, cy, style=0):
    """Weathered stone grave marker with bevel highlight and cross."""
    stone_dark  = (46, 50, 74)
    stone_mid   = (64, 70, 98)
    stone_light = (88, 96, 128)
    if style == 0:
        pygame.draw.rect(surface, stone_mid, (cx - 11, cy - 22, 22, 24), border_top_left_radius=10, border_top_right_radius=10)
        pygame.draw.rect(surface, stone_dark, (cx - 11, cy - 22, 22, 24), 2, border_top_left_radius=10, border_top_right_radius=10)
        pygame.draw.line(surface, stone_light, (cx - 8, cy - 16), (cx - 8, cy - 2), 1)
        pygame.draw.line(surface, stone_dark, (cx, cy - 15), (cx, cy - 5), 2)
        pygame.draw.line(surface, stone_dark, (cx - 4, cy - 11), (cx + 4, cy - 11), 2)
    else:
        pygame.draw.rect(surface, stone_mid, (cx - 4, cy - 26, 8, 28))
        pygame.draw.rect(surface, stone_mid, (cx - 11, cy - 19, 22, 7))
        pygame.draw.rect(surface, stone_dark, (cx - 4, cy - 26, 8, 28), 1)
        pygame.draw.rect(surface, stone_dark, (cx - 11, cy - 19, 22, 7), 1)


def _draw_spiderweb(surface, cx, cy, rings=4, spokes=8, color=(180, 185, 200), alpha=140):
    """Draw a spiderweb centred at (cx, cy)."""
    spoke_step = 2 * math.pi / spokes
    ring_gap   = 18

    web_surf = pygame.Surface(
        (cx * 2 + ring_gap * rings + 10,
         cy * 2 + ring_gap * rings + 10),
        pygame.SRCALPHA
    )
    lx, ly = cx, cy

    for s in range(spokes):
        angle = s * spoke_step
        ex = lx + int(math.cos(angle) * ring_gap * rings)
        ey = ly + int(math.sin(angle) * ring_gap * rings)
        pygame.draw.line(web_surf, (*color, alpha), (lx, ly), (ex, ey), 1)

    for r in range(1, rings + 1):
        pts = []
        for s in range(spokes):
            angle = s * spoke_step
            pts.append((
                lx + int(math.cos(angle) * ring_gap * r),
                ly + int(math.sin(angle) * ring_gap * r),
            ))
        pygame.draw.polygon(web_surf, (*color, alpha), pts, 1)

    surface.blit(web_surf, (0, 0))


def _draw_dashed_curve(surface, points, color, dash_len=8, gap_len=6):
    for idx in range(len(points) - 1):
        p1, p2 = points[idx], points[idx + 1]
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        dist = math.hypot(dx, dy)
        if dist == 0:
            continue
        steps = int(dist // (dash_len + gap_len))
        for s in range(steps):
            t1 = (s * (dash_len + gap_len)) / dist
            t2 = min(1.0, (s * (dash_len + gap_len) + dash_len) / dist)
            sx, sy = p1[0] + dx * t1, p1[1] + dy * t1
            ex, ey = p1[0] + dx * t2, p1[1] + dy * t2
            pygame.draw.line(surface, color, (sx, sy), (ex, ey), 2)


def _draw_full_moon(surface, cx, cy, r=36):
    """Glowing pale-green/yellow haunted moon with craters and bats."""
    halo = pygame.Surface((r * 5, r * 5), pygame.SRCALPHA)
    hc = (r * 5) // 2
    pygame.draw.circle(halo, (165, 225, 160, 22), (hc, hc), int(r * 2.3))
    pygame.draw.circle(halo, (195, 240, 180, 40), (hc, hc), int(r * 1.5))
    surface.blit(halo, (cx - hc, cy - hc))

    pygame.draw.circle(surface, (226, 238, 205), (cx, cy), r)
    pygame.draw.circle(surface, (192, 206, 172), (cx - 10, cy - 8), 8)
    pygame.draw.circle(surface, (192, 206, 172), (cx + 12, cy + 6), 6)
    pygame.draw.circle(surface, (192, 206, 172), (cx + 3, cy - 15), 4)

    # Silhouetted bats flying across the moon
    for bx, by, sc in [(cx - 55, cy - 18, 1.0), (cx - 25, cy - 34, 0.8), (cx + 48, cy - 12, 0.9)]:
        w = int(12 * sc)
        h = int(5 * sc)
        pygame.draw.polygon(surface, (18, 18, 32), [
            (bx - w, by), (bx - w // 3, by - h), (bx, by),
            (bx + w // 3, by - h), (bx + w, by), (bx, by + h)
        ])


def _draw_stone_stairs(surface, top_x, top_y, bot_x, bot_y, steps=9, width=46):
    """Connecting stone staircase with wooden handrails between upper and lower tiers."""
    for i in range(steps + 1):
        t = i / steps
        sx = int(top_x + (bot_x - top_x) * t)
        sy = int(top_y + (bot_y - top_y) * t)
        # Step riser & tread
        pygame.draw.rect(surface, (46, 50, 70), (sx - width // 2, sy, width, 10), border_radius=2)
        pygame.draw.rect(surface, (88, 94, 120), (sx - width // 2, sy, width, 6), border_radius=2)
        pygame.draw.line(surface, (124, 132, 162), (sx - width // 2 + 2, sy + 1), (sx + width // 2 - 2, sy + 1), 1)

    # Wooden side rails
    for side in (-1, 1):
        ox = side * (width // 2 + 2)
        pygame.draw.line(surface, (68, 44, 34), (top_x + ox, top_y - 14), (bot_x + ox, bot_y - 14), 3)
        pygame.draw.line(surface, (48, 30, 24), (top_x + ox, top_y - 14), (top_x + ox, top_y + 4), 3)
        pygame.draw.line(surface, (48, 30, 24), (bot_x + ox, bot_y - 14), (bot_x + ox, bot_y + 4), 3)


def _draw_winding_path(surface, points, width=32):
    """Cobblestone dirt pathway connecting houses and staircases."""
    for i in range(len(points) - 1):
        p1, p2 = points[i], points[i + 1]
        pygame.draw.line(surface, (62, 58, 68), p1, p2, width + 6)
        pygame.draw.line(surface, (96, 94, 108), p1, p2, width)
        # Scattered stepping stones along the path
        dist = max(1, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1])))
        for d in range(0, dist, 18):
            t = d / dist
            sx = int(p1[0] + (p2[0] - p1[0]) * t)
            sy = int(p1[1] + (p2[1] - p1[1]) * t)
            pygame.draw.ellipse(surface, (118, 118, 134), (sx - 8, sy - 4, 16, 8))


def _draw_cliff_ridge(surface, ridge_y):
    """Earthy cliff embankment with hanging roots and moss separating upper and lower tiers."""
    cliff_h = 68
    pygame.draw.rect(surface, (44, 30, 28), (0, ridge_y, SCREEN_W, cliff_h))
    # Jagged rocky top lip & moss overhang
    for x in range(0, SCREEN_W, 24):
        shade = ((x * 13) % 16) - 8
        rock_col = (56 + shade, 38 + shade, 34 + shade)
        pygame.draw.polygon(surface, rock_col, [
            (x, ridge_y), (x + 12, ridge_y + 24), (x + 24, ridge_y)
        ])
        # Moss tufts
        if (x // 24) % 3 != 1 and x != 576:
            pygame.draw.ellipse(surface, (48, 76, 44), (x - 4, ridge_y - 4, 28, 10))
        # Hanging gnarled roots
        if (x // 24) % 2 == 0:
            root_len = 22 + (x % 28)
            pygame.draw.lines(surface, (28, 20, 22), False, [
                (x + 10, ridge_y + 4),
                (x + 6, ridge_y + root_len // 2),
                (x + 14, ridge_y + root_len)
            ], 2)


def _build_street_surface():
    """Pre-renders the two-tier haunted neighborhood background."""
    bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()

    # 1. Night sky gradient & stars
    bg.fill((18, 20, 46))
    pygame.draw.rect(bg, (28, 30, 64), (0, int(SCREEN_H * 0.14), SCREEN_W, int(SCREEN_H * 0.22)))
    pygame.draw.rect(bg, (38, 42, 76), (0, int(SCREEN_H * 0.28), SCREEN_W, int(SCREEN_H * 0.22)))

    stars = [
        (45, 55), (120, 32), (210, 74), (315, 42), (430, 68),
        (560, 36), (675, 72), (760, 40), (840, 65), (960, 48)
    ]
    for i, (sx, sy) in enumerate(stars):
        pygame.draw.circle(bg, (235, 240, 255), (sx, sy), 2 if i % 2 == 0 else 1)

    # Full moon in top-right sky
    _draw_full_moon(bg, int(SCREEN_W * 0.87), int(SCREEN_H * 0.20), r=38)

    # 2. Upper Tier Ground (Houses 1-5)
    upper_ground_y = int(SCREEN_H * 0.34)
    ridge_y = int(SCREEN_H * 0.49)
    pygame.draw.rect(bg, (34, 42, 54), (0, upper_ground_y, SCREEN_W, ridge_y - upper_ground_y))

    # Distant spooky trees behind top row
    for tx, ty, sc, fl in [
        (45, upper_ground_y + 20, 0.85, False),
        (260, upper_ground_y + 15, 0.72, True),
        (475, upper_ground_y + 15, 0.75, False),
        (685, upper_ground_y + 15, 0.70, True),
        (965, upper_ground_y + 25, 0.90, True),
    ]:
        _draw_haunted_tree(bg, tx, ty, scale=sc, flip=fl, fog_tint=True)

    # Upper picket fence segments between houses
    _draw_wood_fence(bg, 10, SCREEN_W - 10, upper_ground_y + 18, scale=0.85)

    # Upper winding path & middle fence
    upper_path_y = ridge_y - 24
    _draw_winding_path(bg, [(95, upper_path_y + 8), (220, upper_path_y - 6), (512, upper_path_y - 4), (820, upper_path_y - 6), (920, upper_path_y + 8)], width=28)
    _draw_wood_fence(bg, 360, 650, ridge_y - 18, scale=0.8)

    # 3. Cliff Embankment & Lower Tier Ground (Houses 6-10)
    _draw_cliff_ridge(bg, ridge_y)
    lower_ground_y = ridge_y + 52
    pygame.draw.rect(bg, (30, 38, 48), (0, lower_ground_y, SCREEN_W, SCREEN_H - lower_ground_y))

    # Left & Right Stone Staircases connecting the two tiers
    _draw_stone_stairs(bg, top_x=115, top_y=ridge_y - 6, bot_x=58, bot_y=lower_ground_y + 68, steps=8, width=48)
    _draw_stone_stairs(bg, top_x=885, top_y=ridge_y - 6, bot_x=825, bot_y=lower_ground_y + 68, steps=8, width=48)

    # Lower walkway & foreground picket fence
    lower_walk_y = int(SCREEN_H * 0.82)
    pygame.draw.rect(bg, (52, 56, 76), (0, lower_walk_y, SCREEN_W, 38))
    _draw_wood_fence(bg, 10, SCREEN_W - 10, lower_walk_y + 24, scale=1.0)

    # 4. Streetlamps on both tiers
    for lx in [395, 615, 765]:
        _draw_streetlamp(bg, lx, ridge_y - 10)
    for lx in [395, 615, 765]:
        _draw_streetlamp(bg, lx, lower_walk_y + 22)

    # 5. Tombstones, foreground trees, pumpkins & bottom rooftops
    for tx, ty, st in [(95, ridge_y - 28, 0), (885, ridge_y - 28, 1), (955, lower_walk_y + 12, 0)]:
        _draw_tombstone(bg, tx, ty, style=st)

    _draw_haunted_tree(bg, 42, SCREEN_H - 12, scale=0.88, flip=False, fog_tint=False)
    _draw_haunted_tree(bg, 225, SCREEN_H - 8, scale=0.78, flip=True, fog_tint=False)
    _draw_haunted_tree(bg, 955, SCREEN_H - 12, scale=0.90, flip=True, fog_tint=False)

    for px, py in [(560, ridge_y - 12), (735, ridge_y - 4), (445, lower_walk_y + 12), (735, lower_walk_y + 42)]:
        _draw_pumpkin(bg, px, py, r=8)

    _draw_fg_rooftops(bg)
    _draw_spiderweb(bg, cx=38, cy=38, rings=4, spokes=8)
    _draw_spiderweb(bg, cx=SCREEN_W - 38, cy=38, rings=4, spokes=8)

    return bg


def draw_sky_creatures(surface):
    tick = pygame.time.get_ticks() * 0.06
    w, _ = surface.get_size()

    dragon_x = int((w + 180) - ((tick * 1.4) % (w + 360)))
    dragon_y = 86 + int(math.sin(tick * 0.04) * 12)
    wing_flap = int(math.sin(tick * 0.14) * 16)
    d_col = (14, 12, 28)
    pygame.draw.ellipse(surface, d_col, (dragon_x - 24, dragon_y - 6, 48, 13))
    pygame.draw.polygon(surface, d_col, [(dragon_x - 20, dragon_y - 2), (dragon_x - 42, dragon_y - 12), (dragon_x - 34, dragon_y + 2)])
    pygame.draw.line(surface, d_col, (dragon_x + 22, dragon_y), (dragon_x + 56, dragon_y - 6), 3)
    pygame.draw.polygon(surface, d_col, [(dragon_x + 56, dragon_y - 6), (dragon_x + 64, dragon_y - 11), (dragon_x + 62, dragon_y - 1)])
    pygame.draw.polygon(surface, d_col, [
        (dragon_x - 6, dragon_y - 3),
        (dragon_x + 6, dragon_y - 24 + wing_flap),
        (dragon_x + 24, dragon_y - 12 + wing_flap // 2),
        (dragon_x + 12, dragon_y - 2),
    ])

    bat_anchors = [(210, 108, 0.0), (245, 92, 1.3), (275, 114, 2.5), (540, 82, 0.8), (575, 98, 2.1)]
    for bx0, by0, phase in bat_anchors:
        bx = bx0 + int(math.cos(tick * 0.03 + phase) * 22)
        by = by0 + int(math.sin(tick * 0.05 + phase) * 8)
        flap = int(math.sin(tick * 0.28 + phase) * 5)
        pygame.draw.circle(surface, (18, 16, 34), (bx, by), 2)
        pygame.draw.lines(surface, (18, 16, 34), False, [
            (bx - 9, by - flap), (bx - 4, by - 3), (bx, by), (bx + 4, by - 3), (bx + 9, by - flap)
        ], 2)


# ── Haunted street background (1 blit/frame) ──
def draw_background(surface, scroll_x=0):
    global _STREET_BG
    if _STREET_BG is None:
        _STREET_BG = _build_street_surface()
    # Slow-drifting atmospheric ground mist (mid-street & foreground)
    t_mist = pygame.time.get_ticks() * 0.00045
    w, h = surface.get_size()
    for band_y, band_h, alpha, speed, count in [
        (int(h * 0.36), 44, 24,  1.0, 6),   # Misty glow behind the upper houses
        (int(h * 0.56), 34, 20, -0.7, 7),   # Low fog along the upper sidewalk
        (int(h * 0.77), 54, 34,  0.85, 7),  # Thick foreground graveyard mist
    ]:
        mist_layer = pygame.Surface((w, band_h), pygame.SRCALPHA)
        span = w + 260
        for i in range(count):
            base_x = (i * (span // count) + int(t_mist * 90 * speed)) % span - 130
            wobble_y = int(math.sin(t_mist * 3.0 + i * 1.4) * 4)
            pygame.draw.ellipse(mist_layer, (205, 215, 238, alpha), (base_x, 4 + wobble_y, 240, band_h - 8))
            pygame.draw.ellipse(mist_layer, (225, 232, 250, alpha // 2), (base_x + 35, 10 + wobble_y, 170, band_h - 18))
        surface.blit(mist_layer, (0, band_y))
    surface.blit(_STREET_BG, (0, 0))

    tick = pygame.time.get_ticks() * 0.06
    w, h = surface.get_size()
    horizon_y = int(h * 0.42)
    draw_sky_creatures(surface)

    # 3. Low drifting graveyard ground fog
    fog = pygame.Surface((w, 34), pygame.SRCALPHA)
    for fx in range(-80, w + 80, 140):
        shift = int(math.sin(tick * 0.015 + fx * 0.01) * 18)
        pygame.draw.ellipse(fog, (165, 175, 215, 22), (fx + shift, 4, 180, 26))
    surface.blit(fog, (0, horizon_y + 10))


_MIST_RIBBONS = {}


def _get_mist_ribbon(band_h: int, max_alpha: int) -> pygame.Surface:
    """Pre-renders a horizontally seamless, vertically feathered fog ribbon (2x SCREEN_W)."""
    key = (band_h, max_alpha)
    if key in _MIST_RIBBONS:
        return _MIST_RIBBONS[key]

    tile_w = SCREEN_W * 2
    ribbon = pygame.Surface((tile_w, band_h), pygame.SRCALPHA)
    two_pi = 2.0 * math.pi

    for x in range(tile_w):
        nx = x / tile_w
        density = (
            0.65
            + 0.20 * math.sin(two_pi * 2.0 * nx)
            + 0.15 * math.cos(two_pi * 5.0 * nx + 1.1)
        )
        wave_top = (
            0.14
            + 0.08 * math.sin(two_pi * 3.0 * nx + 0.4)
            + 0.05 * math.cos(two_pi * 7.0 * nx)
        )

        col_a = int(max_alpha * max(0.35, min(1.0, density)))
        top_y = int(band_h * wave_top)
        span_h = max(1, band_h - top_y)

        for y in range(top_y, band_h):
            t = (y - top_y) / span_h
            fade = math.sin(t * math.pi) ** 1.35
            a = int(col_a * fade)
            if a > 0:
                ribbon.set_at((x, y), (230, 238, 255, a))

    _MIST_RIBBONS[key] = ribbon
    return ribbon


def draw_foreground_mist(surface):
    """Visible, continuous dual-layer mist drifting smoothly across the street & graveyard."""
    t = pygame.time.get_ticks() * 0.001
    w, h = surface.get_size()
    tile_w = SCREEN_W * 2

    layers = [
        # (band_y, band_h, max_alpha, speed_px_per_sec)
        (int(h * 0.54), 56, 52, -12.0),  # Continuous street-level mist drifting left
        (int(h * 0.58), 44, 38,   8.0),  # Counter-drifting street wisp
        (int(h * 0.74), 92, 74,  14.0),  # Rich continuous foreground graveyard mist
        (int(h * 0.80), 74, 48,  -9.0),  # Deeper counter-drifting ground veil
    ]

    for band_y, band_h, max_alpha, speed in layers:
        ribbon = _get_mist_ribbon(band_h, max_alpha)
        scroll = int(t * speed) % tile_w
        x0 = -scroll
        surface.blit(ribbon, (x0, band_y))
        if x0 + tile_w < w:
            surface.blit(ribbon, (x0 + tile_w, band_y))

def _draw_level_icon(surface, cx, cy, level_num):
    if level_num == 1:
        pygame.draw.line(surface, (220, 180, 95), (cx - 14, cy - 4), (cx + 14, cy - 4), 2)
        pygame.draw.line(surface, (220, 180, 95), (cx, cy - 8), (cx, cy + 8), 2)
        pygame.draw.line(surface, (220, 180, 95), (cx - 8, cy + 8), (cx + 8, cy + 8), 2)
        pygame.draw.arc(surface, (220, 180, 95), (cx - 19, cy - 2, 10, 8), math.pi, 2 * math.pi, 2)
        pygame.draw.arc(surface, (220, 180, 95), (cx + 9, cy - 2, 10, 8), math.pi, 2 * math.pi, 2)
    elif level_num == 2:
        pygame.draw.rect(surface, (150, 155, 175), (cx - 12, cy - 10, 24, 20), 2)
        pygame.draw.rect(surface, (150, 155, 175), (cx - 7, cy - 5, 14, 10), 2)
        pygame.draw.line(surface, (150, 155, 175), (cx, cy - 10), (cx, cy - 5), 2)
    elif level_num == 3:
        nodes = [(cx - 12, cy - 7), (cx + 12, cy - 7), (cx, cy), (cx - 12, cy + 7), (cx + 12, cy + 7)]
        for nx, ny in nodes:
            if (nx, ny) != (cx, cy):
                pygame.draw.line(surface, (210, 190, 150), (cx, cy), (nx, ny), 2)
        for i, (nx, ny) in enumerate(nodes):
            col = (230, 90, 60) if i % 2 == 0 else (80, 160, 220)
            pygame.draw.circle(surface, col, (nx, ny), 4)
    elif level_num == 4:
        pygame.draw.circle(surface, (160, 165, 185), (cx, cy - 7), 3)
        pygame.draw.line(surface, (160, 165, 185), (cx, cy - 4), (cx - 9, cy + 4), 1)
        pygame.draw.line(surface, (160, 165, 185), (cx, cy - 4), (cx + 9, cy + 4), 1)
        pygame.draw.rect(surface, (160, 165, 185), (cx - 13, cy + 4, 8, 5))
        pygame.draw.rect(surface, (160, 165, 185), (cx + 5, cy + 4, 8, 5))
    else:
        pygame.draw.polygon(surface, (150, 120, 160), [(cx - 14, cy + 4), (cx - 8, cy - 5), (cx, cy + 1), (cx + 8, cy - 5), (cx + 14, cy + 4)])


def _draw_padlock(surface, cx, cy):
    pygame.draw.arc(surface, (200, 205, 215), (cx - 6, cy - 12, 12, 12), 0, math.pi, 2)
    pygame.draw.rect(surface, (235, 180, 50), (cx - 8, cy - 6, 16, 13), border_radius=2)
    pygame.draw.rect(surface, (185, 135, 30), (cx - 8, cy - 6, 16, 13), 1, border_radius=2)
    pygame.draw.circle(surface, (40, 30, 20), (cx, cy), 2)


def _draw_fg_rooftops(surface):
    """3D perspective foreground rooftops along the bottom edge for depth."""
    roofs = [
        (335, SCREEN_H + 10, 175, 78, (108, 64, 58), (74, 42, 40)),
        (765, SCREEN_H + 12, 185, 82, (62, 68, 98),  (42, 46, 70)),
    ]
    for cx, base_y, half_w, h, left_col, right_col in roofs:
        peak = (cx, base_y - h)
        left_pt = (cx - half_w, base_y)
        right_pt = (cx + half_w, base_y)
        pygame.draw.polygon(surface, left_col, [left_pt, peak, (cx, base_y)])
        pygame.draw.polygon(surface, right_col, [(cx, base_y), peak, right_pt])
        # Roof shingle lines & ridge highlight
        pygame.draw.line(surface, (145, 110, 105), peak, (cx, base_y), 3)
        pygame.draw.line(surface, (24, 22, 34), left_pt, peak, 2)
        pygame.draw.line(surface, (24, 22, 34), peak, right_pt, 2)


def _build_street_surface():
    """Pre-renders the 3D-layered Halloween street background once."""
    bg = pygame.Surface((SCREEN_W, SCREEN_H)).convert()

    # 1. Layered twilight sky gradient + mist bands
    bg.fill((18, 20, 46))
    pygame.draw.rect(bg, (28, 30, 64), (0, int(SCREEN_H * 0.14), SCREEN_W, int(SCREEN_H * 0.24)))
    pygame.draw.rect(bg, (42, 46, 84), (0, int(SCREEN_H * 0.28), SCREEN_W, int(SCREEN_H * 0.20)))

    # Twinkling stars
    stars = [
        (45, 55), (95, 28), (155, 72), (235, 38), (310, 82), (420, 48),
        (560, 75), (675, 42), (760, 88), (850, 32), (930, 68), (985, 45)
    ]
    for i, (sx, sy) in enumerate(stars):
        pygame.draw.circle(bg, (235, 240, 255), (sx, sy), 2 if i % 2 == 0 else 1)
        if i % 3 == 0:
            pygame.draw.line(bg, (200, 210, 255), (sx - 4, sy), (sx + 4, sy), 1)
            pygame.draw.line(bg, (200, 210, 255), (sx, sy - 4), (sx, sy + 4), 1)

   # Full moon & distant Gothic castle/clocktower silhouette on the ridge
    _draw_full_moon(bg, int(SCREEN_W * 0.88), int(SCREEN_H * 0.16), r=34)

    horizon_y = int(SCREEN_H * 0.42)
    castle_col = (22, 20, 44)
    spire_col  = (28, 26, 56)
    cx = int(SCREEN_W * 0.76)
    pygame.draw.rect(bg, castle_col, (cx - 65, horizon_y - 68, 130, 72))
    for bx in range(cx - 65, cx + 65, 16):
        pygame.draw.rect(bg, castle_col, (bx, horizon_y - 78, 10, 12))
    pygame.draw.rect(bg, spire_col, (cx - 18, horizon_y - 122, 36, 125))
    pygame.draw.polygon(bg, spire_col, [
        (cx - 24, horizon_y - 122), (cx, horizon_y - 170), (cx + 24, horizon_y - 122)
    ])
    pygame.draw.rect(bg, (255, 180, 60), (cx - 6, horizon_y - 106, 12, 18), border_top_left_radius=6, border_top_right_radius=6)
    pygame.draw.rect(bg, castle_col, (cx + 48, horizon_y - 96, 24, 98))
    pygame.draw.polygon(bg, castle_col, [
        (cx + 44, horizon_y - 96), (cx + 60, horizon_y - 128), (cx + 76, horizon_y - 96)
    ])
    
    # 2. Misty graveyard & distant gnarled trees behind the main houses
    ground_y = int(SCREEN_H * 0.42)
    pygame.draw.rect(bg, (30, 35, 58), (0, ground_y, SCREEN_W, SCREEN_H - ground_y))

    for tx, ty, sc, fl in [
        (32,  ground_y + 78, 0.92, False),
        (248, ground_y + 62, 0.78, True),
        (445, ground_y + 56, 0.72, False),
        (652, ground_y + 66, 0.85, True),
        (835, ground_y + 62, 0.76, False),
        (995, ground_y + 82, 0.95, True),
    ]:
        _draw_haunted_tree(bg, tx, ty, scale=sc, flip=fl, fog_tint=True)

    fog_band = pygame.Surface((SCREEN_W, 75), pygame.SRCALPHA)
    pygame.draw.rect(fog_band, (75, 82, 125, 36), (0, 0, SCREEN_W, 75))
    bg.blit(fog_band, (0, ground_y + 18))

    # 3. Sidewalks, 3D stone curbs, and textured cobblestone road (lower middle)
    road_y = int(SCREEN_H * 0.62)
    road_h = int(SCREEN_H * 0.13)

    top_sw_y = road_y - 16
    bot_sw_y = road_y + road_h
    pygame.draw.rect(bg, (94, 98, 126), (0, top_sw_y, SCREEN_W, 16))
    pygame.draw.rect(bg, (84, 88, 116), (0, bot_sw_y, SCREEN_W, 16))
    pygame.draw.line(bg, (128, 134, 166), (0, top_sw_y), (SCREEN_W, top_sw_y), 2)
    pygame.draw.line(bg, (118, 124, 156), (0, bot_sw_y), (SCREEN_W, bot_sw_y), 2)
    for sx in range(0, SCREEN_W, 38):
        pygame.draw.line(bg, (66, 70, 94), (sx, top_sw_y), (sx, road_y), 1)
        pygame.draw.line(bg, (60, 64, 88), (sx + 18, bot_sw_y), (sx + 18, bot_sw_y + 16), 1)

    # 3D beveled stone curbs
    pygame.draw.rect(bg, (44, 47, 70), (0, road_y - 3, SCREEN_W, 4))
    pygame.draw.rect(bg, (112, 118, 148), (0, bot_sw_y - 2, SCREEN_W, 3))

    # Cobblestone road surface
    pygame.draw.rect(bg, (48, 51, 74), (0, road_y + 1, SCREEN_W, road_h - 3))
    pygame.draw.rect(bg, (38, 41, 62), (0, road_y + 1, SCREEN_W, 10))

    for row_i, cy in enumerate(range(road_y + 14, road_y + road_h - 8, 14)):
        offset = (row_i % 2) * 16
        for cx in range(12 + offset, SCREEN_W - 12, 32):
            shade = ((cx * 7 + cy * 13) % 14) - 7
            stone_col = (54 + shade, 58 + shade, 84 + shade)
            pygame.draw.rect(bg, stone_col, (cx, cy, 22, 8), border_radius=3)
            pygame.draw.line(bg, (68, 72, 100), (cx + 2, cy + 1), (cx + 19, cy + 1), 1)

    # 4. Picket fences (gapped at house walkways on upper side + foreground fence)
    fence_y = top_sw_y - 21
    for seg_x1, seg_x2 in [(6, 98), (138, 252), (292, 406), (446, 560), (600, 714), (754, 868), (908, SCREEN_W - 6)]:
        _draw_wood_fence(bg, seg_x1, seg_x2, fence_y, scale=1.0)

    fg_y = bot_sw_y + 16
    pygame.draw.rect(bg, (24, 26, 44), (0, fg_y, SCREEN_W, SCREEN_H - fg_y))
    _draw_wood_fence(bg, 10, SCREEN_W - 10, fg_y + 6, scale=1.05)

    # 5. Path guide arrows are drawn DYNAMICALLY in main._draw_world
    #    (house positions are shuffled each game, so static arrows
    #     would point at the wrong houses).

    # 6. Victorian streetlamps along upper & lower sidewalks
    for lx in [195, 395, 595, 795]:
        _draw_streetlamp(bg, lx, top_sw_y + 6)
    for lx in [395, 620, 775]:
        _draw_streetlamp(bg, lx, fg_y + 26)

    # 7. Foreground haunted trees, tombstones, pumpkins & 3D bottom rooftops
    _draw_haunted_tree(bg, 68,  SCREEN_H - 6, scale=0.88, flip=False, fog_tint=False)
    _draw_haunted_tree(bg, 235, SCREEN_H - 4, scale=0.82, flip=True,  fog_tint=False)
    _draw_haunted_tree(bg, 955, SCREEN_H - 6, scale=0.90, flip=True,  fog_tint=False)

    _draw_background_manor_towers(bg, ground_y + 38)

    for tx, ty, st in [(112, SCREEN_H - 12, 0), (156, SCREEN_H - 18, 1), (485, fg_y + 34, 1), (705, SCREEN_H - 12, 0)]:
        _draw_tombstone(bg, tx, ty, style=st)

    for px, py in [(45, top_sw_y + 2), (235, top_sw_y + 4), (470, top_sw_y + 4), (745, top_sw_y + 4), (565, fg_y + 22), (745, fg_y + 42)]:
        _draw_pumpkin(bg, px, py, r=8)

    # 3D foreground rooftops peeking from bottom edge
    _draw_fg_rooftops(bg)

    # Spiderwebs
    _draw_spiderweb(bg, cx=38,            cy=38,            rings=4, spokes=8)
    _draw_spiderweb(bg, cx=SCREEN_W - 38, cy=38,            rings=4, spokes=8)
    _draw_spiderweb(bg, cx=395,           cy=top_sw_y - 52, rings=3, spokes=7,
                    color=(160, 165, 180), alpha=100)

    return bg


def _house_pumpkin_positions(level_num, ox, width, wall_bot):
    pumpkins = [(ox + 10, wall_bot - 3, 6), (ox + width - 11, wall_bot - 3, 7)]
    if level_num in (1, 5, 10):
        pumpkins.append((ox + 25, wall_bot + 2, 5))
    elif level_num in (3, 6, 9):
        pumpkins.append((ox + width - 25, wall_bot + 2, 5))
    return pumpkins


def _render_house_to_surface(subject, visited, level_num, locked, is_boss, door_open=False):
    """Renders a coherent 3D haunted Victorian house with properly fitted door & porch stairs."""
    _ensure_caches()
    w = 136
    h = 108
    depth_x = 18   # 3D side-wall horizontal extrusion
    depth_y = -10  # 3D perspective upward tilt

    ox, oy = 18, 56
    surf = pygame.Surface((w + 54, h + 148), pygame.SRCALPHA)

    palettes = {
        1:  ((126, 84, 74),  (86, 48, 46),  (158, 112, 98),  True),
        2:  ((122, 96, 76),  (82, 56, 44),  (154, 124, 98),  True),
        3:  ((118, 84, 72),  (78, 48, 42),  (148, 110, 94),  True),
        4:  ((74, 88, 118),  (46, 56, 82),  (102, 118, 152), True),
        5:  ((116, 72, 94),  (76, 42, 60),  (146, 98, 122),  True),
        6:  ((68, 104, 84),  (42, 68, 54),  (94, 136, 112),  True),
        7:  ((32, 114, 58),  (20, 74, 38),  (54, 148, 84),   True),
        8:  ((32, 108, 168), (22, 68, 114), (58, 142, 206),  True),
        9:  ((176, 48, 92),  (118, 28, 60), (212, 74, 122),  True),
        10: ((188, 124, 36), (126, 78, 22), (222, 156, 58),  True),
    }
    wall_col, roof_col, trim_col, lit = palettes.get(
        level_num, (subject["color"], (50, 40, 60), (90, 80, 105), True)
    )
    if visited:
        wall_col = tuple(max(25, c - 24) for c in wall_col)
        roof_col = tuple(max(18, c - 18) for c in roof_col)

    wall_dark  = tuple(max(15, c - 28) for c in wall_col)
    wall_side  = tuple(max(12, c - 42) for c in wall_col)
    wall_light = tuple(min(255, c + 18) for c in wall_col)
    roof_dark  = tuple(max(12, c - 22) for c in roof_col)
    roof_side  = tuple(max(10, c - 36) for c in roof_col)
    roof_light = tuple(min(255, c + 24) for c in roof_col)

    wall_top = oy + 55
    wall_bot = wall_top + h

    # 0. Ground contact shadow under house + 3D side return
    shadow_pts = [
        (ox - 6, wall_bot + 16),
        (ox + w + 4, wall_bot + 16),
        (ox + w + depth_x + 8, wall_bot + depth_y + 10),
        (ox + depth_x, wall_bot + depth_y + 10),
    ]
    pygame.draw.polygon(surf, (10, 8, 22, 115), shadow_pts)

    # 1. Integrated brick chimney rising cleanly out of the roof slope
    chim_x = ox + w - 34 if level_num % 2 == 1 else ox + 20
    pygame.draw.rect(surf, (88, 52, 54), (chim_x, oy + 6, 16, 34))
    for row in range(3):
        brick_y = oy + 12 + row * 9
        pygame.draw.line(surf, (126, 78, 70), (chim_x + 2, brick_y), (chim_x + 14, brick_y), 1)
        if row < 2:
            seam_x = chim_x + (5 if row % 2 else 10)
            pygame.draw.line(surf, (58, 34, 38), (seam_x, brick_y), (seam_x, brick_y + 8), 1)
    pygame.draw.polygon(surf, (58, 32, 36), [
        (chim_x + 16, oy + 6), (chim_x + 22, oy + 2),
        (chim_x + 22, oy + 36), (chim_x + 16, oy + 40)
    ])
    pygame.draw.rect(surf, (62, 34, 38), (chim_x - 2, oy + 4, 20, 5))

    # 2. 3D Right Side Wall (extruded in shadow for depth)
    side_wall_pts = [
        (ox + w, wall_top),
        (ox + w + depth_x, wall_top + depth_y),
        (ox + w + depth_x, wall_bot + depth_y),
        (ox + w, wall_bot),
    ]
    pygame.draw.polygon(surf, wall_side, side_wall_pts)
    for sy_line in range(wall_top + 10, wall_bot - 8, 10):
        pygame.draw.line(
            surf, tuple(max(8, c - 16) for c in wall_side),
            (ox + w, sy_line), (ox + w + depth_x, sy_line + depth_y), 1
        )
    pygame.draw.polygon(surf, (44, 48, 66), [
        (ox + w, wall_bot - 10),
        (ox + w + depth_x, wall_bot - 10 + depth_y),
        (ox + w + depth_x, wall_bot + depth_y),
        (ox + w, wall_bot),
    ])
    pygame.draw.polygon(surf, (22, 20, 32), side_wall_pts, 2)

    # 3. Main front wall + horizontal clapboard siding + stone foundation base
    pygame.draw.rect(surf, wall_col, (ox, wall_top, w, h))
    for sy_line in range(wall_top + 8, wall_bot - 10, 8):
        pygame.draw.line(surf, wall_dark, (ox + 2, sy_line), (ox + w - 2, sy_line), 1)
        pygame.draw.line(surf, wall_light, (ox + 2, sy_line + 1), (ox + w - 2, sy_line + 1), 1)

    pygame.draw.rect(surf, trim_col, (ox, wall_top, 5, h))
    pygame.draw.rect(surf, trim_col, (ox + w - 5, wall_top, 5, h))

    pygame.draw.rect(surf, (66, 70, 92), (ox - 2, wall_bot - 10, w + 4, 10))
    for bx in range(ox, ox + w, 14):
        pygame.draw.line(surf, (44, 48, 66), (bx, wall_bot - 10), (bx, wall_bot), 1)
    for row in range(2):
        brick_y = wall_bot - 7 + row * 5
        pygame.draw.line(surf, (94, 99, 122), (ox - 1, brick_y), (ox + w + 1, brick_y), 1)

    pygame.draw.rect(surf, (20, 16, 28), (ox, wall_top, w, 6))
    pygame.draw.rect(surf, (28, 24, 38), (ox, wall_top, w, h), 2)

    # 4. Continuous 3D Pitched Roof (Side Roof Slope + Front Gable)
    peak = (ox + w // 2, oy)
    back_peak = (ox + w // 2 + depth_x, oy + depth_y)
    left_eave = (ox - 12, wall_top + 2)
    right_eave = (ox + w + 12, wall_top + 2)
    back_right_eave = (ox + w + 12 + depth_x, wall_top + 2 + depth_y)

    side_roof_pts = [peak, back_peak, back_right_eave, right_eave]
    pygame.draw.polygon(surf, roof_side, side_roof_pts)
    for row in range(1, 5):
        t = row / 5.0
        p_start = (int(peak[0] + (right_eave[0] - peak[0]) * t), int(peak[1] + (right_eave[1] - peak[1]) * t))
        p_end   = (int(back_peak[0] + (back_right_eave[0] - back_peak[0]) * t), int(back_peak[1] + (back_right_eave[1] - back_peak[1]) * t))
        pygame.draw.line(surf, tuple(max(8, c - 18) for c in roof_side), p_start, p_end, 1)
    pygame.draw.polygon(surf, (22, 18, 30), side_roof_pts, 2)

    pygame.draw.polygon(surf, roof_col, [left_eave, peak, right_eave])
    roof_h = (wall_top + 2) - oy
    for row in range(1, 6):
        t = row / 6.0
        ry = int(oy + t * roof_h)
        half_span = int(t * (w // 2 + 10))
        lx_r = ox + w // 2 - half_span
        rx_r = ox + w // 2 + half_span
        pygame.draw.line(surf, roof_dark, (lx_r, ry), (rx_r, ry), 1)
        for sx_tick in range(lx_r + 6, rx_r - 4, 10):
            pygame.draw.line(surf, roof_dark, (sx_tick, ry - 6), (sx_tick, ry), 1)
            if (sx_tick // 10 + row + level_num) % 2 == 0:
                pygame.draw.line(surf, roof_light, (sx_tick + 3, ry - 3), (sx_tick + 3, ry), 1)

    pygame.draw.line(surf, roof_light, left_eave, peak, 3)
    pygame.draw.line(surf, roof_light, peak, right_eave, 3)
    pygame.draw.line(surf, (24, 20, 32), (left_eave[0], left_eave[1] + 2), (peak[0], peak[1] + 2), 2)
    pygame.draw.line(surf, (24, 20, 32), (peak[0], peak[1] + 2), (right_eave[0], right_eave[1] + 2), 2)
    pygame.draw.circle(surf, trim_col, (peak[0], peak[1] - 1), 3)

    # Bunting follows both roof slopes, with a different crooked finial on each third house.
    bunting = ((255, 142, 45), (156, 100, 206), (255, 207, 85))
    for endpoint in (left_eave, right_eave):
        for flag_index, amount in enumerate((0.26, 0.48, 0.70)):
            px = int(peak[0] + (endpoint[0] - peak[0]) * amount)
            py = int(peak[1] + (endpoint[1] - peak[1]) * amount)
            pygame.draw.line(surf, (52, 38, 58), (px, py), (px, py + 7), 1)
            pygame.draw.polygon(surf, bunting[flag_index],
                                [(px - 3, py + 1), (px + 4, py + 2), (px, py + 8)])
    if level_num in (3, 6, 9):
        finial_x = peak[0] + (7 if level_num == 3 else -7)
        lean = 3 if level_num != 6 else -3
        pygame.draw.line(surf, (44, 36, 58), (finial_x, oy + 9), (finial_x + lean, oy - 11), 3)
        pygame.draw.polygon(surf, trim_col, [
            (finial_x + lean - 6, oy - 10), (finial_x + lean, oy - 19),
            (finial_x + lean + 6, oy - 10),
        ])
    elif level_num in (2, 5, 8):
        dormer_x, dormer_y = ox + 32, oy + 28
        pygame.draw.rect(surf, roof_dark, (dormer_x, dormer_y, 20, 18))
        pygame.draw.polygon(surf, roof_light, [
            (dormer_x - 3, dormer_y + 2), (dormer_x + 10, dormer_y - 10),
            (dormer_x + 23, dormer_y + 2),
        ])
        pygame.draw.rect(surf, (255, 204, 102), (dormer_x + 7, dormer_y + 6, 7, 10))
        pygame.draw.line(surf, (38, 31, 48), (dormer_x + 10, dormer_y + 6),
                         (dormer_x + 10, dormer_y + 16), 1)

    # 5. Attic round window
    win_glow = (255, 218, 95) if lit else (32, 36, 52)
    attic_y = oy + 33
    pygame.draw.circle(surf, (255, 190, 65, 55), (ox + w // 2, attic_y), 14)
    pygame.draw.circle(surf, win_glow, (ox + w // 2, attic_y), 10)
    pygame.draw.circle(surf, (36, 30, 42), (ox + w // 2, attic_y), 10, 2)
    pygame.draw.line(surf, (36, 30, 42), (ox + w // 2, attic_y - 10), (ox + w // 2, attic_y + 10), 2)
    pygame.draw.line(surf, (36, 30, 42), (ox + w // 2 - 10, attic_y), (ox + w // 2 + 10, attic_y), 2)

    # 6. Ornate front door (exact door frame dimensions whether open or closed)
    door_w, door_h = 30, 40
    porch_top_y = wall_bot - 4
    dx = ox + w // 2 - door_w // 2
    dy = porch_top_y - door_h

    # Outer wooden doorframe trim
    pygame.draw.rect(
        surf, trim_col, (dx - 3, dy - 3, door_w + 6, door_h + 3),
        border_top_left_radius=4, border_top_right_radius=4
    )

    if door_open and not locked:
        # Warm glowing interior strictly inside the exact (dx, dy, door_w, door_h) opening
        pygame.draw.rect(surf, (255, 198, 86), (dx, dy, door_w, door_h))
        pygame.draw.rect(surf, (255, 232, 155), (dx + 4, dy + 4, door_w - 8, door_h - 4))
        # Subtle warm light spill onto the top porch step only
        pygame.draw.polygon(
            surf, (255, 218, 125, 150),
            [(dx, porch_top_y), (dx + door_w, porch_top_y),
             (dx + door_w + 5, porch_top_y + 6), (dx - 5, porch_top_y + 6)]
        )
        # Hinged wooden door leaf swung inward on the left side of the exact frame
        leaf_pts = [
            (dx, dy),
            (dx + 10, dy + 3),
            (dx + 10, porch_top_y - 2),
            (dx, porch_top_y),
        ]
        pygame.draw.polygon(surf, (78, 46, 38), leaf_pts)
        pygame.draw.polygon(surf, (36, 24, 30), leaf_pts, 1)
        pygame.draw.circle(surf, (245, 200, 75), (dx + 8, dy + door_h // 2), 2)
    else:
        pygame.draw.rect(surf, (68, 44, 40), (dx, dy, door_w, door_h))
        pygame.draw.rect(surf, (48, 30, 28), (dx + 5, dy + 5, door_w - 10, 13), 1)
        pygame.draw.rect(surf, (48, 30, 28), (dx + 5, dy + 22, door_w - 10, 13), 1)
        pygame.draw.circle(surf, (235, 190, 65), (dx + door_w - 6, dy + 21), 2)

    pygame.draw.rect(surf, (28, 24, 36), (dx, dy, door_w, door_h), 2)
    pygame.draw.circle(surf, (214, 174, 76), (dx + door_w - 8, dy + 20), 4, 1)
    pygame.draw.circle(surf, (245, 212, 130), (dx + door_w - 8, dy + 20), 1)

    # A small iron-and-glass porch lantern sits beside the unchanged door opening.
    lamp_x, lamp_y = dx - 7, dy + 11
    pygame.draw.line(surf, (42, 34, 42), (lamp_x + 2, lamp_y - 4), (lamp_x, lamp_y - 8), 2)
    pygame.draw.polygon(surf, (34, 29, 42), [
        (lamp_x - 4, lamp_y - 5), (lamp_x + 4, lamp_y - 5),
        (lamp_x + 3, lamp_y + 5), (lamp_x - 3, lamp_y + 5),
    ])
    pygame.draw.rect(surf, (255, 190, 73), (lamp_x - 2, lamp_y - 3, 4, 6))
    pygame.draw.polygon(surf, (34, 29, 42), [
        (lamp_x - 5, lamp_y - 5), (lamp_x + 5, lamp_y - 5),
        (lamp_x, lamp_y - 9),
    ])
    pygame.draw.line(surf, (22, 20, 32), (lamp_x - 5, lamp_y + 6), (lamp_x + 5, lamp_y + 6), 2)

    # 7. 3D Stepped Front Porch Stairs + Handrails
    stair_cx = ox + w // 2
    num_steps = 4
    for s_idx in range(num_steps):
        sw = 46 + s_idx * 4
        sy = porch_top_y + s_idx * 5
        sx = stair_cx - sw // 2
        pygame.draw.rect(surf, (58, 62, 84), (sx, sy, sw, 5))
        pygame.draw.rect(surf, (112, 118, 148), (sx, sy, sw, 2))
        pygame.draw.rect(surf, (32, 34, 48), (sx, sy, sw, 5), 1)

    for side in (-1, 1):
        top_post = (stair_cx + side * 23, porch_top_y - 12)
        bot_post = (stair_cx + side * 29, porch_top_y + num_steps * 5 - 10)
        pygame.draw.line(surf, (46, 30, 26), top_post, (top_post[0], porch_top_y + 2), 3)
        pygame.draw.line(surf, (46, 30, 26), bot_post, (bot_post[0], porch_top_y + num_steps * 5), 3)
        pygame.draw.line(surf, (118, 78, 56), top_post, bot_post, 3)
        pygame.draw.circle(surf, (155, 108, 76), top_post, 2)
        pygame.draw.circle(surf, (155, 108, 76), bot_post, 2)

    # 8. Recessed Mullioned Windows with wooden shutters & sills
    for wx in [ox + 16, ox + w - 42]:
        wy = dy + 2
        pygame.draw.rect(surf, roof_dark, (wx - 6, wy, 5, 28))
        pygame.draw.rect(surf, roof_dark, (wx + 27, wy, 5, 28))
        pygame.draw.rect(surf, (24, 20, 32), (wx - 2, wy - 2, 30, 32))
        pygame.draw.rect(surf, win_glow, (wx, wy, 26, 28))
        pygame.draw.rect(surf, (255, 245, 180), (wx + 3, wy + 3, 8, 9))
        pygame.draw.rect(surf, (36, 30, 42), (wx, wy, 26, 28), 2)
        pygame.draw.line(surf, (36, 30, 42), (wx + 13, wy), (wx + 13, wy + 28), 2)
        pygame.draw.line(surf, (36, 30, 42), (wx, wy + 14), (wx + 26, wy + 14), 2)
        pygame.draw.rect(surf, trim_col, (wx - 3, wy + 28, 32, 4))
        pygame.draw.arc(surf, trim_col, (wx - 3, wy - 9, 32, 20), math.pi, math.tau, 2)
        pygame.draw.circle(surf, (188, 151, 92), (wx - 3, wy + 7), 1)
        pygame.draw.circle(surf, (188, 151, 92), (wx + 29, wy + 7), 1)

    # Tiny silhouettes in selected lit windows: cat ears, a witch hat, or a maths sigil.
    silhouette_x = ox + (22 if level_num % 2 else w - 35)
    silhouette_y = dy + 19
    if level_num in (1, 6):
        pygame.draw.circle(surf, (38, 29, 42), (silhouette_x + 9, silhouette_y + 3), 5)
        pygame.draw.polygon(surf, (38, 29, 42), [
            (silhouette_x + 4, silhouette_y), (silhouette_x + 5, silhouette_y - 5),
            (silhouette_x + 8, silhouette_y - 1), (silhouette_x + 12, silhouette_y - 5),
            (silhouette_x + 14, silhouette_y + 1),
        ])
    elif level_num in (3, 8):
        pygame.draw.polygon(surf, (38, 29, 42), [
            (silhouette_x + 2, silhouette_y + 3), (silhouette_x + 10, silhouette_y - 5),
            (silhouette_x + 17, silhouette_y + 3),
        ])
        pygame.draw.line(surf, (38, 29, 42), (silhouette_x + 5, silhouette_y + 4),
                         (silhouette_x + 14, silhouette_y + 4), 2)
    else:
        pygame.draw.line(surf, (75, 58, 65), (silhouette_x + 5, silhouette_y - 3),
                         (silhouette_x + 13, silhouette_y + 5), 1)
        pygame.draw.line(surf, (75, 58, 65), (silhouette_x + 5, silhouette_y + 5),
                         (silhouette_x + 13, silhouette_y - 3), 1)

    if level_num in (2, 5):
        pygame.draw.line(surf, (210, 215, 230, 130), (ox + w - 5, wall_top + 5), (ox + w - 20, wall_top + 5), 1)
        pygame.draw.line(surf, (210, 215, 230, 130), (ox + w - 5, wall_top + 5), (ox + w - 5, wall_top + 20), 1)
        pygame.draw.arc(surf, (210, 215, 230, 130), (ox + w - 23, wall_top - 13, 36, 36), math.pi, 1.5 * math.pi, 1)

    if level_num in (7, 10):
        bx = ox + w - 44
        by = dy + 6
        pygame.draw.line(surf, (118, 78, 48), (bx - 2, by + 4), (bx + 30, by + 9), 4)
        pygame.draw.line(surf, (96, 62, 38), (bx - 2, by + 18), (bx + 30, by + 13), 4)

    for pumpkin_x, pumpkin_y, pumpkin_r in _house_pumpkin_positions(level_num, ox, w, wall_bot):
        _draw_pumpkin(surf, pumpkin_x, pumpkin_y, r=pumpkin_r)

    # ── Unique Haunted Details per House (webs, boards, bushes, tombs, crooked signs) ──
    # A. Hanging corner & eave spiderwebs
    if level_num in (1, 2, 5, 6, 8, 10):
        web_x = ox + w - 4 if level_num % 2 == 0 else ox + 4
        dir_w = -1 if level_num % 2 == 0 else 1
        pygame.draw.line(surf, (215, 220, 235, 145), (web_x, wall_top + 4), (web_x + dir_w * 20, wall_top + 4), 1)
        pygame.draw.line(surf, (215, 220, 235, 145), (web_x, wall_top + 4), (web_x, wall_top + 24), 1)
        pygame.draw.line(surf, (215, 220, 235, 145), (web_x, wall_top + 4), (web_x + dir_w * 15, wall_top + 19), 1)
        for r_w in (9, 16):
            rect_w = (web_x - r_w, wall_top + 4 - r_w, r_w * 2, r_w * 2)
            a1, a2 = (math.pi, 1.5 * math.pi) if dir_w == -1 else (1.5 * math.pi, 2 * math.pi)
            pygame.draw.arc(surf, (215, 220, 235, 140), rect_w, a1, a2, 1)

    # B. Crooked / broken wooden shutters on select houses
    if level_num in (2, 4, 7, 9):
        sh_x = ox + 10 if level_num in (2, 7) else ox + w - 15
        sh_y = dy + 4
        pygame.draw.polygon(surf, roof_dark, [
            (sh_x, sh_y), (sh_x + 5, sh_y + 1), (sh_x + 9, sh_y + 28), (sh_x + 4, sh_y + 27)
        ])

    # C. Nailed wooden planks across windows or doors
    if level_num in (7, 8, 10):
        bx = ox + w - 44 if level_num != 8 else ox + 14
        by = dy + 5
        pygame.draw.line(surf, (124, 82, 50), (bx - 2, by + 5), (bx + 30, by + 10), 4)
        pygame.draw.line(surf, (98, 62, 38), (bx - 2, by + 19), (bx + 30, by + 14), 4)
        for nx_b, ny_b in [(bx + 2, by + 6), (bx + 26, by + 9), (bx + 2, by + 18), (bx + 26, by + 15)]:
            pygame.draw.circle(surf, (35, 30, 34), (nx_b, ny_b), 1)

    if level_num in (4, 9) and not door_open:
        # Boarded front door planks
        pygame.draw.line(surf, (122, 80, 48), (dx - 2, dy + 12), (dx + door_w + 2, dy + 16), 4)
        pygame.draw.line(surf, (96, 60, 36), (dx - 2, dy + 28), (dx + door_w + 2, dy + 24), 4)

    # D. Dark, charred/burned dead shrubs flanking the porch
    if level_num in (1, 3, 5, 6, 8):
        bush_x = ox + 8 if level_num % 2 == 1 else ox + w - 22
        for bx_o, by_o, br, bcol in [
            (0,  0,  9, (22, 20, 26)),
            (8, -2,  8, (32, 29, 36)),
            (15, 1,  7, (18, 16, 22)),
        ]:
            pygame.draw.circle(surf, bcol, (bush_x + bx_o, wall_bot - 4 + by_o), br)
            pygame.draw.circle(surf, (10, 9, 14), (bush_x + bx_o, wall_bot - 4 + by_o), br, 1)

    # E. Mini yard tombstones & crooked wooden warning signs
    if level_num in (1, 6, 10):
        tx_m = ox - 4 if level_num != 10 else ox + w + 2
        ty_m = wall_bot + 2
        pygame.draw.rect(surf, (66, 72, 98), (tx_m - 6, ty_m - 14, 12, 15), border_top_left_radius=5, border_top_right_radius=5)
        pygame.draw.rect(surf, (38, 42, 60), (tx_m - 6, ty_m - 14, 12, 15), 1, border_top_left_radius=5, border_top_right_radius=5)
        pygame.draw.line(surf, (42, 46, 66), (tx_m, ty_m - 10), (tx_m, ty_m - 3), 1)
        pygame.draw.line(surf, (42, 46, 66), (tx_m - 3, ty_m - 7), (tx_m + 3, ty_m - 7), 1)

    if level_num in (3, 7):
        # Crooked wooden yard sign ("BEWARE" / skull marker)
        sx_w = ox + w - 12 if level_num == 3 else ox + 10
        sy_w = wall_bot - 14
        pygame.draw.line(surf, (68, 42, 28), (sx_w, sy_w), (sx_w - 2, sy_w + 16), 3)
        sign_pts = [(sx_w - 11, sy_w - 4), (sx_w + 11, sy_w - 7), (sx_w + 12, sy_w + 2), (sx_w - 10, sy_w + 5)]
        pygame.draw.polygon(surf, (118, 74, 46), sign_pts)
        pygame.draw.polygon(surf, (42, 26, 20), sign_pts, 1)

    # 9. Planked wooden signboard
    sign_w, sign_h = w - 16, 40
    sx, sy = ox + 8, wall_top + 7
    pygame.draw.rect(surf, (28, 18, 16), (sx + 2, sy + 2, sign_w, sign_h), border_radius=3)
    pygame.draw.rect(surf, (112, 68, 46), (sx, sy, sign_w, sign_h), border_radius=3)
    pygame.draw.line(surf, (78, 46, 32), (sx + 2, sy + sign_h // 2), (sx + sign_w - 2, sy + sign_h // 2), 1)
    pygame.draw.rect(surf, (42, 26, 22), (sx, sy, sign_w, sign_h), 2, border_radius=3)
    for nx, ny in [(sx + 4, sy + 4), (sx + sign_w - 5, sy + 4), (sx + 4, sy + sign_h - 5), (sx + sign_w - 5, sy + sign_h - 5)]:
        pygame.draw.circle(surf, (35, 30, 34), (nx, ny), 1)

    # ── Sign text: auto-fit so both lines stay inside the sign board ──
    _ensure_caches()
    max_text_w = sign_w - 8   # 4 px margin each side

    def _fit_font(text, max_w, max_size=11):
        for sz in range(max_size, 6, -1):
            f = get_font(sz, bold=True)
            if f.size(text)[0] <= max_w:
                return f
        return get_font(6, bold=True)

    level_line  = f"Niveau {level_num} :"
    label_line  = subject["label"]
    font_level  = _fit_font(level_line, max_text_w, 11)
    font_label  = _fit_font(label_line, max_text_w, 11)

    # Vertically centre both lines inside the 40 px sign
    total_text_h = font_level.get_linesize() + font_label.get_linesize()
    line1_y = sy + (sign_h - total_text_h) // 2 + font_level.get_linesize() // 2
    line2_y = line1_y + font_level.get_linesize()
    draw_text(surf, level_line, sx + sign_w // 2, line1_y, font_level, WHITE, center=True)
    draw_text(surf, label_line, sx + sign_w // 2, line2_y, font_label,
              YELLOW if not visited else LIGHT_GREY, center=True)

    number_text = _HOUSE_SYMBOLS.get(subject.get("id"), "✦")
    plaque = pygame.Rect(stair_cx - 15, dy - 14, 30, 12)
    pygame.draw.rect(surf, (31, 24, 36), plaque, border_radius=2)
    pygame.draw.rect(surf, (172, 132, 72), plaque, 1, border_radius=2)
    draw_text(surf, number_text, plaque.centerx, plaque.centery, _FONT_HOUSE,
              (255, 211, 126), center=True)

    # Low yard fence sections and mossy gateposts frame, but do not obstruct, the porch.
    fence_base = wall_bot + 26
    for start_x, end_x in ((ox - 10, ox + 22), (ox + w - 22, ox + w + 10)):
        pygame.draw.line(surf, (48, 37, 39), (start_x, fence_base - 7), (end_x, fence_base - 7), 2)
        pygame.draw.line(surf, (93, 65, 50), (start_x, fence_base - 2), (end_x, fence_base - 2), 2)
        for picket_x in range(start_x + 2, end_x, 7):
            pygame.draw.polygon(surf, (70, 53, 49), [
                (picket_x - 2, fence_base), (picket_x, fence_base - 12),
                (picket_x + 2, fence_base),
            ])
        for post_x in (start_x, end_x):
            pygame.draw.rect(surf, (63, 70, 76), (post_x - 3, fence_base - 8, 6, 9))
            pygame.draw.circle(surf, (83, 111, 78), (post_x, fence_base - 9), 3)

    return surf, ox, oy, w, h

_HOVER_FONT = None
def _get_hover_font():
    global _HOVER_FONT
    if _HOVER_FONT is None:
        pygame.font.init()
        _HOVER_FONT = get_font(12, bold=True)
    return _HOVER_FONT


def _draw_creative_house_hover(surface, x, y, w, h, subject):
    """Creative, box-free hover effects tailored to each house's subject."""
    t = pygame.time.get_ticks() * 0.005
    cx = x + w // 2
    peak_y = y - 40
    bob = int(math.sin(t * 1.4) * 4)
    subject_id = subject.get("id", "")
    font = _get_hover_font()

    # Subject-specific creative motion above the roof peak
    if subject_id == "python":
        tokens = ["def", ">>>", "()"]
        sways = [int(math.sin(t * 2 + idx) * 8) for idx in range(len(tokens))]
        mean_sway = sum(sways) / len(sways)
        for idx, tok in enumerate(tokens):
            rise = ((t * 10 + idx * 9) % 24)
            sway = sways[idx] - mean_sway
            alpha = max(30, int(220 * (1.0 - rise / 24.0)))
            img = font.render(tok, True, (130, 245, 150)).convert_alpha()
            img.set_alpha(alpha)
            surface.blit(img, (int(cx + sway - img.get_width() // 2), int(peak_y - 6 - rise)))

    elif subject_id == "binary":
        for idx, bit in enumerate(("0", "1", "1")):
            ang = t * 1.3 + idx * (2 * math.pi / 3)
            bx = cx + int(math.cos(ang) * 20)
            by = peak_y + int(math.sin(ang) * 9)
            img = font.render(bit, True, (75, 245, 195))
            surface.blit(img, (bx - img.get_width() // 2, by - img.get_height() // 2))

    elif subject_id == "sequences":
        for idx, term in enumerate(("1", "2", "3", "Σ")):
            rise = ((t * 8 + idx * 7) % 26)
            img = font.render(term, True, (220, 155, 255))
            symbol_x = cx + (idx - 1.5) * 16 - img.get_width() // 2
            surface.blit(img, (int(symbol_x), int(peak_y - 5 - rise)))

    elif subject_id == "linear_algebra":
        matrix_y = peak_y + bob
        pygame.draw.line(surface, (125, 200, 255), (cx - 17, matrix_y - 9), (cx - 17, matrix_y + 9), 2)
        pygame.draw.line(surface, (125, 200, 255), (cx + 17, matrix_y - 9), (cx + 17, matrix_y + 9), 2)
        for row in range(2):
            for col in range(2):
                img = font.render(str((row + col + int(t)) % 3 + 1), True, (180, 225, 255))
                surface.blit(img, (cx - 8 + col * 10, matrix_y - 8 + row * 11))

    elif subject_id == "arithmetic_z":
        for idx, prime in enumerate(("2", "3", "5")):
            ang = t + idx * (2 * math.pi / 3)
            px = cx + int(math.cos(ang) * 22)
            py = peak_y + bob + int(math.sin(ang) * 7)
            img = font.render(prime, True, (255, 205, 105))
            surface.blit(img, (px - img.get_width() // 2, py - img.get_height() // 2))

    elif subject_id == "functions":
        img = font.render("f(x)", True, (145, 210, 255))
        surface.blit(img, (cx - img.get_width() // 2, peak_y - 18 + bob))
        curve = [
            (cx - 27 + idx * 3, peak_y + 8 + int(7 * math.sin(idx * 0.38 + t)))
            for idx in range(19)
        ]
        pygame.draw.lines(surface, (110, 185, 255), False, curve, 2)

    elif subject_id == "calculus":
        symbols = ("∫", "dx", "Δ")
        sways = [int(math.sin(t + idx) * 5) for idx in range(len(symbols))]
        mean_sway = sum(sways) / len(sways)
        for idx, symbol in enumerate(symbols):
            rise = ((t * 7 + idx * 9) % 26)
            sway = sways[idx] - mean_sway
            img = font.render(symbol, True, (225, 155, 255))
            symbol_x = cx + (idx - 1) * 20 + sway - img.get_width() // 2
            surface.blit(img, (int(symbol_x), int(peak_y - 5 - rise)))

    elif subject_id == "logic":
        # Twin glowing orbs with an arc above the roof
        orb_y = peak_y + bob
        pygame.draw.line(surface, (140, 235, 185), (cx - 16, orb_y), (cx + 16, orb_y), 1)
        pygame.draw.circle(surface, (95, 245, 145), (cx - 16, orb_y), 5)
        pygame.draw.circle(surface, (110, 205, 255), (cx + 16, orb_y), 5)

    elif subject_id == "algebra":
        symbols = ("x", "=", "y")
        sways = [int(math.cos(t * 1.8 + idx * 1.4) * 9) for idx in range(len(symbols))]
        mean_sway = sum(sways) / len(sways)
        for idx, sym in enumerate(symbols):
            rise = ((t * 9 + idx * 8) % 22)
            sway = sways[idx] - mean_sway
            alpha = max(35, int(215 * (1.0 - rise / 22.0)))
            img = font.render(sym, True, (150, 255, 175)).convert_alpha()
            img.set_alpha(alpha)
            surface.blit(img, (int(cx + sway - img.get_width() // 2), int(peak_y - 4 - rise)))

    elif subject_id == "probability":
        # Spinning 4-point star / lucky charm above the gable
        sy = peak_y + bob
        span = 11
        w_spin = max(3, int(abs(math.cos(t * 1.6)) * span))
        star = [
            (cx, sy - span),
            (cx + w_spin, sy),
            (cx, sy + span),
            (cx - w_spin, sy),
        ]
        pygame.draw.polygon(surface, (255, 215, 75), star)
        pygame.draw.polygon(surface, (120, 75, 20), star, 1)

    else:
        # Fallback: bobbing haunted diamond over the roof peak
        py = peak_y + bob
        diamond = [(cx, py - 8), (cx + 7, py), (cx, py + 8), (cx - 7, py)]
        pygame.draw.polygon(surface, (255, 210, 85), diamond)
    
def _draw_soft_house_aura(surface, x, y, w, h, visited):
    """Smooth, warm radial & roofline glow without jagged pixel-mask outlines."""
    pulse = 0.72 + 0.28 * math.sin(pygame.time.get_ticks() * 0.006)
    glow_col = (115, 240, 165) if visited else (255, 195, 75)

    # 1. Soft atmospheric radial aura behind the house
    aura_w, aura_h = w + 76, h + 94
    aura = pygame.Surface((aura_w, aura_h), pygame.SRCALPHA)
    acx, acy = aura_w // 2 + 6, aura_h // 2 + 12
    for rx, ry, alpha in (
        (aura_w // 2,      aura_h // 2,      int(25 * pulse)),
        (aura_w // 2 - 14, aura_h // 2 - 14, int(38 * pulse)),
        (aura_w // 2 - 28, aura_h // 2 - 28, int(52 * pulse)),
    ):
        pygame.draw.ellipse(aura, (*glow_col, alpha), (acx - rx, acy - ry, rx * 2, ry * 2))

    # 2. Clean 3D architectural rim along roof peak, eaves, and outer walls
    ox, oy = 32, 24
    depth_x, depth_y = 18, -10
    wall_top = oy + 55
    wall_bot = wall_top + h
    clean_poly = [
        (ox - 12, wall_top + 2),
        (ox + w // 2, oy),
        (ox + w // 2 + depth_x, oy + depth_y),
        (ox + w + 12 + depth_x, wall_top + 2 + depth_y),
        (ox + w + depth_x, wall_top + depth_y),
        (ox + w + depth_x, wall_bot + depth_y),
        (ox + w, wall_bot),
        (ox, wall_bot),
        (ox, wall_top),
    ]
    pygame.draw.polygon(aura, (*glow_col, int(75 * pulse)), clean_poly, 5)
    pygame.draw.polygon(aura, (*glow_col, int(165 * pulse)), clean_poly, 2)
    surface.blit(aura, (x - ox, y - oy))

def _draw_background_manor_towers(surface, ridge_y):
    """Distant haunted Victorian belfry tower (left) & leaning crooked witch-attic (center-right)."""
    # 1. Left Purple-Slate Belfry Tower (behind Houses 1 & 2)
    tx, ty = 152, ridge_y - 108
    # Tower shaft with subtle perspective & shadow
    pygame.draw.rect(surface, (46, 38, 66), (tx - 18, ty + 32, 36, 86))
    pygame.draw.rect(surface, (32, 26, 48), (tx + 6, ty + 32, 12, 86))
    pygame.draw.rect(surface, (20, 16, 32), (tx - 18, ty + 32, 36, 86), 2)
    # Steep peaked belfry spire
    spire_pts = [(tx - 24, ty + 32), (tx, ty - 14), (tx + 24, ty + 32)]
    pygame.draw.polygon(surface, (68, 46, 84), spire_pts)
    pygame.draw.polygon(surface, (48, 32, 62), [(tx, ty - 14), (tx + 24, ty + 32), (tx + 4, ty + 32)])
    pygame.draw.polygon(surface, (22, 16, 34), spire_pts, 2)
    # Arched belfry louver window + lower boarded window + hanging cobweb
    pygame.draw.rect(surface, (28, 22, 42), (tx - 6, ty + 12, 12, 15), border_top_left_radius=6, border_top_right_radius=6)
    pygame.draw.rect(surface, (255, 195, 85), (tx - 3, ty + 16, 6, 8), border_top_left_radius=3, border_top_right_radius=3)
    pygame.draw.rect(surface, (26, 22, 38), (tx - 9, ty + 48, 18, 22))
    pygame.draw.line(surface, (112, 74, 48), (tx - 11, ty + 53), (tx + 11, ty + 56), 3)
    pygame.draw.line(surface, (94, 60, 38), (tx - 11, ty + 63), (tx + 11, ty + 60), 3)
    pygame.draw.arc(surface, (185, 190, 215, 130), (tx + 10, ty + 26, 18, 18), math.pi, 1.5 * math.pi, 1)


def _get_house_glow(radius, color):
    key = (radius, color)
    glow = _HOUSE_GLOW_CACHE.get(key)
    if glow is None:
        diameter = radius * 2
        glow = pygame.Surface((diameter, diameter), pygame.SRCALPHA)
        center = (radius, radius)
        for r in range(radius, 1, -2):
            alpha = int(4 + 30 * (1 - r / radius) ** 1.45)
            pygame.draw.circle(glow, (*color, alpha), center, r)
        _HOUSE_GLOW_CACHE[key] = glow
    return glow


def _get_house_sigil(text, color, size):
    key = (text, color, size)
    image = _HOUSE_SIGIL_CACHE.get(key)
    if image is None:
        image = get_font(size, bold=True).render(text, True, color)
        _HOUSE_SIGIL_CACHE[key] = image
    return image


def _draw_house_light_pools(surface, base_x, base_y, level_num, tick):
    phase = tick * 0.008 + level_num * 1.73
    flicker = 0.78 + 0.22 * (0.5 + 0.5 * math.sin(phase) * math.sin(phase * 0.37))
    ox, oy, width = 18, 56, 136
    wall_bot = oy + 55 + 108
    porch_top_y = wall_bot - 4
    dx = ox + width // 2 - 15
    dy = porch_top_y - 40

    def blit_glow(cx, cy, radius, color, strength):
        image = _get_house_glow(radius, color)
        image.set_alpha(max(0, min(255, int(strength))))
        surface.blit(image, (base_x + cx - radius, base_y + cy - radius))

    blit_glow(ox + width // 2, oy + 33, 22, (255, 202, 105), 142 * flicker)
    for wx in (ox + 16, ox + width - 42):
        blit_glow(wx + 13, dy + 2 + 14, 25, (255, 174, 76), 130 * flicker)
    blit_glow(dx - 7, dy + 11, 28, (255, 177, 69), 168 * flicker)
    blit_glow(ox + width // 2, porch_top_y + 24, 42, (255, 164, 64), 74 * flicker)
    for pumpkin_x, pumpkin_y, radius in _house_pumpkin_positions(level_num, ox, width, wall_bot):
        blit_glow(pumpkin_x, pumpkin_y - 2, radius + 12,
                  (255, 114, 31), (178 + 48 * math.sin(phase * 1.4 + pumpkin_x)) * flicker)


def _draw_house_dynamic_details(surface, base_x, base_y, level_num, tick):
    global _HOUSE_DYNAMIC_FX
    if _HOUSE_DYNAMIC_FX is None:
        _HOUSE_DYNAMIC_FX = pygame.Surface((190, 256), pygame.SRCALPHA)
    fx = _HOUSE_DYNAMIC_FX
    fx.fill((0, 0, 0, 0))

    ox, oy, width = 18, 56, 136
    wall_top = oy + 55
    wall_bot = wall_top + 108
    porch_top_y = wall_bot - 4
    door_w, door_h = 30, 40
    dx = ox + width // 2 - door_w // 2
    dy = porch_top_y - door_h
    phase = tick * 0.008 + level_num * 1.73
    candle = 0.78 + 0.22 * (0.5 + 0.5 * math.sin(phase))

    # Flickering window panes add life without rebuilding the cached house surface.
    for wx in (ox + 16, ox + width - 42):
        alpha = int(18 + 24 * candle)
        pygame.draw.rect(fx, (255, 202, 103, alpha), (wx + 2, dy + 4, 22, 24))
        pygame.draw.circle(fx, (255, 244, 180, int(75 * candle)), (wx + 6, dy + 8), 2)
    pygame.draw.circle(fx, (255, 230, 150, int(42 * candle)),
                       (ox + width // 2, oy + 33), 7)

    # Animated chimney smoke: three independently rising, fading puffs.
    chim_x = ox + width - 34 if level_num % 2 == 1 else ox + 20
    for puff in range(3):
        age = (tick * 0.00072 + level_num * 0.19 + puff * 0.53) % 1.6
        puff_x = int(chim_x + 8 + math.sin(age * 3.8 + puff) * 4)
        puff_y = int(oy + 5 - age * 24)
        radius = max(2, int(2 + age * 2.8))
        alpha = max(0, int(44 * (1 - age / 1.6)))
        pygame.draw.circle(fx, (154, 163, 183, alpha), (puff_x, puff_y), radius)

    # Tiny spider sways from the corner web, selected per house for variety.
    if level_num in (1, 2, 5, 6, 8, 10):
        spider_x = ox + width - 5 if level_num % 2 == 0 else ox + 5
        drop = int(6 + (0.5 + 0.5 * math.sin(tick * 0.003 + level_num)) * 13)
        spider_y = wall_top + 5 + drop
        pygame.draw.line(fx, (184, 190, 210, 135), (spider_x, wall_top + 4),
                         (spider_x, spider_y - 3), 1)
        pygame.draw.circle(fx, (25, 20, 33), (spider_x, spider_y), 3)
        for side in (-1, 1):
            for leg in (-2, 1, 3):
                pygame.draw.line(fx, (25, 20, 33), (spider_x + side * 2, spider_y + leg),
                                 (spider_x + side * 5, spider_y + leg - 2), 1)

    # Lamp glass and carved pumpkin faces flicker in sync with their cached halos.
    lamp_x, lamp_y = dx - 7, dy + 11
    lamp_brightness = int(190 + 55 * candle)
    pygame.draw.rect(fx, (255, lamp_brightness, 118, 230),
                     (lamp_x - 2, lamp_y - 3, 4, 6))
    for pumpkin_x, pumpkin_y, _ in _house_pumpkin_positions(level_num, ox, width, wall_bot):
        eye_alpha = int(110 + 100 * candle)
        eye = (255, 220, 125, eye_alpha)
        pygame.draw.polygon(fx, eye, [
            (pumpkin_x - 3, pumpkin_y - 2), (pumpkin_x - 1, pumpkin_y - 4),
            (pumpkin_x, pumpkin_y - 1),
        ])
        pygame.draw.polygon(fx, eye, [
            (pumpkin_x + 3, pumpkin_y - 2), (pumpkin_x + 1, pumpkin_y - 4),
            (pumpkin_x, pumpkin_y - 1),
        ])
        pygame.draw.line(fx, (255, 204, 100, eye_alpha),
                         (pumpkin_x - 2, pumpkin_y + 1), (pumpkin_x + 2, pumpkin_y + 1), 1)

    # A quiet, per-house neon sigil gives the last few doors a special-world cue.
    if level_num == 10:
        glyph = _get_house_sigil("Σ", (255, 221, 110), 12)
        glyph.set_alpha(int(150 + 70 * candle))
        fx.blit(glyph, glyph.get_rect(center=(ox + width // 2, wall_top + 3)))
    elif level_num == 7:
        glyph = _get_house_sigil("{ }", (157, 238, 198), 11)
        glyph.set_alpha(int(125 + 70 * candle))
        fx.blit(glyph, glyph.get_rect(center=(ox + width // 2, wall_top + 3)))

    surface.blit(fx, (base_x, base_y))


def draw_house(surface, x, y, subject, hover=False, visited=False):
    level_num = subject.get("level", 1)
    locked = subject.get("locked", False)

    key = (level_num, subject["label"], subject["color"], locked, visited, hover)
    if key not in _HOUSE_CACHE:
        _HOUSE_CACHE[key] = _render_house_to_surface(
            subject, visited, level_num, locked, False, door_open=hover
        )

    surf, ox, oy, w, h = _HOUSE_CACHE[key]
    tick = pygame.time.get_ticks()
    base_x, base_y = x - ox, y - oy
    _draw_house_light_pools(surface, base_x, base_y, level_num, tick)
    if hover:
        _draw_soft_house_aura(surface, x, y, w, h, visited)
    surface.blit(surf, (base_x, base_y))
    _draw_house_dynamic_details(surface, base_x, base_y, level_num, tick)

    if hover:
        _draw_creative_house_hover(surface, x, y, w, h, subject)

def draw_entity_shadow(surface, cx, cy, near_base=False, is_ghost=False):
    """Soft layered ground shadow under the player or floating ghost."""
    w = 34 if is_ghost else 38
    h = 11 if is_ghost else 13
    alpha_outer = 68 if near_base else 36
    alpha_inner = 115 if near_base else 60

    sh_surf = pygame.Surface((w + 16, h + 10), pygame.SRCALPHA)
    scx, scy = (w + 16) // 2, (h + 10) // 2

    pygame.draw.ellipse(
        sh_surf,
        (10, 8, 22, alpha_outer),
        (scx - w // 2 - 5, scy - h // 2 - 2, w + 10, h + 4),
    )
    pygame.draw.ellipse(
        sh_surf,
        (8, 6, 18, alpha_inner),
        (scx - w // 2 + 3, scy - h // 2 + 2, w - 6, h - 4),
    )
    surface.blit(sh_surf, (int(cx - scx), int(cy - scy)))


def draw_wrapped_candy(surface, x, y, scale=1.0, angle=0, alpha=255):
    """Draw a small, rotating wrapped candy with alpha for reward animations."""
    alpha = max(0, min(255, int(alpha)))
    width = max(1, int(42 * scale))
    height = max(1, int(26 * scale))
    cx, cy = width // 2, height // 2
    candy = pygame.Surface((width, height), pygame.SRCALPHA)
    wrapper = (152, 94, 224, alpha)
    wrapper_light = (218, 180, 255, alpha)
    sweet = (239, 91, 62, alpha)
    sweet_light = (255, 194, 89, alpha)

    pygame.draw.polygon(candy, wrapper, [
        (int(width * 0.28), int(height * 0.30)),
        (int(width * 0.04), int(height * 0.08)),
        (int(width * 0.11), cy),
        (int(width * 0.04), int(height * 0.92)),
        (int(width * 0.28), int(height * 0.70)),
    ])
    pygame.draw.polygon(candy, wrapper, [
        (int(width * 0.72), int(height * 0.30)),
        (int(width * 0.96), int(height * 0.08)),
        (int(width * 0.89), cy),
        (int(width * 0.96), int(height * 0.92)),
        (int(width * 0.72), int(height * 0.70)),
    ])
    pygame.draw.ellipse(
        candy, sweet,
        (int(width * 0.22), int(height * 0.16), int(width * 0.56), int(height * 0.68)),
    )
    pygame.draw.ellipse(
        candy, sweet_light,
        (int(width * 0.39), int(height * 0.20), max(1, int(width * 0.12)), int(height * 0.60)),
    )
    pygame.draw.line(
        candy, wrapper_light,
        (int(width * 0.14), cy), (int(width * 0.27), cy), max(1, int(2 * scale)),
    )
    pygame.draw.line(
        candy, wrapper_light,
        (int(width * 0.73), cy), (int(width * 0.86), cy), max(1, int(2 * scale)),
    )

    rotated = pygame.transform.rotate(candy, angle)
    surface.blit(rotated, rotated.get_rect(center=(int(x), int(y))))


# ── Character palettes ────────────────────────
_PLAYER_STYLES = {
    # Little vampire: blue-violet cape, spiky dark hair, high collar.
    "boy":  dict(cape=(66, 74, 158),  cape_hi=(98, 110, 198),  rim=(160, 172, 242),
                 hair=(52, 46, 100),   hair_hi=(118, 108, 178)),
    # Pigtail girl: magenta cape, auburn hair, orange hair bows.
    "girl": dict(cape=(128, 58, 158), cape_hi=(160, 90, 190),  rim=(214, 146, 238),
                 hair=(112, 52, 62),  hair_hi=(158, 86, 92)),
}
_SKIN        = (246, 219, 196)
_ORANGE      = (238, 119, 38)
_ORANGE_DARK = (206, 94, 30)


def _draw_pumpkin_basket(surface, x, y, facing_right, frame, s, sleeve, skin):
    """Wicker basket full of pumpkins, carried on the side the player faces.

    (x, y) is the player's top-left (already including the idle bob), `s` is
    the draw scale, `sleeve`/`skin` match the avatar's arm.
    """
    def q(v):
        return max(1, int(v * s))

    side = 1 if facing_right else -1
    sway = int(math.sin(frame * 0.3) * q(1.5))      # swings with the walk cycle

    # Hand grips the top of the handle; arm runs up to the shoulder.
    hx = x + q(24) + side * q(16) + sway
    hy = y + q(33)
    shoulder = (x + q(24) + side * q(12), y + q(25))

    tw, bw, bh, hh = q(18), q(13), q(11), q(10)     # rim, base, height, handle
    by = hy + hh                                    # rim line of the basket

    wicker      = (160, 102, 54)
    wicker_dark = (104, 62, 30)
    wicker_lite = (196, 138, 76)

    # Sleeve.
    arm_w = q(5)
    pygame.draw.line(surface, sleeve, shoulder, (hx, hy), arm_w)
    pygame.draw.circle(surface, sleeve, shoulder, max(1, arm_w // 2))

    # Pumpkins heaped in the basket (drawn first so the basket covers their base).
    for dx, dy, rx, ry, body, shine in (
        ( 0, -5, 4, 3, (196,  84,  16), (226, 112,  28)),   # small one at the back
        (-4, -2, 6, 5, (226, 104,  20), (255, 150,  40)),
        ( 4, -2, 6, 5, (240, 122,  28), (255, 172,  58)),
    ):
        cx, cy = hx + q(dx), by + q(dy)
        pygame.draw.ellipse(surface, body,  (cx - q(rx), cy - q(ry), q(rx) * 2, q(ry) * 2))
        pygame.draw.ellipse(surface, shine, (cx - q(2),  cy - q(ry), q(4),      q(ry) * 2))
        pygame.draw.rect(surface, (62, 118, 44),
                         (cx - q(1), cy - q(ry) - q(2), max(2, q(2)), q(3)))

    # Handle arc.
    pygame.draw.arc(surface, wicker_lite,
                    (hx - tw // 2, by - hh, tw, hh * 2),
                    0, math.pi, max(2, q(2)))

    # Basket body (trapezoid) with a simple weave pattern.
    pts = [(hx - tw // 2, by), (hx + tw // 2, by),
           (hx + bw // 2, by + bh), (hx - bw // 2, by + bh)]
    pygame.draw.polygon(surface, wicker, pts)
    for f in (0.34, 0.67):
        half = int((tw + (bw - tw) * f) / 2)
        ly = by + int(bh * f)
        pygame.draw.line(surface, wicker_dark, (hx - half, ly), (hx + half, ly), 1)
    for off in (-5, 0, 5):
        pygame.draw.line(surface, wicker_dark,
                         (hx + q(off), by), (hx + int(q(off) * bw / tw), by + bh), 1)
    pygame.draw.polygon(surface, wicker_dark, pts, 1)
    pygame.draw.rect(surface, wicker_lite,
                     (hx - tw // 2 - q(1), by - q(1), tw + q(2), q(3)),
                     border_radius=q(1))

    # Hand on top so it looks like it's gripping the handle.
    pygame.draw.circle(surface, skin, (hx, hy), q(2))


def draw_player(
    surface, x, y, facing_right=True, frame=0, avatar="boy", scale=1.0,
    outfit=None,
):
    """Draw the trick-or-treater: a little vampire boy or a pigtailed girl."""
    s = scale

    def p(v):
        return int(v * s)

    def one(v):                       # never thinner than 1 px
        return max(1, int(v * s))

    is_girl = avatar == "girl"
    st = _PLAYER_STYLES["girl" if is_girl else "boy"]
    cape, cape_hi, rim = st["cape"], st["cape_hi"], st["rim"]
    hair, hair_hi = st["hair"], st["hair_hi"]
    sleeve = (76, 126, 145) if outfit == "patchwork_dress" else cape

    d = 1 if facing_right else -1
    bob = int(math.sin(frame * 0.18) * p(1.5))
    y += bob
    walk = math.sin(frame * 0.3)

    def poly(color, pts, width=0):
        pygame.draw.polygon(surface, color,
                            [(x + p(a), y + p(b)) for a, b in pts], width)

    # ── Soft ghostly aura (stepped radial fade) ──
    aura = pygame.Surface((p(72), p(78)), pygame.SRCALPHA)
    for k, a in ((1.0, 12), (0.86, 18), (0.72, 26), (0.58, 34)):
        pygame.draw.ellipse(aura, (150, 120, 215, a),
                            (p(36 - 29 * k), p(33 - 33 * k), p(58 * k), p(66 * k)))
    surface.blit(aura, (x - p(12), y - p(10)))

    # ── Behind the head: vampire collar (boy) / pigtails (girl) ──
    if is_girl:
        for sx in (-1, 1):
            pygame.draw.ellipse(surface, hair,
                                (x + p(24 + sx * 15 - 4), y + p(13), p(8), p(19)))
            pygame.draw.ellipse(surface, hair_hi,
                                (x + p(24 + sx * 15 - 1), y + p(16), one(2), p(9)))
    else:
        for sx in (-1, 1):
            poly(cape_hi, [(24 + sx * 15, 28), (24 + sx * 18, 13), (24 + sx * 6, 21)])
            poly(_ORANGE_DARK, [(24 + sx * 14, 27), (24 + sx * 16, 16), (24 + sx * 8, 22)])

    # ── Outfit silhouette ──
    cape_pts = [(12, 22), (36, 22), (42, 48), (6, 48)]
    if outfit == "patchwork_dress":
        poly((31, 37, 76), [(13, 22), (35, 22), (42, 48), (6, 48)])
        poly((57, 111, 130), [(17, 24), (31, 24), (34, 36), (14, 36)])
        poly((93, 161, 163), [(18, 25), (30, 25), (31, 31), (17, 31)])
        poly((67, 117, 143), [(17, 31), (31, 31), (33, 37), (15, 37)])
        poly((104, 151, 150), [(14, 35), (34, 35), (39, 46), (9, 46)])
        poly((122, 91, 145), [(14, 36), (23, 36), (22, 44), (12, 43)])
        poly((66, 131, 146), [(25, 36), (34, 36), (37, 43), (25, 44)])
        pygame.draw.line(surface, (242, 213, 147),
                         (x + p(14), y + p(35)), (x + p(34), y + p(35)), one(2))
        pygame.draw.line(surface, (224, 213, 166),
                         (x + p(10), y + p(45)), (x + p(38), y + p(45)), one(2))
        for button_y in (29, 32):
            pygame.draw.circle(surface, (255, 221, 143),
                               (x + p(24), y + p(button_y)), one(1))
        poly((244, 224, 161), [(24, 37), (26, 39), (24, 41), (22, 39)])
    else:
        poly(cape, cape_pts)
        poly(cape_hi, [(16, 22), (32, 22), (30, 42), (18, 42)])
        poly(_ORANGE, [(6, 48), (42, 48), (41, 44), (7, 44)])
        poly(rim, cape_pts, 1)

        # ── Scarf (tail trails behind) and pumpkin pin ──
        tx = 24 - d * 9
        poly(_ORANGE_DARK, [(tx - 3, 26), (tx + 3, 26), (tx + 3, 35), (tx, 33), (tx - 3, 35)])
        poly(_ORANGE, [(16, 23), (32, 23), (30, 29), (18, 29)])
        pygame.draw.ellipse(surface, (255, 150, 40), (x + p(20), y + p(32), p(8), p(6)))
        pygame.draw.ellipse(surface, (255, 190, 80), (x + p(22), y + p(32), one(4), p(6)))
        pygame.draw.rect(surface, (62, 118, 44), (x + p(23), y + p(30), one(2), one(3)))

    # ── Free (back) arm ──
    bsx = x + p(24 - d * 12)
    bhx = x + p(24 - d * 16) + int(-walk * p(1))
    bhy = y + p(36) + int(walk * p(1))
    pygame.draw.line(surface, sleeve, (bsx, y + p(25)), (bhx, bhy), one(5))
    pygame.draw.circle(surface, sleeve, (bsx, y + p(25)), max(1, one(5) // 2))
    pygame.draw.circle(surface, _SKIN, (bhx, bhy), p(2))

    # ── Head ──
    pygame.draw.circle(surface, _SKIN, (x + p(24), y + p(14)), p(12))

    # Hair
    if is_girl:
        poly(hair, [(11, 16), (11, 9), (14, 3), (20, 0), (28, 0), (34, 3),
                    (37, 9), (37, 16), (33, 11), (27, 7), (21, 9), (15, 11)])
        pygame.draw.ellipse(surface, hair_hi, (x + p(16), y + p(2), p(10), one(3)))
        for sx in (-1, 1):                      # orange bows where the pigtails start
            bx = 24 + sx * 13
            pygame.draw.ellipse(surface, _ORANGE, (x + p(bx - 6), y + p(9), p(6), p(6)))
            pygame.draw.ellipse(surface, _ORANGE, (x + p(bx),     y + p(9), p(6), p(6)))
            pygame.draw.circle(surface, _ORANGE_DARK, (x + p(bx), y + p(12)), one(2))
    else:
        poly(hair, [(11, 15), (11, 8), (14, 2), (20, 0), (28, 0), (34, 2), (37, 8), (37, 15),
                    (34, 10), (30, 8), (26, 10), (22, 8), (18, 10), (14, 9)])
        poly(hair, [(11, 15), (11, 8), (13, 3), (17, 7), (19, 0), (23, 6), (28, -1),
                    (31, 6), (35, 1), (37, 8), (37, 15), (34, 10), (30, 8), (26, 10),
                    (22, 8), (18, 10), (14, 9)])

    # Face – features shift toward the facing direction so the head "turns".
    fx = d * 2
    for ex in (24 + fx - 5, 24 + fx + 5):
        pygame.draw.ellipse(surface, (35, 28, 48), (x + p(ex - 2), y + p(11), p(4), p(6)))
        pygame.draw.rect(surface, (255, 255, 255),
                         (x + p(ex - 1), y + p(12), one(2), one(2)))
    pygame.draw.circle(surface, (236, 132, 146), (x + p(24 + fx - 9), y + p(19)), p(2))
    pygame.draw.circle(surface, (236, 132, 146), (x + p(24 + fx + 9), y + p(19)), p(2))
    pygame.draw.arc(surface, (140, 66, 86),
                    (x + p(24 + fx - 4), y + p(17), p(8), p(5)),
                    math.pi, 2 * math.pi, one(1))
    if not is_girl:                                 # tiny vampire fangs
        for fxo in (-3, 2):
            poly((255, 255, 255), [(24 + fx + fxo, 21), (24 + fx + fxo + 2, 21),
                                   (24 + fx + fxo + 1, 23)])

    # ── Legs with Halloween stripes, stepping boots ──
    lifts = (max(0, int(walk * p(2))), max(0, int(-walk * p(2))))
    for lx, lift in zip((15, 26), lifts):
        boot_top = 54 - lift
        stocking = (46, 36, 72) if outfit != "patchwork_dress" else (42, 39, 78)
        boot = (34, 28, 46) if outfit != "patchwork_dress" else (45, 70, 105)
        boot_trim = _ORANGE if outfit != "patchwork_dress" else (232, 207, 137)
        pygame.draw.rect(surface, stocking,
                         (x + p(lx), y + p(48), p(7), p(boot_top - 48 + 2)))
        pygame.draw.rect(surface, boot_trim, (x + p(lx), y + p(50), p(7), one(2)))
        pygame.draw.rect(surface, boot,
                         (x + p(lx - 1), y + p(boot_top), p(9), p(5)),
                         border_radius=one(2))
        toe = lx + 5 if facing_right else lx - 1
        pygame.draw.rect(surface, (86, 70, 112) if outfit != "patchwork_dress" else (76, 126, 145),
                         (x + p(toe), y + p(boot_top + 1), one(3), p(3)))
        pygame.draw.rect(surface, (196, 198, 220) if outfit != "patchwork_dress" else (232, 223, 189),
                         (x + p(lx - 1), y + p(boot_top + 4), p(9), one(1)))

    # Pumpkin basket held in the front hand (drawn last so it sits in front).
    _draw_pumpkin_basket(surface, x, y, facing_right, frame, s, sleeve, _SKIN)


# ── Ghost AI companion ───────────────────────
def draw_ghost(surface, x, y, frame=0, speaking=False, avatar="boy", scale=1.0,
               angry=False, happy=False, shaking=False, no_hat=False):
    """Friendly ghost buddy: top-hatted for the boy, bowed for the girl."""
    _ensure_caches()

    def g(v):
        return int(v * scale)

    def one(v):
        return max(1, int(v * scale))

    is_girl = avatar == "girl"
    if shaking:
        x += int(math.sin(frame * 0.9) * g(4))
    bob = int(math.sin(frame * 0.06) * 5)
    gy = y + bob

    glow_scale = int(44 * scale)
    surface.blit(pygame.transform.smoothscale(_GHOST_GLOW, (glow_scale + 28, glow_scale + 28)),
                 (int(x - 14 * scale), int(gy - 12 * scale)))

    w = g(44)
    h = g(46)
    body    = (228, 247, 255)
    body_hi = (252, 255, 255)
    body_m  = (216, 239, 250)
    body_lo = (198, 227, 244)
    ink     = (30, 45, 65)

    # Little waving stub arms (behind the body).
    for i, ax in enumerate((-5, 38)):
        wave = int(math.sin(frame * 0.12 + i * math.pi) * g(2))
        pygame.draw.ellipse(surface, body, (x + g(ax), gy + g(23) + wave, g(11), g(7)))

    # Body: round head, straight sides, soft shading toward the hem.
    pygame.draw.ellipse(surface, body, (x, gy, w, h))
    pygame.draw.rect(surface, body, (x, gy + g(22), w, g(22)))
    pygame.draw.rect(surface, body_m, (x, gy + g(34), w, g(5)))
    pygame.draw.rect(surface, body_lo, (x, gy + g(39), w, g(5)))
    pygame.draw.ellipse(surface, body_hi, (x + g(7), gy + g(4), g(14), g(9)))

    # Wavy hem.
    for i in range(4):
        wx = int(x + i * 11 * scale + 5 * scale)
        wy = int(gy + 44 * scale + math.sin(frame * 0.12 + i) * 3 * scale)
        pygame.draw.circle(surface, body_lo, (wx, wy), g(6))

    # Eyes (with an occasional blink), cheeks and mouth.
    blink = (frame % 150) < 6
    for ex in (15, 29):
        cx, cy = x + g(ex), gy + g(20)
        if angry:
            if ex == 15:
                brow_start = (cx - g(4), cy - g(7))
                brow_end = (cx + g(2), cy - g(4))
            else:
                brow_start = (cx - g(2), cy - g(4))
                brow_end = (cx + g(4), cy - g(7))
            pygame.draw.line(surface, (145, 48, 58),
                             brow_start, brow_end, one(2))
        if blink:
            pygame.draw.line(surface, ink, (cx - g(2), cy), (cx + g(2), cy), one(1))
        else:
            pygame.draw.ellipse(surface, ink, (cx - g(3), cy - g(3), g(6), g(7)))
            pygame.draw.rect(surface, (255, 255, 255),
                             (cx - g(2), cy - g(2), one(2), one(2)))
    pygame.draw.circle(surface, (255, 196, 214), (x + g(9),  gy + g(26)), g(3))
    pygame.draw.circle(surface, (255, 196, 214), (x + g(35), gy + g(26)), g(3))

    mx, my = x + g(22), gy + g(27)
    if happy:
        pygame.draw.arc(surface, ink, (mx - g(6), my - g(3), g(12), g(9)),
                        math.pi, 2 * math.pi, one(2))
    elif speaking:
        mh = g(3) + int(abs(math.sin(frame * 0.45)) * g(3))
        pygame.draw.ellipse(surface, ink, (mx - g(3), my, g(6), mh))
    else:
        pygame.draw.arc(surface, ink, (mx - g(4), my - g(3), g(8), g(6)),
                        math.pi, 2 * math.pi, one(1))

    # Gender-matched details: top hat for the boy, bow for the girl.
    if is_girl:
        bx, by = x + g(11), gy + g(5)
        pygame.draw.ellipse(surface, (255, 150, 190), (bx - g(8), by - g(3), g(8), g(7)))
        pygame.draw.ellipse(surface, (255, 150, 190), (bx,        by - g(3), g(8), g(7)))
        pygame.draw.circle(surface, (214, 70, 120), (bx, by), g(2))
    elif not no_hat:
        hx = x + g(17)
        pygame.draw.rect(surface, (50, 42, 82), (hx + g(2), gy - g(9), g(14), g(10)),
                         border_radius=one(1))
        pygame.draw.rect(surface, _ORANGE, (hx + g(2), gy - g(3), g(14), g(3)))
        pygame.draw.ellipse(surface, (50, 42, 82), (hx - g(1), gy - g(1), g(20), g(5)))


# ── Ghost speech bubble ──────────────────────
def draw_speech_bubble(surface, text, gx, gy, font, max_width=280):
    if not text:
        return

    padding = 14
    words = text.split()
    lines, current = [], ""
    for word in words:
        test = (current + " " + word).strip()
        if font.size(test)[0] <= max_width - padding * 2:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)

    lh = font.get_linesize()
    bw = max((font.size(l)[0] for l in lines), default=60) + padding * 2
    bh = len(lines) * lh + padding * 2

    bx = max(8, min(SCREEN_W - bw - 8, gx + 22 - bw // 2))
    by = max(50, gy - bh - 22)

    tail_tip_x = gx + 22
    tail_tip_y = gy + 2

    pygame.draw.rect(surface, (15, 12, 28), (bx + 2, by + 2, bw, bh), border_radius=12)
    pygame.draw.rect(surface, (245, 248, 255), (bx, by, bw, bh), border_radius=12)
    pygame.draw.rect(surface, PURPLE, (bx, by, bw, bh), 2, border_radius=12)

    tail_base_x = max(bx + 12, min(bx + bw - 12, tail_tip_x))
    pygame.draw.polygon(surface, (245, 248, 255),
                        [(tail_base_x - 8, by + bh),
                         (tail_base_x + 8, by + bh),
                         (tail_tip_x, tail_tip_y)])
    pygame.draw.polygon(surface, PURPLE,
                        [(tail_base_x - 8, by + bh),
                         (tail_base_x + 8, by + bh),
                         (tail_tip_x, tail_tip_y)], 2)
    pygame.draw.line(surface, (245, 248, 255),
                     (tail_base_x - 8, by + bh),
                     (tail_base_x + 8, by + bh), 3)

    for i, line in enumerate(lines):
        draw_text(surface, line, bx + padding, by + padding + i * lh, font, DARK_PURPLE)


# ── HUD (Top ornate Trick-or-Treat banner) ───
def _draw_mini_candy_basket(surface, cx, cy):
    """Small woven wicker basket overflowing with colorful Halloween candies."""
    # Handle
    pygame.draw.arc(surface, (205, 148, 84), (cx - 11, cy - 15, 22, 16), 0, math.pi, 2)
    # Candies inside
    pygame.draw.circle(surface, (235, 85, 185), (cx - 5, cy - 3), 4)
    pygame.draw.circle(surface, (95, 225, 145), (cx + 5, cy - 3), 4)
    pygame.draw.circle(surface, (255, 185, 45), (cx, cy - 5), 4)
    # Woven trapezoid basket
    pts = [(cx - 12, cy - 1), (cx + 12, cy - 1), (cx + 9, cy + 10), (cx - 9, cy + 10)]
    pygame.draw.polygon(surface, (165, 105, 52), pts)
    pygame.draw.line(surface, (110, 64, 28), (cx - 10, cy + 4), (cx + 10, cy + 4), 1)
    pygame.draw.line(surface, (110, 64, 28), (cx, cy - 1), (cx, cy + 10), 1)
    pygame.draw.polygon(surface, (90, 50, 22), pts, 1)


_SCOREBOARD_X, _SCOREBOARD_Y = 22, 8
_SCOREBOARD_W, _SCOREBOARD_H = 220, 54
SCOREBOARD_CANDY_CENTER = (_SCOREBOARD_X + 29, _SCOREBOARD_Y + 27)
SCOREBOARD_VALUE_CENTER = (_SCOREBOARD_X + 150, _SCOREBOARD_Y + 35)


def draw_candy_scoreboard(surface, score, accent=(255, 190, 75),
                          bg_tint=(38, 22, 32), pulse=0.0):
    """Draw the shared, animated candy-count badge used in every world."""
    pulse = max(0.0, min(1.0, float(pulse)))
    x, y, width, height = _SCOREBOARD_X, _SCOREBOARD_Y, _SCOREBOARD_W, _SCOREBOARD_H

    glow = pygame.Surface((width + 12, height + 12), pygame.SRCALPHA)
    pygame.draw.rect(
        glow, (*accent, int(24 + 70 * pulse)),
        (5, 5, width + 2, height + 2), border_radius=16,
    )
    surface.blit(glow, (x - 6, y - 6))

    panel = pygame.Surface((width, height), pygame.SRCALPHA)
    for row in range(height):
        shade = 0.82 + 0.22 * (1 - row / max(1, height - 1))
        color = tuple(min(255, int(channel * shade)) for channel in bg_tint)
        pygame.draw.line(panel, (*color, 244), (0, row), (width, row))

    pygame.draw.rect(panel, (12, 8, 20, 130), (1, 1, width - 2, height - 2), border_radius=13)
    pygame.draw.rect(
        panel, (*accent, int(190 + 65 * pulse)),
        (0, 0, width, height), 2, border_radius=13,
    )
    pygame.draw.rect(panel, (255, 255, 255, 48), (4, 4, width - 8, height - 8), 1, border_radius=10)
    pygame.draw.line(panel, (*accent, 60), (12, 4), (width - 12, 4), 1)

    icon_x, icon_y = 29, height // 2
    pygame.draw.circle(panel, (8, 8, 18, 220), (icon_x, icon_y), 21)
    pygame.draw.circle(panel, (*accent, 210), (icon_x, icon_y), 20, 2)
    pygame.draw.circle(panel, (255, 255, 255, 35), (icon_x - 5, icon_y - 7), 7)
    _draw_mini_candy_basket(panel, icon_x, icon_y + 1)
    pygame.draw.line(panel, (*accent, 125), (57, 8), (57, height - 8), 1)

    label = get_font(11, bold=True).render("CANDY TOTAL", True, (*accent,))
    value_color = tuple(
        int(255 + (min(255, accent[index] + 80) - 255) * pulse)
        for index in range(3)
    )
    value = get_font(25, bold=True).render(str(max(0, int(score))), True, value_color)
    label_rect = label.get_rect(center=(150, 14))
    value_rect = value.get_rect(center=(150, 36))
    panel.blit(label, label_rect)
    panel.blit(value, value_rect.move(1, 2))
    panel.blit(value, value_rect)
    surface.blit(panel, (x, y))


def difficulty_potion_colors(difficulty: str):
    diff_low = difficulty.lower()
    if "adv" in diff_low:
        return (230, 65, 95), (255, 120, 145)
    elif "inter" in diff_low:
        return (245, 155, 40), (255, 205, 95)
    return (165, 75, 245), (215, 145, 255)


def draw_dropdown_indicator(surface, cx, cy):
    points = [(cx - 6, cy - 3), (cx + 6, cy - 3), (cx, cy + 4)]
    shadow = [(x, y + 1) for x, y in points]
    pygame.draw.polygon(surface, (30, 20, 45), shadow)
    pygame.draw.polygon(surface, (235, 215, 255), points)
    pygame.draw.polygon(surface, (125, 75, 165), points, 1)


def _draw_potion_flask(surface, cx, cy, difficulty: str):
    """Alchemical glass flask colored by difficulty tier."""
    liquid, glow = difficulty_potion_colors(difficulty)

    # Cork & neck
    pygame.draw.rect(surface, (155, 102, 58), (cx - 3, cy - 14, 6, 4), border_radius=1)
    pygame.draw.rect(surface, (190, 210, 235), (cx - 4, cy - 10, 8, 5))
    # Round flask body
    pygame.draw.circle(surface, (36, 26, 54), (cx, cy + 2), 10)
    pygame.draw.circle(surface, liquid, (cx, cy + 3), 8)
    pygame.draw.arc(surface, glow, (cx - 6, cy - 3, 12, 12), 0.4, 2.3, 2)
    pygame.draw.circle(surface, (205, 220, 245), (cx, cy + 2), 10, 1)


def draw_hud(surface, score, level, subject_label, difficulty, font_sm, font_md,
             score_pulse=0.0, questions_done=0, total_questions=0):
    """Three-part Halloween HUD with a candy scorecard, progress plaque, and potion crest."""
    top_y = 8
    badge_h = 46
    font_tiny = get_font(12, bold=True)
    font_val = get_font(16, bold=True)

    # ── 1. LEFT: Shared candy-count badge ─────────────────────────────────
    draw_candy_scoreboard(
        surface, score, accent=(255, 190, 75), bg_tint=(38, 22, 32),
        pulse=score_pulse,
    )

    # ── 2. CENTER: Progress shortcut plaque ──────────────────────────────
    mid_w = 340
    mid_x = (SCREEN_W - mid_w) // 2
    plaque = pygame.Surface((mid_w, badge_h + 4), pygame.SRCALPHA)
    # Wrought-iron outer frame + dark timber plank
    pygame.draw.rect(plaque, (24, 22, 34, 235), (0, 0, mid_w, badge_h + 4), border_radius=10)
    pygame.draw.rect(plaque, (76, 48, 34, 240), (4, 4, mid_w - 8, badge_h - 4), border_radius=7)
    pygame.draw.line(plaque, (52, 32, 22), (6, (badge_h + 4) // 2), (mid_w - 6, (badge_h + 4) // 2), 1)
    pygame.draw.rect(plaque, (175, 125, 65, 220), (0, 0, mid_w, badge_h + 4), 2, border_radius=10)
    # Corner rivets
    for rx, ry in [(8, 8), (mid_w - 9, 8), (8, badge_h - 5), (mid_w - 9, badge_h - 5)]:
        pygame.draw.circle(plaque, (215, 165, 85), (rx, ry), 2)
    surface.blit(plaque, (mid_x, top_y - 2))

    questions_done = max(0, min(questions_done, total_questions))
    progress_ratio = questions_done / total_questions if total_questions > 0 else 0
    draw_text(surface, "PROGRESS", mid_x + 20, top_y + 9, font_tiny, (255, 205, 85))
    count_text = f"{questions_done}/{total_questions}"
    count_x = mid_x + mid_w - 20 - font_tiny.size(count_text)[0]
    draw_text(surface, count_text, count_x, top_y + 9, font_tiny, (235, 220, 190), shadow=True)
    bar_rect = pygame.Rect(mid_x + 18, top_y + 31, mid_w - 36, 9)
    pygame.draw.rect(surface, (40, 30, 36), bar_rect, border_radius=5)
    fill_width = int(bar_rect.width * progress_ratio)
    if fill_width:
        pygame.draw.rect(
            surface, (255, 171, 62),
            (bar_rect.x, bar_rect.y, fill_width, bar_rect.height),
            border_radius=5,
        )
    pygame.draw.rect(surface, (175, 125, 65), bar_rect, 1, border_radius=5)

    # ── 3. RIGHT: Alchemical Difficulty Crest ────────────────────────────
    right_w = 216
    right_x = SCREEN_W - right_w - 22
    right_surf = pygame.Surface((right_w, badge_h), pygame.SRCALPHA)
    pygame.draw.rect(right_surf, (26, 18, 42, 225), (0, 0, right_w, badge_h), border_radius=12)
    pygame.draw.rect(right_surf, (165, 95, 235, 210), (0, 0, right_w, badge_h), 2, border_radius=12)
    pygame.draw.rect(right_surf, (210, 155, 255, 65), (3, 3, right_w - 6, badge_h - 6), 1, border_radius=9)
    surface.blit(right_surf, (right_x, top_y))

    _draw_potion_flask(surface, right_x + 26, top_y + 23, difficulty)
    draw_dropdown_indicator(surface, right_x + 198, top_y + 23)
    draw_text(surface, "DIFFICULTY", right_x + 126, top_y + 13, font_tiny, (205, 155, 255), center=True)
    draw_text(surface, difficulty.upper(), right_x + 126, top_y + 30, font_val, WHITE, center=True, shadow=True)


# ── Score popup (+10 / -5) ───────────────────
def draw_score_popup(surface, text, x, y, alpha, font):
    color = GREEN if text.startswith("+") else RED
    img = font.render(text, True, color)
    img.set_alpha(alpha)
    surface.blit(img, (x, y))


# ── Dynamic guide arrows under each house ───────────────────────────────────
def draw_proximity_house_arrow(surface, house, tick=0):
    """Draw a pulsing upward cue above/in front of a house when passing by it."""
    pulse = 0.5 + 0.5 * math.sin(tick * 0.12)
    hx = house["x"] + house["rect"].width // 2
    # Anchor right below the house front / walkway area
    ay = house["rect"].bottom - 6 - int(pulse * 5)

    col = (255, 200, 75)
    outline = (45, 25, 15)

    # Soft glow behind the arrow
    glow = pygame.Surface((34, 34), pygame.SRCALPHA)
    pygame.draw.circle(glow, (255, 195, 70, int(35 + 30 * pulse)), (17, 17), 15)
    surface.blit(glow, (hx - 17, ay - 6))

    # Upward pointer triangle
    pts = [
        (hx, ay - 8),
        (hx - 8, ay + 4),
        (hx + 8, ay + 4),
    ]
    pygame.draw.polygon(surface, col, pts)
    pygame.draw.polygon(surface, outline, pts, 1)
