# ─────────────────────────────────────────────
#  player.py  –  player state & movement
# ─────────────────────────────────────────────
import pygame
from .settings import *


class Player:
    def __init__(self, x: int, y: int, avatar="boy"):
        self.x            = float(x)
        self.y            = float(y)
        self.facing_right = True
        self.frame        = 0           # animation counter
        self.score        = 0
        self.level        = 1
        self.avatar       = avatar if avatar in ("boy", "girl") else "boy"
        self.rect         = pygame.Rect(int(self.x), int(self.y),
                                        PLAYER_SIZE, PLAYER_SIZE)

    # ── Movement ─────────────────────────────
    # Feet box used for collision (world coordinates)
    FEET_DX, FEET_DY, FEET_W, FEET_H = 10, 38, 28, 10

    def feet_rect(self, x=None, y=None):
        x = self.x if x is None else x
        y = self.y if y is None else y
        return pygame.Rect(int(x) + self.FEET_DX, int(y) + self.FEET_DY,
                           self.FEET_W, self.FEET_H)

    def _resolve_x(self, nx, dx, solids):
        for _ in range(4):
            box = self.feet_rect(nx, self.y)
            hit = next((r for r in solids if box.colliderect(r)), None)
            if hit is None:
                return nx
            nx = (hit.left - self.FEET_DX - self.FEET_W) if dx > 0 else (hit.right - self.FEET_DX)
        return self.x

    def _resolve_y(self, ny, dy, solids):
        for _ in range(4):
            box = self.feet_rect(self.x, ny)
            hit = next((r for r in solids if box.colliderect(r)), None)
            if hit is None:
                return ny
            ny = (hit.top - self.FEET_DY - self.FEET_H) if dy > 0 else (hit.bottom - self.FEET_DY)
        return self.y

    def update(self, keys, world_w=SCREEN_W, solids=None, min_y=44, max_y=None):
        if max_y is None:
            max_y = SCREEN_H - PLAYER_SIZE - 20
        dx, dy = 0, 0

        if keys[pygame.K_LEFT]  or keys[pygame.K_a]:
            dx -= PLAYER_SPEED
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += PLAYER_SPEED
            self.facing_right = True
        if keys[pygame.K_UP]    or keys[pygame.K_w]:
            dy -= PLAYER_SPEED
        if keys[pygame.K_DOWN]  or keys[pygame.K_s]:
            dy += PLAYER_SPEED

        # Axis-separated movement so the player slides along solid objects.
        nx = max(0, min(world_w - PLAYER_SIZE, self.x + dx))
        if solids and nx != self.x:
            nx = self._resolve_x(nx, dx, solids)
        self.x = nx
        ny = max(min_y, min(max_y, self.y + dy))
        if solids and ny != self.y:
            ny = self._resolve_y(ny, dy, solids)
        self.y = ny
        self.rect.topleft = (int(self.x), int(self.y))
        if dx != 0 or dy != 0:
            self.frame += 1

    # ── Score helpers ────────────────────────
    def add_score(self, delta: int):
        self.score = max(0, self.score + delta)

    def next_level(self):
        self.level += 1
