import math
import random

import pygame

from .settings import SCREEN_H, SCREEN_W
from .street_world import FENCE_Y, ROAD_H, ROAD_Y, WORLD_W


_COAT_COLORS = (
    (63, 49, 83),
    (48, 57, 70),
    (74, 45, 59),
    (43, 69, 68),
)
_SKIN_COLORS = (
    (125, 184, 145),
    (112, 170, 155),
    (151, 190, 133),
    (105, 159, 146),
)
_GROAN_FONT = None


class Zombie:
    """A decorative shambling zombie confined to one roadside border."""

    def __init__(self, x, ground_y, border, direction, speed, scale,
                 coat, skin, accessory, seed):
        self.x = float(x)
        if border not in ("upper", "lower"):
            raise ValueError(f"Unknown zombie border: {border}")
        self.border = border
        road_bottom_y = ROAD_Y + ROAD_H
        if border == "upper":
            ground_y = max(FENCE_Y + 20, min(ROAD_Y - 8, ground_y))
        else:
            ground_y = max(road_bottom_y + 90, min(SCREEN_H - 12, ground_y))
        self.ground_y = float(ground_y)
        self.direction = direction
        self.speed = speed
        self.scale = scale
        self.coat = coat
        self.skin = skin
        self.accessory = accessory
        self.phase = seed * 0.71
        self.time = 0.0
        self.pause_timer = 0.0
        self.pause_in = 3.2 + (seed % 7) * 0.57
        self.bubble_timer = 0.0
        self.bubble = ("?", "π", "zZz")[seed % 3]
        self._rng = random.Random(seed * 131 + 19)
        self.min_x = 40.0
        self.max_x = WORLD_W - 40.0

    def update(self, dt):
        seconds = max(0.0, min(float(dt), 0.1))
        self.time += seconds
        self.bubble_timer = max(0.0, self.bubble_timer - seconds)

        if self.pause_timer > 0:
            self.pause_timer = max(0.0, self.pause_timer - seconds)
            return

        self.pause_in -= seconds
        if self.pause_in <= 0:
            self.pause_timer = self._rng.uniform(0.65, 1.2)
            self.pause_in = self._rng.uniform(3.4, 6.5)
            self.bubble = self._rng.choice(("?", "π", "zZz"))
            self.bubble_timer = self.pause_timer
            return

        self.x += self.direction * self.speed * seconds
        if self.x < self.min_x:
            self.x = self.min_x + (self.min_x - self.x)
            self.direction = 1
        elif self.x > self.max_x:
            self.x = self.max_x - (self.x - self.max_x)
            self.direction = -1
        self.phase += seconds * (6.2 + self.speed * 0.07)

    def _render(self):
        image = pygame.Surface((76, 76), pygame.SRCALPHA)
        bob = int(max(0.0, math.sin(self.phase * 0.55)) * 2)
        wobble = int(math.sin(self.phase * 0.47) * 2)
        arm_sway = math.sin(self.phase * 0.82) * 3.5
        stride_left = math.sin(self.phase) * 4.5
        stride_right = math.sin(self.phase * 0.73 + math.pi) * 3.0
        groan = self.pause_timer > 0
        if groan:
            bob = 0
            arm_sway = math.sin(self.time * 2.2) * 1.5

        # A soft, layered shadow anchors the feet to the grass.
        pygame.draw.ellipse(image, (3, 5, 13, 34), (17, 66, 42, 9))
        pygame.draw.ellipse(image, (3, 5, 13, 55), (22, 68, 32, 6))
        pygame.draw.ellipse(image, (3, 5, 13, 72), (27, 69, 22, 4))

        coat_dark = tuple(max(0, channel - 22) for channel in self.coat)
        coat_light = tuple(min(255, channel + 24) for channel in self.coat)
        skin_shadow = tuple(max(0, channel - 28) for channel in self.skin)

        # Two uneven legs and patched boots make the limp readable in silhouette.
        for leg_x, stride, leg_color in (
            (33, stride_left, coat_dark),
            (43, stride_right, coat_light),
        ):
            knee_x = int(leg_x + stride * 0.55 + wobble * 0.25)
            foot_x = int(leg_x + stride)
            pygame.draw.polygon(image, leg_color, [
                (leg_x - 3, 51 - bob), (leg_x + 3, 51 - bob),
                (knee_x + 3, 63 - bob), (foot_x + 4, 68 - bob),
                (foot_x - 4, 69 - bob), (knee_x - 3, 63 - bob),
            ])
            pygame.draw.line(image, (28, 27, 39), (foot_x - 4, 69 - bob),
                             (foot_x + 5, 69 - bob), 2)
            pygame.draw.line(image, coat_light, (leg_x - 1, 57 - bob),
                             (leg_x + 2, 60 - bob), 1)

        body_x = 38 + wobble
        pygame.draw.polygon(image, coat_dark, [
            (body_x - 11, 34 - bob), (body_x + 10, 34 - bob),
            (body_x + 13, 54 - bob), (body_x + 9, 60 - bob),
            (body_x + 3, 56 - bob), (body_x - 3, 61 - bob),
            (body_x - 10, 56 - bob), (body_x - 14, 53 - bob),
        ])
        pygame.draw.polygon(image, self.coat, [
            (body_x - 8, 36 - bob), (body_x + 8, 36 - bob),
            (body_x + 9, 53 - bob), (body_x + 3, 56 - bob),
            (body_x - 2, 53 - bob), (body_x - 8, 57 - bob),
        ])
        pygame.draw.line(image, coat_light, (body_x - 6, 39 - bob),
                         (body_x - 3, 51 - bob), 2)
        pygame.draw.line(image, (26, 24, 37), (body_x + 2, 38 - bob),
                         (body_x + 5, 52 - bob), 1)
        pygame.draw.line(image, (175, 151, 103), (body_x - 7, 48 - bob),
                         (body_x + 7, 49 - bob), 1)

        # Long reaching arms sway independently from the body.
        arm_y = 40 - bob
        left_elbow = (body_x - 15, int(arm_y - arm_sway))
        right_elbow = (body_x + 15, int(arm_y + arm_sway * 0.65))
        pygame.draw.line(image, skin_shadow, (body_x - 8, arm_y), left_elbow, 6)
        pygame.draw.line(image, self.skin, (body_x + 8, arm_y), right_elbow, 6)
        pygame.draw.line(image, self.skin, left_elbow, (15, int(arm_y - 2 - arm_sway)), 4)
        pygame.draw.line(image, skin_shadow, right_elbow, (61, int(arm_y - 1 + arm_sway)), 4)
        pygame.draw.circle(image, self.skin, (14, int(arm_y - 2 - arm_sway)), 4)
        pygame.draw.circle(image, self.skin, (62, int(arm_y - 1 + arm_sway)), 4)
        for hand_x, hand_y in (
            (14, int(arm_y - 2 - arm_sway)),
            (62, int(arm_y - 1 + arm_sway)),
        ):
            pygame.draw.line(image, self.skin, (hand_x, hand_y),
                             (hand_x + (-3 if hand_x < 38 else 3), hand_y - 4), 2)

        # Ears, neck and head.
        head_x = body_x + int(math.sin(self.time * 0.8) * (2 if groan else 1))
        head_y = 27 - bob
        pygame.draw.circle(image, skin_shadow, (head_x - 12, head_y + 1), 5)
        pygame.draw.circle(image, skin_shadow, (head_x + 12, head_y + 1), 5)
        pygame.draw.circle(image, self.skin, (head_x - 12, head_y + 1), 3)
        pygame.draw.circle(image, self.skin, (head_x + 12, head_y + 1), 3)
        pygame.draw.rect(image, skin_shadow, (head_x - 5, 35 - bob, 10, 8))
        pygame.draw.circle(image, skin_shadow, (head_x, head_y), 14)
        pygame.draw.circle(image, self.skin, (head_x, head_y - 1), 12)
        pygame.draw.ellipse(image, tuple(min(255, c + 22) for c in self.skin),
                            (head_x - 8, head_y - 9, 10, 8))

        # Messy hair, pale glowing eyes, and a tiny stitched cheek scar.
        pygame.draw.polygon(image, (30, 27, 42), [
            (head_x - 12, head_y - 5), (head_x - 13, head_y - 14),
            (head_x - 7, head_y - 11), (head_x - 4, head_y - 17),
            (head_x + 1, head_y - 12), (head_x + 7, head_y - 16),
            (head_x + 12, head_y - 9), (head_x + 12, head_y - 4),
        ])
        pygame.draw.line(image, (55, 45, 66), (head_x - 9, head_y - 11),
                         (head_x - 7, head_y - 15), 2)

        eye_glow = pygame.Surface((76, 76), pygame.SRCALPHA)
        eye_alpha = 55 if groan else 95
        for eye_x in (head_x - 5, head_x + 5):
            pygame.draw.circle(eye_glow, (255, 222, 92, eye_alpha),
                               (eye_x, head_y - 1), 6)
        image.blit(eye_glow, (0, 0))
        pygame.draw.ellipse(image, (255, 237, 142), (head_x - 8, head_y - 4, 5, 4))
        pygame.draw.ellipse(image, (255, 237, 142), (head_x + 3, head_y - 4, 5, 4))
        pygame.draw.circle(image, (43, 42, 40), (head_x - 6, head_y - 2), 1)
        pygame.draw.circle(image, (43, 42, 40), (head_x + 5, head_y - 2), 1)
        pygame.draw.line(image, (79, 82, 71), (head_x - 4, head_y + 5),
                         (head_x + 4, head_y + 5), 1)
        pygame.draw.line(image, (83, 55, 61), (head_x + 5, head_y + 7),
                         (head_x + 10, head_y + 5), 1)
        for stitch_x in (head_x + 6, head_x + 9):
            pygame.draw.line(image, (223, 202, 164), (stitch_x, head_y + 5),
                             (stitch_x - 1, head_y + 8), 1)

        if self.accessory == "hat":
            pygame.draw.polygon(image, (42, 34, 65), [
                (head_x - 12, head_y - 11), (head_x + 10, head_y - 12),
                (head_x + 5, head_y - 19), (head_x - 2, head_y - 24),
                (head_x - 5, head_y - 16), (head_x - 14, head_y - 15),
            ])
            pygame.draw.line(image, (198, 155, 72), (head_x - 12, head_y - 12),
                             (head_x + 10, head_y - 13), 2)
            pygame.draw.rect(image, (224, 180, 77),
                             (head_x - 2, head_y - 15, 5, 4), 1)
        elif self.accessory == "bandage":
            pygame.draw.line(image, (230, 219, 183), (head_x - 7, head_y - 7),
                             (head_x + 7, head_y - 10), 3)
            pygame.draw.line(image, (155, 153, 127), (head_x - 2, head_y - 8),
                             (head_x - 1, head_y - 6), 1)
            pygame.draw.line(image, (155, 153, 127), (head_x + 3, head_y - 9),
                             (head_x + 4, head_y - 7), 1)

        if self.phase % (math.tau * 2) > math.pi:
            pygame.draw.line(image, (153, 113, 72), (body_x + 5, 43 - bob),
                             (body_x + 9, 46 - bob), 1)

        if self.direction < 0:
            image = pygame.transform.flip(image, True, False)
        size = max(1, int(76 * self.scale))
        if size != 76:
            image = pygame.transform.smoothscale(image, (size, size))
        return image

    def draw(self, surface, camera_x):
        screen_x = int(round(self.x - camera_x))
        if screen_x < -48 or screen_x > SCREEN_W + 48:
            return
        image = self._render()
        top = int(round(self.ground_y - 72 * self.scale))
        surface.blit(image, image.get_rect(centerx=screen_x, top=top))

        if self.bubble_timer > 0:
            global _GROAN_FONT
            if _GROAN_FONT is None:
                _GROAN_FONT = pygame.font.Font(None, 13)
            alpha = min(220, int(220 * min(1.0, self.bubble_timer / 0.2)))
            bubble = _GROAN_FONT.render(self.bubble, True, (238, 230, 188))
            bubble.set_alpha(alpha)
            bubble_rect = bubble.get_rect(midbottom=(screen_x, top - 2))
            cloud = pygame.Surface((bubble_rect.width + 8, bubble_rect.height + 6),
                                   pygame.SRCALPHA)
            pygame.draw.ellipse(cloud, (21, 22, 34, alpha), cloud.get_rect())
            pygame.draw.ellipse(cloud, (171, 183, 142, alpha), cloud.get_rect(), 1)
            cloud.blit(bubble, bubble.get_rect(center=cloud.get_rect().center))
            surface.blit(cloud, (bubble_rect.left - 4, bubble_rect.top - 3))


class ZombieManager:
    """Keeps decorative zombies in upper and lower strips outside the road."""

    def __init__(self, count_per_border=8):
        self.road_top_y = ROAD_Y
        self.road_bottom_y = ROAD_Y + ROAD_H
        upper_min, upper_max = FENCE_Y + 20, self.road_top_y - 8
        # Leave enough space above the feet anchor for the tallest scaled sprite.
        lower_min, lower_max = self.road_bottom_y + 66, SCREEN_H - 12
        rng = random.Random(2407)
        self.upper = []
        self.lower = []

        for index in range(count_per_border):
            base_x = (index + 0.5) * WORLD_W / count_per_border
            jitter = rng.uniform(-WORLD_W / (count_per_border * 4),
                                 WORLD_W / (count_per_border * 4))
            x = max(40, min(WORLD_W - 40, base_x + jitter))
            coat = _COAT_COLORS[index % len(_COAT_COLORS)]
            skin = _SKIN_COLORS[index % len(_SKIN_COLORS)]
            accessory = ("hat", "bandage", None, None)[index % 4]
            scale = rng.uniform(0.72, 0.85)
            direction = rng.choice((-1, 1))
            speed = rng.uniform(14, 24)
            self.upper.append(Zombie(
                x, rng.uniform(upper_min, upper_max), "upper", direction, speed,
                scale, coat, skin, accessory, index + 1,
            ))

            lower_x = max(40, min(WORLD_W - 40, x + rng.uniform(-140, 140)))
            self.lower.append(Zombie(
                lower_x, rng.uniform(lower_min, lower_max), "lower", -direction,
                rng.uniform(12, 21), rng.uniform(0.72, 0.85),
                _COAT_COLORS[(index + 2) % len(_COAT_COLORS)],
                _SKIN_COLORS[(index + 1) % len(_SKIN_COLORS)],
                ("bandage", None, "hat", None)[index % 4],
                index + count_per_border + 1,
            ))

    def update(self, dt):
        for zombie in self.upper:
            zombie.update(dt)
        for zombie in self.lower:
            zombie.update(dt)

    def draw_upper(self, surface, camera_x):
        for zombie in sorted(self.upper, key=lambda item: item.ground_y):
            zombie.draw(surface, camera_x)

    def draw_lower(self, surface, camera_x):
        for zombie in sorted(self.lower, key=lambda item: item.ground_y):
            zombie.draw(surface, camera_x)
