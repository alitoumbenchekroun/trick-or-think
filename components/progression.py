import math
import random

import pygame

from .font_manager import get_font
from .save_manager import COSMETIC_CATALOG
from .settings import SCREEN_H, SCREEN_W


ACHIEVEMENTS = {
    "first_steps": ("First Steps", "Answer your first question.", (114, 226, 151)),
    "speed_demon": ("Speed Demon", "Answer a question in 10 seconds or less.", (255, 190, 75)),
    "flawless_victory": ("Flawless Victory", "Clear every Adventure house without a wrong answer.", (255, 230, 126)),
    "prime_master": ("Prime Master", "Answer a prime-number challenge correctly.", (112, 197, 255)),
    "combo_king": ("Combo King", "Reach a 10-answer streak.", (225, 133, 255)),
    "candy_collector": ("Candy Collector", "Collect 100 Candies.", (255, 151, 75)),
}

COSMETIC_LABELS = {
    "top_hat": "Classic Top Hat",
    "wizard_hat": "Wizard Hat",
    "pumpkin_crown": "Pumpkin Crown",
    "math_halo": "Math Halo (π)",
    "default_cape": "Default Cape",
    "patchwork_dress": "Moonlit Patchwork Dress",
    "starlight_trail": "Starlight Trail",
    "binary_trail": "Binary Trail (0/1)",
}


class ProgressionSystem:
    def __init__(self, save_manager):
        self.save_manager = save_manager
        self.streak = 0
        self.max_streak = 0
        self.correct_total = 0
        self.wrong_total = 0
        self.wrong_this_run = False
        self.time = 0.0
        self.shake_remaining = 0.0
        self._rng = random.Random()
        self._particles = []
        self._particle_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._toast_queue = []
        self._toast = None
        self._toast_remaining = 0.0
        self._toast_duration = 0.0
        self._toast_elapsed = 0.0
        self.last_candy_award = 0

    def reset_run(self):
        self.streak = 0
        self.max_streak = 0
        self.correct_total = 0
        self.wrong_total = 0
        self.wrong_this_run = False
        self.shake_remaining = 0.0
        self.last_candy_award = 0
        self._particles.clear()

    def update(self, dt):
        dt = max(0.0, min(float(dt), 0.1))
        self.time += dt
        self.shake_remaining = max(0.0, self.shake_remaining - dt)
        if self._toast:
            self._toast_elapsed += dt
            self._toast_remaining = max(0.0, self._toast_remaining - dt)
            if self._toast_remaining <= 0:
                self._toast = None
                self._start_next_toast()
        for particle in self._particles:
            particle[0] += particle[2] * dt
            particle[1] += particle[3] * dt
            particle[3] -= 18 * dt
            particle[4] -= dt
        self._particles = [p for p in self._particles if p[4] > 0]

    def record_answer(self, correct, elapsed_seconds=0.0, topic="", eligible_reward=True):
        newly_unlocked = []
        self.last_candy_award = 0
        if not correct:
            self.wrong_total += 1
            self.wrong_this_run = True
            self.streak = 0
            self.shake_remaining = 0.28
            return {"candy": 0, "streak": 0, "unlocked": newly_unlocked}

        self.correct_total += 1
        self.streak += 1
        self.max_streak = max(self.max_streak, self.streak)
        if eligible_reward:
            multiplier = self.reward_multiplier
            self.last_candy_award = max(1, int(round(5 * multiplier)))
            self.save_manager.award_candies(self.last_candy_award)
            self._emit_combo_particles()

        if self.correct_total == 1:
            self._unlock("first_steps", newly_unlocked)
        if 0 <= elapsed_seconds <= 10:
            self._unlock("speed_demon", newly_unlocked)
        if self.streak >= 10:
            self._unlock("combo_king", newly_unlocked)
        if "prime" in str(topic).lower():
            self._unlock("prime_master", newly_unlocked)
        if self.save_manager.get_balance() >= 100:
            self._unlock("candy_collector", newly_unlocked)

        return {
            "candy": self.last_candy_award,
            "streak": self.streak,
            "unlocked": newly_unlocked,
        }

    @property
    def reward_multiplier(self):
        if self.streak >= 10:
            return 3.0
        if self.streak >= 5:
            return 2.0
        if self.streak >= 3:
            return 1.5
        return 1.0

    def complete_adventure(self):
        if self.correct_total > 0 and not self.wrong_this_run:
            unlocked = []
            self._unlock("flawless_victory", unlocked)
            return unlocked
        return []

    def check_candy_collection(self):
        unlocked = []
        if self.save_manager.get_balance() >= 100:
            self._unlock("candy_collector", unlocked)
        return unlocked

    def _unlock(self, achievement_id, newly_unlocked):
        if self.save_manager.unlock_achievement(achievement_id):
            newly_unlocked.append(achievement_id)
            self._toast_queue.append(achievement_id)
            if self._toast is None:
                self._start_next_toast()

    def _start_next_toast(self):
        if not self._toast_queue:
            return
        self._toast = self._toast_queue.pop(0)
        self._toast_duration = 3.5
        self._toast_remaining = self._toast_duration
        self._toast_elapsed = 0.0

    def _emit_combo_particles(self):
        if self.streak not in (3, 5, 10) and self.streak < 10:
            return
        color = (
            (255, 173, 68) if self.streak < 5
            else (255, 113, 62) if self.streak < 10
            else (223, 166, 255)
        )
        for _ in range(10 if self.streak in (3, 5, 10) else 2):
            angle = self._rng.random() * math.tau
            speed = self._rng.uniform(20, 75)
            self._particles.append([
                float(SCREEN_W // 2), 80.0,
                math.cos(angle) * speed,
                math.sin(angle) * speed - 28,
                self._rng.uniform(0.45, 1.0),
                color,
            ])

    def draw_combo_hud(self, surface):
        if self.streak < 3:
            return
        if self.streak >= 10:
            label, color = "x3.0  UNSTOPPABLE!", (232, 183, 255)
        elif self.streak >= 5:
            label, color = "x2.0  ON FIRE!", (255, 149, 76)
        else:
            label, color = "x1.5  COMBO!", (255, 194, 94)
        rect = pygame.Rect(SCREEN_W // 2 - 112, 55, 224, 36)
        shake = self.shake_remaining
        offset_x = int(math.sin(self.time * 64) * 3 * shake / 0.28) if shake else 0
        rect.x += offset_x
        glow = 0.82 + 0.18 * math.sin(self.time * 6)
        alpha = int(210 + 45 * glow)
        layer = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(layer, (24, 14, 35, 230), layer.get_rect(), border_radius=13)
        pygame.draw.rect(layer, (*color, alpha), layer.get_rect(), 2, border_radius=13)
        text = get_font(17, bold=True).render(label, True, color)
        layer.blit(text, text.get_rect(center=layer.get_rect().center))
        surface.blit(layer, rect)
        self._draw_combo_particles(surface)

    def _draw_combo_particles(self, surface):
        layer = self._particle_layer
        layer.fill((0, 0, 0, 0))
        for x, y, _vx, _vy, life, color in self._particles:
            radius = max(1, int(3 * min(1.0, life)))
            pygame.draw.circle(
                layer, (*color, max(0, min(220, int(life * 230)))),
                (int(x), int(y)), radius,
            )
        surface.blit(layer, (0, 0))

    def draw_toast(self, surface):
        if not self._toast:
            return
        title, description, color = ACHIEVEMENTS[self._toast]
        progress = min(1.0, self._toast_elapsed / 0.35)
        ease = 1 - (1 - progress) ** 3
        y = int(-86 + ease * 104)
        if self._toast_remaining < 0.45:
            y -= int(104 * (1 - self._toast_remaining / 0.45))
        rect = pygame.Rect(SCREEN_W // 2 - 220, y, 440, 76)
        layer = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(layer, (19, 13, 34, 238), layer.get_rect(), border_radius=15)
        pygame.draw.rect(layer, (*color, 230), layer.get_rect(), 2, border_radius=15)
        pygame.draw.circle(layer, (*color, 240), (34, 38), 15)
        pygame.draw.polygon(layer, (28, 17, 37), [(34, 28), (37, 36), (44, 37), (38, 42), (40, 49), (34, 45), (28, 49), (30, 42), (24, 37), (31, 36)])
        layer.blit(get_font(18, bold=True).render(f"Achievement: {title}", True, color), (58, 12))
        layer.blit(get_font(13).render(description, True, (225, 218, 237)), (58, 43))
        surface.blit(layer, rect)


def cosmetic_price(cosmetic_id):
    return COSMETIC_CATALOG[cosmetic_id]["price"]


def draw_cape(surface, x, y, cosmetic_id, time_value=0.0, scale=1.0):
    """Draw a cosmetic trail behind the hero before drawing the hero sprite."""
    if cosmetic_id in (None, "default_cape"):
        return
    x, y = int(x), int(y)
    if cosmetic_id == "starlight_trail":
        for index in range(7):
            phase = time_value * 3 + index * 0.9
            px = x + 8 + int((index % 3) * 12 + math.sin(phase) * 4)
            py = y + 10 + index * 5
            radius = 2 if index % 2 else 3
            pygame.draw.circle(surface, (111, 190, 255), (px, py), radius)
            pygame.draw.circle(surface, (218, 239, 255), (px, py), 1)
    elif cosmetic_id == "binary_trail":
        font = get_font(max(8, int(10 * scale)), bold=True)
        glyph_h = font.get_linesize()
        stream_top = y + int(22 * scale)
        stream_height = int(38 * scale)
        for column in range(4):
            px = x + int((2 + column * 11) * scale)
            phase = (time_value * 18 + column * 9) % stream_height
            previous = None
            for row in range(5):
                py = stream_top + int((phase + row * glyph_h) % stream_height)
                center = (px + max(2, int(4 * scale)), py + glyph_h // 2)
                if previous is not None and center[1] > previous[1]:
                    pygame.draw.line(
                        surface, (23, 106, 83), previous, center,
                        max(1, int(scale)),
                    )
                previous = center
                bit = str((column + row + int(time_value * 4)) % 2)
                color = (
                    (136, 255, 207) if row == 0
                    else (67, 218, 166) if row < 3
                    else (37, 132, 112)
                )
                glyph = font.render(bit, True, color)
                surface.blit(glyph, (px, py))
            pygame.draw.circle(
                surface, (132, 255, 210),
                (px + max(2, int(4 * scale)), stream_top + int(phase) % stream_height),
                max(1, int(2 * scale)),
            )


def draw_ghost_cosmetic(surface, x, y, cosmetic_id, time_value=0.0, scale=1.0):
    """Overlay a hat/halo on the ghost after its base sprite has been drawn.
    Pass scale to match the ghost's draw scale."""
    # top_hat is built into the ghost sprite itself; to remove it when another
    # hat is chosen we do nothing here (the caller skips drawing the ghost's
    # built-in hat by… well, the ghost sprite always draws it, so we just
    # draw the replacement on top — it covers the default hat completely).
    if cosmetic_id in (None, "top_hat"):
        return
    s = scale
    cx = int(x + 24 * s)
    cy = int(y + 1 * s)
    if cosmetic_id == "wizard_hat":
        pts = [
            (cx - int(17 * s), cy + int(2 * s)),
            (cx + int(17 * s), cy + int(2 * s)),
            (cx + int(4  * s), cy - int(30 * s)),
            (cx - int(7  * s), cy - int(28 * s)),
        ]
        pygame.draw.polygon(surface, (92, 54, 152), pts)
        pygame.draw.ellipse(surface, (62, 37, 100),
                            (cx - int(20 * s), cy - int(2 * s),
                             int(40 * s), int(8 * s)))
        pygame.draw.arc(surface, (255, 211, 85),
                        pygame.Rect(cx - int(8 * s), cy - int(19 * s),
                                    int(16 * s), int(16 * s)),
                        0, math.pi, max(1, int(2 * s)))
    elif cosmetic_id == "pumpkin_crown":
        for index in range(5):
            px = cx - int(15 * s) + index * int(7 * s)
            height = int((11 + (index % 2) * 5) * s)
            pygame.draw.polygon(surface, (226, 123, 32), [
                (px - int(4 * s), cy + int(1 * s)),
                (px - int(2 * s), cy - height),
                (px + int(1 * s), cy - int(3 * s)),
                (px + int(4 * s), cy - height + int(2 * s)),
                (px + int(5 * s), cy + int(1 * s)),
            ])
        pygame.draw.line(surface, (90, 139, 55),
                         (cx - int(5 * s), cy - int(2 * s)),
                         (cx + int(3 * s), cy - int(11 * s)),
                         max(1, int(3 * s)))
    elif cosmetic_id == "math_halo":
        pulse = int(2 * math.sin(time_value * 4))
        pygame.draw.ellipse(surface, (119, 231, 255),
                            (cx - int(19 * s), cy - int(17 * s) - pulse,
                             int(38 * s), int(11 * s)), max(1, int(2 * s)))
        glyph = get_font(max(8, int(15 * s)), bold=True).render("π", True, (255, 228, 123))
        surface.blit(glyph, glyph.get_rect(center=(cx, cy - int(24 * s) - pulse)))
