import math
import random

import pygame

from .font_manager import get_font
from .settings import SCREEN_H, SCREEN_W


MODE_OPTIONS = (
    ("adventure", "Adventure Worlds", "Explore haunted houses and clear every topic.", (115, 224, 153)),
    ("time_attack", "Time Attack", "Race a 60-second clock across every subject.", (255, 177, 64)),
    ("boss", "World Boss Battles", "Answer correctly to break a boss's spell.", (220, 100, 185)),
)

BOSS_CONFIGS = {
    "pumpkin_archmage": {
        "name": "The Pumpkin Archmage",
        "subtitle": "The Lantern Tower",
        "color": (255, 135, 32),
        "subject": "probability",
        "shape": "pumpkin",
    },
    "count_calculus": {
        "name": "Count Calculus",
        "subtitle": "The Infinite Crypt",
        "color": (190, 110, 230),
        "subject": "calculus",
        "shape": "vampire",
    },
    "binary_lich": {
        "name": "The Binary Lich",
        "subtitle": "The Bit Dimension",
        "color": (90, 230, 190),
        "subject": "binary",
        "shape": "lich",
    },
}


class ModeSelectScreen:
    def __init__(self):
        self.selected = 0
        self.time = 0.0
        self.card_rects = [
            pygame.Rect(88, 178 + i * 112, SCREEN_W - 176, 88)
            for i in range(len(MODE_OPTIONS))
        ]
        self.back_rect = pygame.Rect(26, SCREEN_H - 66, 130, 42)

    def update(self, dt):
        self.time += max(0.0, min(float(dt), 0.1))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(MODE_OPTIONS)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(MODE_OPTIONS)
            elif event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
                return "back"
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                return MODE_OPTIONS[self.selected][0]
        elif event.type == pygame.MOUSEMOTION:
            for index, rect in enumerate(self.card_rects):
                if rect.collidepoint(event.pos):
                    self.selected = index
                    break
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.back_rect.collidepoint(event.pos):
                return "back"
            for index, rect in enumerate(self.card_rects):
                if rect.collidepoint(event.pos):
                    self.selected = index
                    return MODE_OPTIONS[index][0]
        return None

    def draw(self, surface):
        _draw_backdrop(surface, self.time, (10, 8, 24))
        _draw_text(surface, "CHOOSE YOUR ADVENTURE", SCREEN_W // 2, 92,
                   34, (255, 211, 117), True)
        _draw_text(surface, "Select a way to face the haunted worlds", SCREEN_W // 2, 132,
                   17, (202, 202, 222), True)
        for index, (_, title, description, color) in enumerate(MODE_OPTIONS):
            rect = self.card_rects[index]
            active = index == self.selected
            bob = int(math.sin(self.time * 2.2 + index) * 2) if active else 0
            card = rect.move(0, -bob)
            fill = (35, 25, 50) if not active else (48, 34, 62)
            pygame.draw.rect(surface, fill, card, border_radius=16)
            pygame.draw.rect(surface, color if active else (86, 74, 105),
                             card, 3 if active else 1, border_radius=16)
            pygame.draw.circle(surface, color if active else (100, 90, 115),
                               (card.x + 38, card.centery), 10)
            _draw_text(surface, title, card.x + 70, card.y + 18, 23,
                       color if active else (223, 218, 234))
            _draw_text(surface, description, card.x + 70, card.y + 53, 15,
                       (226, 220, 235))
            _draw_text(surface, "ENTER  ›", card.right - 90, card.centery, 13,
                       color if active else (150, 140, 165), True)
        pygame.draw.rect(surface, (37, 26, 54), self.back_rect, border_radius=12)
        pygame.draw.rect(surface, (148, 105, 179), self.back_rect, 2, border_radius=12)
        _draw_text(surface, "‹  BACK", self.back_rect.centerx, self.back_rect.centery,
                   15, (234, 224, 246), True)


class TimeAttackRun:
    def __init__(self, total_seconds=60):
        self.total_seconds = float(total_seconds)
        self.time_left = float(total_seconds)
        self.solved = 0
        self.correct = 0
        self.attempted = 0
        self.streak = 0
        self.max_streak = 0
        self.score = 0
        self.time_bonus = 0.0
        self.finished = False
        self.new_record = False
        self.time = 0.0
        self.summary_choice = 0

    @property
    def accuracy(self):
        return 100.0 * self.correct / self.attempted if self.attempted else 0.0

    def update(self, dt, frozen=False):
        if self.finished:
            return True
        elapsed = max(0.0, float(dt))
        self.time += min(elapsed, 0.1)
        if not frozen:
            self.time_left = max(0.0, self.time_left - elapsed)
        if self.time_left <= 0:
            self.finish()
        return self.finished

    def record_answer(self, correct, score_delta=0):
        if self.finished:
            return
        self.attempted += 1
        self.score += int(score_delta)
        if correct:
            self.solved += 1
            self.correct += 1
            self.streak += 1
            self.max_streak = max(self.max_streak, self.streak)
            self.time_bonus += 2.0
            self.time_left = min(self.total_seconds, self.time_left + 2.0)
        else:
            self.streak = 0
            self.time_left = max(0.0, self.time_left - 3.0)
            if self.time_left <= 0:
                self.finish()

    def finish(self):
        self.finished = True
        self.time_left = max(0.0, self.time_left)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (
            pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE
        ):
            return "menu"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return "menu"
        return None

    def draw_hud(self, surface, frozen=False):
        bar = pygame.Rect(SCREEN_W // 2 - 150, 12, 300, 28)
        pygame.draw.rect(surface, (15, 13, 30), bar, border_radius=12)
        fraction = max(0.0, min(1.0, self.time_left / self.total_seconds))
        color = (
            (76, 201, 240) if frozen
            else (100, 230, 145) if fraction > 0.5
            else (255, 190, 70) if fraction > 0.22
            else (238, 83, 87)
        )
        fill = bar.copy()
        fill.width = int(bar.width * fraction)
        if fill.width > 0:
            pygame.draw.rect(surface, color, fill, border_radius=12)
        pygame.draw.rect(surface, (230, 220, 245), bar, 2, border_radius=12)
        _draw_text(surface, f"{int(math.ceil(self.time_left)):02d}s",
                   bar.centerx, bar.centery, 16, (255, 250, 242), True)
        _draw_text(surface, f"SOLVED {self.solved}   STREAK {self.streak}",
                   SCREEN_W // 2, 48, 13, (236, 226, 250), True)

    def draw_summary(self, surface):
        _draw_backdrop(surface, self.time, (13, 8, 27))
        card = pygame.Rect(210, 105, 604, 430)
        pygame.draw.rect(surface, (23, 16, 40), card, border_radius=24)
        pygame.draw.rect(surface, (229, 154, 55), card, 3, border_radius=24)
        _draw_text(surface, "TIME ATTACK COMPLETE", SCREEN_W // 2, 158,
                   30, (255, 193, 81), True)
        if self.new_record:
            _draw_text(surface, "✦ NEW RECORD! ✦", SCREEN_W // 2, 205,
                       20, (255, 238, 125), True)
        stats = (
            ("Questions solved", str(self.solved)),
            ("Accuracy", f"{self.accuracy:.0f}%"),
            ("Best streak", str(self.max_streak)),
            ("Final score", str(self.score)),
        )
        for index, (label, value) in enumerate(stats):
            y = 266 + index * 44
            _draw_text(surface, label, 310, y, 18, (205, 194, 224))
            _draw_text(surface, value, 710, y, 20, (255, 222, 129), True)
        _draw_text(surface, "ENTER or click to return to the menu",
                   SCREEN_W // 2, 490, 15, (198, 187, 217), True)


class BossBattle:
    def __init__(self, difficulty, boss_id=None):
        self.difficulty = difficulty
        self.boss_id = boss_id or random.choice(tuple(BOSS_CONFIGS))
        self.config = BOSS_CONFIGS[self.boss_id]
        self.hp = 100
        self.player_hearts = 3
        self.damage = {"Beginner": 34, "Intermediate": 25, "Advanced": 20}.get(
            difficulty, 25
        )
        self.time = 0.0
        self.hit_flash = 0.0
        self.spell_flash = 0.0
        self.shake = 0.0
        self.projectile = None
        self.hearts_lost = 0
        self.defeated = False
        self.player_defeated = False
        self.chest_claimed = False

    def update(self, dt):
        dt = max(0.0, min(float(dt), 0.1))
        self.time += dt
        self.hit_flash = max(0.0, self.hit_flash - dt)
        self.spell_flash = max(0.0, self.spell_flash - dt)
        self.shake = max(0.0, self.shake - dt)
        if self.projectile:
            self.projectile[0] += self.projectile[2] * dt
            self.projectile[1] += self.projectile[3] * dt
            self.projectile[4] -= dt
            if self.projectile[4] <= 0:
                self.projectile = None

    def answer(self, correct):
        if self.defeated or self.player_defeated:
            return "done"
        if correct:
            self.hp = max(0, self.hp - self.damage)
            self.projectile = [215.0, 360.0, 965.0, -267.0, 0.75]
            self.hit_flash = 0.28
            self.shake = 0.18
            if self.hp <= 0:
                self.defeated = True
                return "victory"
            return "hit"
        self.player_hearts = max(0, self.player_hearts - 1)
        self.hearts_lost += 1
        self.spell_flash = 0.45
        self.shake = 0.28
        if self.player_hearts <= 0:
            self.player_defeated = True
            return "defeat"
        return "spell"

    def handle_event(self, event):
        if self.defeated or self.player_defeated:
            if event.type == pygame.KEYDOWN and event.key in (
                pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE
            ):
                return "menu"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                return "menu"
        return None

    def draw_hud(self, surface):
        config = self.config
        bar = pygame.Rect(278, 14, 468, 21)
        shake = int(math.sin(self.time * 68) * 5 * self.shake / 0.28) if self.shake else 0
        bar.x += shake
        pygame.draw.rect(surface, (16, 11, 27), bar, border_radius=10)
        fill = bar.copy()
        fill.width = int(bar.width * max(0.0, self.hp / 100.0))
        if fill.width:
            pygame.draw.rect(surface, config["color"], fill, border_radius=10)
        pygame.draw.rect(surface, (238, 211, 245), bar, 2, border_radius=10)
        _draw_text(surface, f"{config['name']}  ·  {self.hp}/100",
                   SCREEN_W // 2, 25, 13, (255, 246, 230), True)
        hearts = "♥ " * self.player_hearts + "♡ " * (3 - self.player_hearts)
        _draw_text(surface, f"HEARTS  {hearts.strip()}", 112, 23,
                   14, (255, 119, 130), True)
        boss_x, boss_y = 936 + shake, 160
        self._draw_sprite(surface, boss_x, boss_y, 0.55)
        if self.projectile:
            x, y = int(self.projectile[0]), int(self.projectile[1])
            pygame.draw.circle(surface, (255, 236, 124), (x, y), 9)
            pygame.draw.circle(surface, (255, 160, 57), (x, y), 14, 2)
        if self.spell_flash > 0:
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill((164, 30, 82, int(60 * self.spell_flash / 0.45)))
            spell_x = 215 + int(math.sin(self.time * 22) * 18)
            pygame.draw.circle(
                overlay, (238, 70, 125, 190),
                (spell_x, 365), int(12 + self.spell_flash * 15),
            )
            pygame.draw.circle(
                overlay, (255, 206, 132, 220),
                (spell_x, 365), 5,
            )
            surface.blit(overlay, (0, 0))
        if self.hit_flash > 0:
            pygame.draw.circle(surface, (255, 240, 150), (boss_x, boss_y), int(26 + 38 * self.hit_flash), 2)

    def draw_result(self, surface):
        _draw_backdrop(surface, self.time, (14, 8, 24))
        card = pygame.Rect(214, 116, 596, 410)
        pygame.draw.rect(surface, (27, 18, 40), card, border_radius=24)
        color = (255, 208, 112) if self.defeated else (220, 121, 165)
        pygame.draw.rect(surface, color, card, 3, border_radius=24)
        _draw_text(
            surface,
            "BOSS DEFEATED!" if self.defeated else "THE SPELL WINS THIS ROUND",
            SCREEN_W // 2, 175, 27, color, True,
        )
        self._draw_sprite(surface, SCREEN_W // 2, 280, 1.15)
        _draw_text(surface, self.config["name"], SCREEN_W // 2, 356,
                   19, (243, 230, 245), True)
        if self.defeated:
            _draw_text(surface, "Candy chest reward: 50 ✦",
                       SCREEN_W // 2, 400, 17, (255, 214, 115), True)
        else:
            _draw_text(surface, f"Hearts remaining: {self.player_hearts}",
                       SCREEN_W // 2, 400, 17, (235, 190, 208), True)
        _draw_text(surface, "ENTER or click to return to the menu",
                   SCREEN_W // 2, 472, 15, (200, 187, 215), True)

    def _draw_sprite(self, surface, cx, cy, scale):
        config = self.config
        bob = math.sin(self.time * 3.4) * 4
        cx += int(math.sin(self.time * 1.7) * 5)
        cy += int(bob)
        radius = int(27 * scale)
        glow = pygame.Surface((radius * 4, radius * 4), pygame.SRCALPHA)
        for r in range(radius * 2, radius, -4):
            alpha = max(0, int(30 * (1 - r / (radius * 2))))
            pygame.draw.circle(glow, (*config["color"], alpha), (radius * 2, radius * 2), r)
        surface.blit(glow, glow.get_rect(center=(cx, cy)))
        color = config["color"]
        if config["shape"] == "pumpkin":
            pygame.draw.ellipse(surface, (111, 45, 28), (cx - radius, cy - radius, radius * 2, radius * 2))
            for dx in (-radius // 2, 0, radius // 2):
                pygame.draw.ellipse(surface, color, (cx + dx - radius // 3, cy - radius, radius * 2 // 3, radius * 2))
            pygame.draw.polygon(surface, (255, 222, 90), [
                (cx - 14 * scale, cy), (cx - 4 * scale, cy - 8 * scale), (cx - 2 * scale, cy + 2 * scale)
            ])
            pygame.draw.polygon(surface, (255, 222, 90), [
                (cx + 14 * scale, cy), (cx + 4 * scale, cy - 8 * scale), (cx + 2 * scale, cy + 2 * scale)
            ])
            pygame.draw.arc(surface, (255, 222, 90),
                            pygame.Rect(cx - 16 * scale, cy + 3 * scale, 32 * scale, 13 * scale),
                            math.pi, math.tau, max(1, int(2 * scale)))
        elif config["shape"] == "vampire":
            pygame.draw.polygon(surface, (48, 30, 64), [
                (cx - radius, cy + radius), (cx - radius, cy - 8 * scale),
                (cx, cy - radius), (cx + radius, cy - 8 * scale), (cx + radius, cy + radius),
            ])
            pygame.draw.ellipse(surface, (220, 209, 195), (cx - radius // 2, cy - radius // 2, radius, radius))
            pygame.draw.polygon(surface, (215, 54, 74), [
                (cx - 13 * scale, cy + 3 * scale), (cx - 8 * scale, cy + 17 * scale), (cx - 3 * scale, cy + 3 * scale)
            ])
            pygame.draw.polygon(surface, (215, 54, 74), [
                (cx + 13 * scale, cy + 3 * scale), (cx + 8 * scale, cy + 17 * scale), (cx + 3 * scale, cy + 3 * scale)
            ])
        else:
            pygame.draw.circle(surface, (34, 54, 57), (cx, cy), radius)
            pygame.draw.circle(surface, (138, 220, 196), (cx, cy), radius, max(1, int(3 * scale)))
            for offset in (-10, 10):
                pygame.draw.circle(surface, (255, 75, 110), (cx + int(offset * scale), cy - int(4 * scale)),
                                   max(2, int(4 * scale)))
            pygame.draw.line(surface, color, (cx - radius, cy + 3), (cx + radius, cy + 3), 2)
        if self.hit_flash > 0:
            pygame.draw.circle(surface, (255, 250, 190), (cx, cy), radius + 7, 2)


def _draw_backdrop(surface, time_value, sky):
    surface.fill(sky)
    for i in range(40):
        x = (i * 97 + int(time_value * (4 + i % 3))) % SCREEN_W
        y = 32 + (i * 43) % (SCREEN_H - 80)
        brightness = 90 + int(70 * (0.5 + 0.5 * math.sin(time_value * 1.8 + i)))
        pygame.draw.circle(surface, (brightness, brightness, min(255, brightness + 20)), (x, y), 1)
    for i in range(4):
        x = i * 300 + 50
        pygame.draw.polygon(surface, (28, 19, 40), [
            (x - 90, SCREEN_H), (x - 90, SCREEN_H - 130),
            (x, SCREEN_H - 230), (x + 90, SCREEN_H - 130), (x + 90, SCREEN_H),
        ])
        pygame.draw.rect(surface, (41, 28, 45), (x - 52, SCREEN_H - 132, 104, 132))
        for wx in (-28, 10):
            pygame.draw.rect(surface, (116, 68, 51), (x + wx, SCREEN_H - 105, 18, 22))


def _draw_text(surface, text, x, y, size, color, center=False):
    image = get_font(size, bold=True).render(str(text), True, color)
    rect = image.get_rect()
    if center:
        rect.center = (int(x), int(y))
    else:
        rect.topleft = (int(x), int(y))
    surface.blit(image, rect)
