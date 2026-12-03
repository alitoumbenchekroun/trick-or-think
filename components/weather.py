"""Lightweight, procedural weather overlays for Trick or Think."""

import math
import random

import pygame

try:
    from . import settings
except ImportError:
    import settings


class WeatherSystem:
    """Draw bounded, animated weather effects over an existing scene.

    ``dt`` passed to :meth:`update` is measured in seconds. Rendering is an
    overlay only; this class does not inspect or modify events or UI state.
    """

    WEATHER_TYPES = ("starry", "blood_moon", "runic_drizzle", "spectral_mist")

    def __init__(self, width=None, height=None, weather="starry", seed=11):
        self.width = int(width if width is not None else settings.SCREEN_W)
        self.height = int(height if height is not None else settings.SCREEN_H)
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Weather dimensions must be positive")

        self._rng = random.Random(seed)
        self._time = 0.0
        self._weather = "starry"
        self._particles = {}
        self._leaves = [
            {
                "x": self._rng.uniform(0, self.width),
                "y": self._rng.uniform(self.height * 0.54, self.height * 0.96),
                "speed": self._rng.uniform(18, 38),
                "phase": self._rng.random() * math.tau,
                "size": self._rng.choice((4, 5, 6)),
                "color": self._rng.choice(
                    ((255, 142, 49), (231, 91, 52), (245, 190, 70))
                ),
            }
            for _ in range(12)
        ]
        self._static_layers = {
            name: pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            for name in self.WEATHER_TYPES
        }
        self._tint_layer = pygame.Surface(
            (self.width, self.height), pygame.SRCALPHA
        )
        self._particle_layer = pygame.Surface(
            (self.width, self.height), pygame.SRCALPHA
        )
        self._fog_sprites = self._make_fog_sprites()
        self._glyphs = self._make_glyphs()

        self._build_starry_layer()
        self._build_blood_moon_layer()
        self._build_rain_layer()
        self.set_weather(weather)

    @property
    def weather(self):
        """The currently selected weather name."""
        return self._weather

    def set_weather(self, name):
        """Select one of the supported weather effects."""
        if not isinstance(name, str):
            raise ValueError("Weather name must be a string")
        name = name.strip().lower()
        if name not in self.WEATHER_TYPES:
            raise ValueError(
                "Unknown weather {!r}; expected one of {}".format(
                    name, ", ".join(self.WEATHER_TYPES)
                )
            )
        self._weather = name
        tint = {
            "starry": (18, 30, 66),
            "blood_moon": (96, 14, 24),
            "runic_drizzle": (8, 58, 60),
            "spectral_mist": (78, 100, 128),
        }[name]
        self._tint_layer.fill((*tint, 255))

        if name not in self._particles:
            self._particles[name] = self._make_particles(name)

    def update(self, dt):
        """Advance the weather simulation by ``dt`` seconds."""
        dt = max(0.0, min(float(dt), 0.25))
        self._time += dt
        particles = self._particles.get(self._weather, ())
        if self._weather in ("blood_moon", "runic_drizzle"):
            for particle in particles:
                particle["x"] += particle["speed_x"] * dt
                particle["y"] += particle["speed_y"] * dt
                if particle["y"] > self.height + particle["size"]:
                    particle["y"] = -particle["size"]
                    particle["x"] = self._rng.uniform(0, self.width)
                if particle["x"] < -12:
                    particle["x"] = self.width + 12
                elif particle["x"] > self.width + 12:
                    particle["x"] = -12
        elif self._weather == "spectral_mist":
            for particle in particles:
                particle["x"] += particle["speed_x"] * dt
                if particle["x"] > self.width + particle["radius"]:
                    particle["x"] = -particle["radius"]
                particle["phase"] += particle["phase_speed"] * dt
            for leaf in self._leaves:
                leaf["x"] += leaf["speed"] * dt
                leaf["phase"] += dt * 2.4
                leaf["y"] += math.sin(leaf["phase"] * 0.7) * dt * 12
                if leaf["x"] > self.width + 12:
                    leaf["x"] = -12
                    leaf["y"] = self._rng.uniform(
                        self.height * 0.54, self.height * 0.96
                    )

    def draw(self, surface):
        """Composite the selected weather overlay onto ``surface``."""
        surface.blit(self._static_layers[self._weather], (0, 0))
        self._particle_layer.fill((0, 0, 0, 0))
        if self._weather == "starry":
            self._draw_starry(self._particle_layer)
            tint_alpha = 34 + int(12 * (0.5 + 0.5 * math.sin(self._time * 0.7)))
        elif self._weather == "blood_moon":
            self._draw_blood_moon(self._particle_layer)
            tint_alpha = 42 + int(20 * (0.5 + 0.5 * math.sin(self._time * 0.45)))
        elif self._weather == "runic_drizzle":
            self._draw_runic_drizzle(self._particle_layer)
            tint_alpha = 32 + int(12 * (0.5 + 0.5 * math.sin(self._time * 1.1)))
        else:
            self._draw_spectral_mist(surface)
            self._draw_spectral_leaves(self._particle_layer)
            tint_alpha = 28 + int(18 * (0.5 + 0.5 * math.sin(self._time * 0.55)))
        surface.blit(self._particle_layer, (0, 0))
        self._tint_layer.set_alpha(tint_alpha)
        surface.blit(self._tint_layer, (0, 0))

    def _build_starry_layer(self):
        layer = self._static_layers["starry"]
        rng = random.Random(1907)
        for _ in range(max(90, self.width * self.height // 6200)):
            x = rng.randrange(self.width)
            y = rng.randrange(max(1, int(self.height * 0.78)))
            radius = rng.choice((1, 1, 1, 2))
            alpha = rng.randrange(75, 190)
            pygame.draw.circle(layer, (188, 208, 255, alpha), (x, y), radius)

    def _build_blood_moon_layer(self):
        layer = self._static_layers["blood_moon"]
        moon_x = int(self.width * 0.76)
        moon_y = int(self.height * 0.2)
        radius = max(34, min(self.width, self.height) // 9)
        for extra, alpha in ((70, 5), (48, 9), (28, 15), (12, 24)):
            pygame.draw.circle(
                layer, (244, 38, 42, alpha), (moon_x, moon_y), radius + extra
            )
        pygame.draw.circle(layer, (160, 20, 32, 235), (moon_x, moon_y), radius)
        pygame.draw.circle(
            layer,
            (237, 82, 66, 215),
            (moon_x - radius // 4, moon_y - radius // 5),
            int(radius * 0.78),
        )
        pygame.draw.circle(
            layer,
            (160, 20, 32, 230),
            (moon_x + radius // 2, moon_y - radius // 3),
            int(radius * 0.72),
        )
        rng = random.Random(412)
        for _ in range(32):
            x = rng.randrange(self.width)
            y = rng.randrange(self.height)
            pygame.draw.circle(
                layer,
                (244, 87, 67, rng.randrange(22, 65)),
                (x, y),
                rng.choice((1, 1, 2)),
            )

    def _build_rain_layer(self):
        layer = self._static_layers["runic_drizzle"]
        rng = random.Random(992)
        for _ in range(max(36, self.width // 16)):
            x = rng.randrange(self.width)
            y = rng.randrange(self.height)
            pygame.draw.line(
                layer,
                (55, 194, 179, rng.randrange(12, 34)),
                (x, y),
                (x - 3, y + rng.randrange(10, 28)),
                1,
            )

    def _make_glyphs(self):
        if not pygame.font.get_init():
            pygame.font.init()
        font = pygame.font.SysFont("segoeuisymbol,arial,dejavusans", 19, bold=True)
        glyphs = []
        for glyph in ("π", "∑", "λ", "{ }", "0", "1", "∫", "Δ"):
            rendered = font.render(glyph, True, (127, 245, 220))
            rendered.set_alpha(205)
            glyphs.append(rendered)
        return glyphs

    def _make_fog_sprites(self):
        sprites = []
        for width, height in ((270, 100), (350, 126), (220, 82)):
            sprite = pygame.Surface((width, height), pygame.SRCALPHA)
            for index in range(7, 0, -1):
                inset = (7 - index) * 8
                rect = pygame.Rect(
                    inset,
                    inset // 2,
                    width - inset * 2,
                    height - inset,
                )
                alpha = max(2, 4 + index * 2)
                pygame.draw.ellipse(sprite, (173, 204, 235, alpha), rect)
            for x, y, radius in (
                (width // 4, height // 2, height // 3),
                (width // 2, height // 3, height // 2),
                (width * 3 // 4, height // 2, height // 3),
            ):
                pygame.draw.circle(
                    sprite,
                    (182, 213, 242, 11),
                    (x, y),
                    radius,
                )
            sprites.append(sprite)
        return sprites

    def _make_particles(self, weather):
        particles = []
        if weather == "starry":
            for _ in range(42):
                particles.append(
                    {
                        "x": self._rng.randrange(self.width),
                        "y": self._rng.randrange(self.height),
                        "phase": self._rng.random() * math.tau,
                        "size": self._rng.choice((1, 1, 2)),
                    }
                )
        elif weather == "blood_moon":
            for _ in range(38):
                particles.append(
                    {
                        "x": self._rng.uniform(0, self.width),
                        "y": self._rng.uniform(0, self.height),
                        "speed_x": self._rng.uniform(-5, 5),
                        "speed_y": self._rng.uniform(8, 28),
                        "size": self._rng.choice((1, 1, 2, 3)),
                    }
                )
        elif weather == "runic_drizzle":
            for _ in range(25):
                particles.append(
                    {
                        "x": self._rng.uniform(0, self.width),
                        "y": self._rng.uniform(0, self.height),
                        "speed_x": self._rng.uniform(-18, -8),
                        "speed_y": self._rng.uniform(90, 155),
                        "size": 20,
                        "glyph": self._rng.randrange(len(self._glyphs)),
                    }
                )
        else:
            for index in range(9):
                sprite = self._fog_sprites[index % len(self._fog_sprites)]
                radius = sprite.get_width() // 2
                particles.append(
                    {
                        "x": self._rng.uniform(-radius, self.width + radius),
                        "y": self._rng.uniform(
                            self.height * 0.48, self.height * 0.9
                        ),
                        "speed_x": self._rng.uniform(5, 17),
                        "phase": self._rng.random() * math.tau,
                        "phase_speed": self._rng.uniform(0.3, 0.8),
                        "radius": radius,
                        "sprite": index % len(self._fog_sprites),
                    }
                )
        return particles

    def _draw_starry(self, surface):
        for particle in self._particles["starry"]:
            pulse = 0.5 + 0.5 * math.sin(
                self._time * 2.2 + particle["phase"]
            )
            alpha = int(55 + pulse * 180)
            color = (198, 218, 255, alpha)
            pygame.draw.circle(
                surface,
                color,
                (int(particle["x"]), int(particle["y"])),
                particle["size"],
            )

    def _draw_blood_moon(self, surface):
        for particle in self._particles["blood_moon"]:
            alpha = 90 + int(75 * (0.5 + 0.5 * math.sin(
                self._time * 1.7 + particle["x"] * 0.025
            )))
            pygame.draw.circle(
                surface,
                (255, 90, 67, alpha),
                (int(particle["x"]), int(particle["y"])),
                particle["size"],
            )

    def _draw_runic_drizzle(self, particle_layer):
        for particle in self._particles["runic_drizzle"]:
            x, y = int(particle["x"]), int(particle["y"])
            pygame.draw.line(
                particle_layer,
                (88, 218, 194, 92),
                (x, y - 12),
                (x - 3, y + 9),
                1,
            )
            particle_layer.blit(self._glyphs[particle["glyph"]], (x - 7, y - 10))

    def _draw_spectral_mist(self, surface):
        for particle in self._particles["spectral_mist"]:
            sprite = self._fog_sprites[particle["sprite"]]
            sprite.set_alpha(
                115
                + int(
                    45
                    * (
                        0.5
                        + 0.5
                        * math.sin(self._time * 0.8 + particle["phase"])
                    )
                )
            )
            y = particle["y"] + math.sin(particle["phase"]) * 7
            x = int(particle["x"])
            y = int(y)
            surface.blit(sprite, (x, y))
            if x + sprite.get_width() > self.width:
                surface.blit(sprite, (x - self.width - sprite.get_width(), y))

    def _draw_spectral_leaves(self, surface):
        for leaf in self._leaves:
            x, y = int(leaf["x"]), int(leaf["y"])
            size = leaf["size"]
            angle = leaf["phase"]
            dx = math.cos(angle) * size
            dy = math.sin(angle) * size * 0.55
            points = [
                (int(x - dx), int(y - dy)),
                (int(x - dy * 0.55), int(y - dx * 0.35)),
                (int(x + dx), int(y + dy)),
                (int(x + dy * 0.55), int(y + dx * 0.35)),
            ]
            pygame.draw.polygon(surface, (*leaf["color"], 190), points)
            pygame.draw.line(
                surface, (255, 221, 143, 175),
                (int(x - dx), int(y - dy)),
                (int(x + dx), int(y + dy)), 1,
            )
