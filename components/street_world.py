# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
#  street_world.py  â€“  single-path haunted street
#
#  * World coordinates: the street is WORLD_W px wide, the window is
#    SCREEN_W px wide.  Everything on the street lives in world space.
#  * StreetCamera holds one horizontal offset.  Screen x = world x - camera.x.
#  * Houses, fences, lamps, pumpkins ... are all drawn at their *unchanged*
#    world position, shifted only by the camera offset.
#  * Collision (solids) and door interaction zones are plain world-space
#    rects, so they stay correct no matter where the camera is.
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
import math
import random
from typing import Callable, Optional

import pygame

from .settings import SCREEN_W, SCREEN_H
from . import renderer as R

# â”€â”€ World layout â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
HOUSE_COUNT   = 10
WORLD_W       = 3584
HOUSE_FIRST_X = 260
HOUSE_SPACING = 320
HOUSE_Y       = 205          # same "y" convention as draw_house()
HOUSE_W       = 136

# Vertical landmarks (match the original street art)
GROUND_Y   = int(SCREEN_H * 0.42)
ROAD_Y     = int(SCREEN_H * 0.62)
ROAD_H     = int(SCREEN_H * 0.13)
TOP_SW_Y   = ROAD_Y - 16
BOT_SW_Y   = ROAD_Y + ROAD_H
FG_Y       = BOT_SW_Y + 16
FENCE_Y    = TOP_SW_Y - 21

NORTH_WALL = 381             # bottom edge of houses / back fences (solid)
FG_FENCE_TOP = FG_Y + 1      # top edge of the foreground fence (solid)

# Player limits on the street (player.y is the sprite top-left)
PLAYER_MIN_Y = 292
PLAYER_MAX_Y = FG_FENCE_TOP - 48
PLAYER_SPAWN = (80, 420)

# Door geometry inside the house art (see renderer._render_house_to_surface)
DOOR_W, DOOR_H = 30, 40
DOOR_DX, DOOR_DY = 53, 119   # door top-left relative to house (x, y)

ZONE_HALF_W = 55
ZONE_H      = 90

CAMERA_TAU_MS = 110.0        # smoothing time-constant

PARALLAX_SKY = 0.05
PARALLAX_FAR = 0.25
PARALLAX_MID = 0.55


def _layer_w(factor: float) -> int:
    return int(SCREEN_W + factor * (WORLD_W - SCREEN_W)) + 2


# â”€â”€ Camera â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
class StreetCamera:
    """Horizontal follow-camera with smoothing and map-edge clamping."""
    MAX_X = WORLD_W - SCREEN_W

    def __init__(self):
        self.x = 0.0

    @classmethod
    def target_for(cls, focus_x: float) -> float:
        return max(0.0, min(float(cls.MAX_X), focus_x - SCREEN_W / 2))

    def snap(self, focus_x: float):
        self.x = self.target_for(focus_x)

    def update(self, focus_x: float, dt_ms: float):
        target = self.target_for(focus_x)
        k = 1.0 - math.exp(-max(0.0, dt_ms) / CAMERA_TAU_MS)
        self.x += (target - self.x) * k
        if abs(target - self.x) < 0.05:
            self.x = target
        self.x = max(0.0, min(float(self.MAX_X), self.x))

    @property
    def ix(self) -> int:
        return int(round(self.x))


# â”€â”€ Street â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
class StreetWorld:
    def __init__(self, count: int = HOUSE_COUNT):
        self.count = count
        self.slots = [self._make_slot(i) for i in range(count)]
        self.solids: list[pygame.Rect] = []
        self.lamp_xs: list[int] = []
        self.pumpkin_pts: list[tuple[int, int]] = []
        self.fence_segments: list[tuple[int, int]] = []
        self._layout_environment()
        self._sky = self._far = self._mid = self._near = self._webs = None

    # -- geometry ------------------------------------
    @staticmethod
    def _make_slot(i: int) -> dict:
        hx = HOUSE_FIRST_X + i * HOUSE_SPACING
        hy = HOUSE_Y
        door_cx = hx + DOOR_DX + DOOR_W // 2
        # Physical body of the house (walls + roof + side wall): solid.
        solid = pygame.Rect(hx - 12, hy, HOUSE_W + 18 + 24, NORTH_WALL - hy)
        # Interaction zone: in front of the door, deliberately NOT part of solid.
        zone = pygame.Rect(door_cx - ZONE_HALF_W, NORTH_WALL, ZONE_HALF_W * 2, ZONE_H)
        door = pygame.Rect(hx + DOOR_DX, hy + DOOR_DY, DOOR_W, DOOR_H)
        return {
            "x": hx, "y": hy,
            "rect": solid, "hover_rect": zone,
            "door_rect": door, "door_cx": door_cx,
            "stand_pos": (door_cx - 24, NORTH_WALL + 14 - 38),
        }

    def _layout_environment(self):
        for s in self.slots:
            self.solids.append(s["rect"].copy())

        # Back fences fill the space between houses (and both ends)
        edges = [0] + [v for s in self.slots for v in (s["rect"].left, s["rect"].right)] + [WORLD_W]
        for a, b in zip(edges[0::2], edges[1::2]):
            if b - a > 8:
                self.fence_segments.append((a, b))
                self.solids.append(pygame.Rect(a, FENCE_Y - 7, b - a, NORTH_WALL - (FENCE_Y - 7)))

        # Lamps + pumpkins in every gap between neighbouring houses
        for a, b in self.fence_segments[1:-1]:
            mid = (a + b) // 2
            self.lamp_xs.append(mid)
            self.pumpkin_pts += [(mid - 42, TOP_SW_Y + 12), (mid + 40, TOP_SW_Y + 14)]

        for lx in self.lamp_xs:
            self.solids.append(pygame.Rect(lx - 8, TOP_SW_Y + 4, 16, 12))
        for px, py in self.pumpkin_pts:
            self.solids.append(pygame.Rect(px - 9, py - 8, 18, 14))

        # Foreground fence + lower lamps
        self.solids.append(pygame.Rect(0, FG_FENCE_TOP, WORLD_W, 30))
        self.lower_lamp_xs = list(range(420, WORLD_W - 200, 640))
        for lx in self.lower_lamp_xs:
            self.solids.append(pygame.Rect(lx - 8, FG_Y + 22, 16, 10))

    # -- interaction ---------------------------------
    def nearest_house(self, feet_center: tuple[int, int]):
        """Index of the closest house whose door zone contains the point, else None."""
        fx, fy = feet_center
        best, best_d = None, 1e9
        for i, s in enumerate(self.slots):
            if s["hover_rect"].collidepoint(fx, fy):
                d = abs(fx - s["door_cx"])
                if d < best_d:
                    best, best_d = i, d
        return best

    # -- pre-rendered layers -------------------------
    def _build_layers(self):
        rng = random.Random(13)

        # Sky (very slow)
        sw = _layer_w(PARALLAX_SKY)
        sky = pygame.Surface((sw, SCREEN_H)).convert()
        sky.fill((18, 20, 46))
        pygame.draw.rect(sky, (28, 30, 64), (0, int(SCREEN_H * 0.14), sw, int(SCREEN_H * 0.24)))
        pygame.draw.rect(sky, (42, 46, 84), (0, int(SCREEN_H * 0.28), sw, int(SCREEN_H * 0.20)))
        for _ in range(70):
            sx, sy = rng.randint(4, sw - 4), rng.randint(14, 210)
            big = rng.random() < 0.35
            pygame.draw.circle(sky, (235, 240, 255), (sx, sy), 2 if big else 1)
            if big and rng.random() < 0.5:
                pygame.draw.line(sky, (200, 210, 255), (sx - 4, sy), (sx + 4, sy), 1)
                pygame.draw.line(sky, (200, 210, 255), (sx, sy - 4), (sx, sy + 4), 1)
        R._draw_full_moon(sky, int(SCREEN_W * 0.88), int(SCREEN_H * 0.16), r=34)
        self._sky = sky

        # Far silhouettes: castles on the horizon
        fw = _layer_w(PARALLAX_FAR)
        far = pygame.Surface((fw, SCREEN_H), pygame.SRCALPHA)
        castle, spire = (22, 20, 44), (28, 26, 56)
        for cx in (int(SCREEN_W * 0.76), int(SCREEN_W * 0.76) + 760):
            if cx + 80 > fw:
                continue
            pygame.draw.rect(far, castle, (cx - 65, GROUND_Y - 68, 130, 72))
            for bx in range(cx - 65, cx + 65, 16):
                pygame.draw.rect(far, castle, (bx, GROUND_Y - 78, 10, 12))
            pygame.draw.rect(far, spire, (cx - 18, GROUND_Y - 122, 36, 125))
            pygame.draw.polygon(far, spire, [(cx - 24, GROUND_Y - 122), (cx, GROUND_Y - 170), (cx + 24, GROUND_Y - 122)])
            pygame.draw.rect(far, (255, 180, 60), (cx - 6, GROUND_Y - 106, 12, 18),
                             border_top_left_radius=6, border_top_right_radius=6)
            pygame.draw.rect(far, castle, (cx + 48, GROUND_Y - 96, 24, 98))
            pygame.draw.polygon(far, castle, [(cx + 44, GROUND_Y - 96), (cx + 60, GROUND_Y - 128), (cx + 76, GROUND_Y - 96)])
        self._far = far

        # Mid: misty ground plane + distant dead trees
        mw = _layer_w(PARALLAX_MID)
        mid = pygame.Surface((mw, SCREEN_H), pygame.SRCALPHA)
        pygame.draw.rect(mid, (30, 35, 58), (0, GROUND_Y, mw, SCREEN_H - GROUND_Y))
        x = 30
        while x < mw:
            base = GROUND_Y + rng.randint(56, 84)
            R._draw_haunted_tree(mid, x, base, scale=rng.choice((0.72, 0.78, 0.85, 0.92)),
                                 flip=rng.random() < 0.5, fog_tint=True)
            x += rng.randint(190, 270)
        fog = pygame.Surface((mw, 75), pygame.SRCALPHA)
        fog.fill((75, 82, 125, 36))
        mid.blit(fog, (0, GROUND_Y + 18))
        self._mid = mid

        # Near: the street itself (parallax 1.0, shares world coordinates)
        near = pygame.Surface((WORLD_W, SCREEN_H), pygame.SRCALPHA)
        top_sw, bot_sw = TOP_SW_Y, BOT_SW_Y
        pygame.draw.rect(near, (94, 98, 126), (0, top_sw, WORLD_W, 16))
        pygame.draw.rect(near, (84, 88, 116), (0, bot_sw, WORLD_W, 16))
        pygame.draw.line(near, (128, 134, 166), (0, top_sw), (WORLD_W, top_sw), 2)
        pygame.draw.line(near, (118, 124, 156), (0, bot_sw), (WORLD_W, bot_sw), 2)
        for sx in range(0, WORLD_W, 38):
            pygame.draw.line(near, (66, 70, 94), (sx, top_sw), (sx, ROAD_Y), 1)
            pygame.draw.line(near, (60, 64, 88), (sx + 18, bot_sw), (sx + 18, bot_sw + 16), 1)
        pygame.draw.rect(near, (44, 47, 70), (0, ROAD_Y - 3, WORLD_W, 4))
        pygame.draw.rect(near, (112, 118, 148), (0, bot_sw - 2, WORLD_W, 3))
        pygame.draw.rect(near, (48, 51, 74), (0, ROAD_Y + 1, WORLD_W, ROAD_H - 3))
        pygame.draw.rect(near, (38, 41, 62), (0, ROAD_Y + 1, WORLD_W, 10))
        for row_i, cy in enumerate(range(ROAD_Y + 14, ROAD_Y + ROAD_H - 8, 14)):
            off = (row_i % 2) * 16
            for cx in range(12 + off, WORLD_W - 12, 32):
                shade = ((cx * 7 + cy * 13) % 14) - 7
                pygame.draw.rect(near, (54 + shade, 58 + shade, 84 + shade), (cx, cy, 22, 8), border_radius=3)
                pygame.draw.line(near, (68, 72, 100), (cx + 2, cy + 1), (cx + 19, cy + 1), 1)

        for a, b in self.fence_segments:
            R._draw_wood_fence(near, a + 4, b - 4, FENCE_Y, scale=1.0)
        pygame.draw.rect(near, (24, 26, 44), (0, FG_Y, WORLD_W, SCREEN_H - FG_Y))
        R._draw_wood_fence(near, 10, WORLD_W - 10, FG_Y + 6, scale=1.05)

        for lx in self.lamp_xs:
            R._draw_streetlamp(near, lx, TOP_SW_Y + 14)
        for lx in self.lower_lamp_xs:
            R._draw_streetlamp(near, lx, FG_Y + 26)
        for px, py in self.pumpkin_pts:
            R._draw_pumpkin(near, px, py, r=8)

        tx, k = 70, 0
        while tx < WORLD_W:
            R._draw_haunted_tree(near, tx, SCREEN_H - rng.choice((4, 6)),
                                 scale=rng.choice((0.82, 0.88, 0.9)), flip=bool(k % 2), fog_tint=False)
            tx += rng.randint(520, 680)
            k += 1
        for gx in range(150, WORLD_W - 100, 470):
            R._draw_tombstone(near, gx + rng.randint(-40, 40), SCREEN_H - rng.choice((12, 18)), style=rng.randint(0, 1))
        R._draw_fg_rooftops(near)
        self._near = near

        # Screen-space corner webs (do not scroll, like the HUD frame)
        webs = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        R._draw_spiderweb(webs, cx=38, cy=38, rings=4, spokes=8)
        R._draw_spiderweb(webs, cx=SCREEN_W - 38, cy=38, rings=4, spokes=8)
        self._webs = webs

    # -- drawing -------------------------------------
    def draw_backdrop(self, surface: pygame.Surface, cam_x: int,
                      before_near: Optional[Callable[[], None]] = None):
        """Sky, parallax layers and street. Houses/entities are drawn afterwards."""
        if self._near is None:
            self._build_layers()
        cam_x = max(0, min(WORLD_W - SCREEN_W, int(cam_x)))
        surface.blit(self._sky, (-int(cam_x * PARALLAX_SKY), 0))
        surface.blit(self._far, (-int(cam_x * PARALLAX_FAR), 0))
        R.draw_sky_creatures(surface)
        surface.blit(self._mid, (-int(cam_x * PARALLAX_MID), 0))
        if before_near is not None:
            before_near()
        surface.blit(self._near, (0, 0), area=pygame.Rect(cam_x, 0, SCREEN_W, SCREEN_H))
        surface.blit(self._webs, (0, 0))

    def visible_slots(self, cam_x: int):
        for i, s in enumerate(self.slots):
            sx = s["x"] - 18 - cam_x
            if sx < SCREEN_W and sx + 190 > 0:
                yield i, s


# â”€â”€ Door highlight + prompt â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def draw_door_glow(surface: pygame.Surface, door_rect: pygame.Rect, cam_x: int, t_ms: int):
    """Subtle golden/orange outline + soft halo + a few sparkles around ONE door."""
    pulse = 0.65 + 0.35 * math.sin(t_ms * 0.006)
    r = door_rect.move(-cam_x, 0)
    pad = 14
    glow = pygame.Surface((r.w + pad * 2, r.h + pad * 2), pygame.SRCALPHA)
    inner = pygame.Rect(pad, pad, r.w, r.h)
    for grow, a in ((10, 18), (6, 30), (3, 46)):
        pygame.draw.rect(glow, (255, 170, 50, int(a * pulse)), inner.inflate(grow * 2, grow * 2),
                         border_radius=6)
    pygame.draw.rect(glow, (255, 205, 90, int(210 * pulse)), inner.inflate(6, 6), 2, border_radius=4)
    pygame.draw.rect(glow, (255, 140, 30, int(130 * pulse)), inner.inflate(10, 10), 1, border_radius=6)
    surface.blit(glow, (r.x - pad, r.y - pad))

    for k in range(4):
        ph = t_ms * 0.002 + k * 1.6
        sx = r.centerx + int(math.cos(ph) * (r.w * 0.75))
        sy = r.centery + int(math.sin(ph * 1.3) * (r.h * 0.55))
        a = 0.5 + 0.5 * math.sin(t_ms * 0.01 + k * 2.1)
        if a < 0.25:
            continue
        s = 2 + int(a * 2)
        col = (255, 235, 150)
        pygame.draw.line(surface, col, (sx - s, sy), (sx + s, sy), 1)
        pygame.draw.line(surface, col, (sx, sy - s), (sx, sy + s), 1)
        surface.set_at((sx, sy), (255, 255, 230))


def draw_interaction_prompt(surface: pygame.Surface, door_rect: pygame.Rect, cam_x: int,
                            t_ms: int, font, text: str = "[E] Press E to enter"):
    """Small dark translucent box, golden border, gently floating above the door."""
    tw, th = font.size(text)
    bw, bh = tw + 22, th + 12
    bob = int(math.sin(t_ms * 0.005) * 3)
    cx = door_rect.centerx - cam_x
    bx = max(6, min(SCREEN_W - bw - 6, cx - bw // 2))
    by = door_rect.top - bh - 62 + bob

    box = pygame.Surface((bw, bh + 7), pygame.SRCALPHA)
    pygame.draw.rect(box, (14, 10, 24, 205), (0, 0, bw, bh), border_radius=8)
    pygame.draw.rect(box, (235, 180, 70, 235), (0, 0, bw, bh), 2, border_radius=8)
    tail_x = max(10, min(bw - 10, cx - bx))
    tail = [(tail_x - 6, bh - 1), (tail_x + 6, bh - 1), (tail_x, bh + 6)]
    pygame.draw.polygon(box, (14, 10, 24, 205), tail)
    pygame.draw.lines(box, (235, 180, 70, 235), False, tail, 2)
    surface.blit(box, (bx, by))
    R.draw_text(surface, text, bx + bw // 2, by + bh // 2, font, (255, 220, 130), center=True)
