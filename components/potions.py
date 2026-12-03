import math
import random

import pygame

from .font_manager import get_font
from .settings import SCREEN_H, SCREEN_W


POTION_COLORS = (
    (76, 201, 240),
    (157, 78, 221),
    (255, 183, 3),
)

POTION_NAMES = (
    "Time Freeze",
    "Ghost 50/50",
    "Oracle Hint",
)

FORMULA_HINTS = {
    "equations": "Keep both sides balanced; undo addition before multiplication.",
    "matrices": "Use the same row/column position when combining matrix entries.",
    "polynomials": "Group like powers of the variable before simplifying.",
    "boolean": "Evaluate NOT first, then AND, then OR.",
    "proofs": "Start from the definitions and justify one implication at a time.",
    "basic_prob": "Probability is favorable outcomes divided by total outcomes.",
    "conditional": "Restrict the sample space to the condition that is already known.",
    "combinations": "For an unordered selection, order does not create a new outcome.",
    "py_basics": "Trace the code from the first executed line and track each variable.",
    "py_lists": "Remember that list indices start at zero.",
    "algorithms": "Count how the work grows as the input size increases.",
    "conversion": "Expand each binary digit using its matching power of two.",
    "bit_ops": "Write the bits in columns, then apply the operation to each position.",
    "sequences": "Compare consecutive terms to find a repeated difference or ratio.",
    "seq_arith": "An arithmetic sequence adds the same common difference each step.",
    "seq_geom": "A geometric sequence multiplies by the same common ratio each step.",
    "math_functions": "Substitute the input first, then evaluate the expression.",
    "function_graphs": "Track how each transformation moves the parent graph.",
    "calculus_derivatives": "The derivative gives the instantaneous rate of change.",
    "calculus_integrals": "An integral accumulates small changes across an interval.",
    "prime_numbers": "A prime number has exactly two positive factors: one and itself.",
}


class PotionSystem:
    """Run-scoped potion charges and their lightweight visual effects."""

    def __init__(self):
        self.charges = [1, 1, 1]
        self.question_token = None
        self.used_this_question = False
        self.freeze_target = None
        self.freeze_remaining = 0.0
        self.swoop_remaining = 0.0
        self.scroll_remaining = 0.0
        self.scroll_text = ""
        self.message = ""
        self.message_remaining = 0.0
        self.time = 0.0
        self.particles = []
        self.button_rects = []
        self._rng = random.Random()
        self._particle_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._effect_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        self._frost_layer = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)

    def reset_run(self):
        self.charges = [1, 1, 1]
        self.question_token = None
        self.used_this_question = False
        self.freeze_target = None
        self.freeze_remaining = 0.0
        self.swoop_remaining = 0.0
        self.scroll_remaining = 0.0
        self.scroll_text = ""
        self.message = ""
        self.message_remaining = 0.0
        self.particles.clear()

    def begin_question(self, token):
        if token != self.question_token:
            self.question_token = token
            self.used_this_question = False

    def update(self, dt):
        elapsed = max(0.0, float(dt))
        dt = min(elapsed, 0.1)
        self.time += dt
        if self.freeze_remaining > 0:
            self.freeze_remaining = max(0.0, self.freeze_remaining - elapsed)
            if self.freeze_remaining <= 0:
                self.freeze_target = None
        self.swoop_remaining = max(0.0, self.swoop_remaining - elapsed)
        self.scroll_remaining = max(0.0, self.scroll_remaining - elapsed)
        self.message_remaining = max(0.0, self.message_remaining - elapsed)
        for particle in self.particles:
            particle[0] += particle[2] * dt
            particle[1] += particle[3] * dt
            particle[4] -= dt
        self.particles = [p for p in self.particles if p[4] > 0]

    def is_frozen_for(self, target):
        return self.freeze_remaining > 0 and self.freeze_target == target

    def handle_event(self, event, question, question_token, timer_target):
        self.begin_question(question_token)
        index = None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, rect in enumerate(self.button_rects):
                if rect.collidepoint(event.pos):
                    index = i
                    break
        if index is None:
            return False
        return self.activate(index, question, timer_target)

    def activate(self, index, question, timer_target):
        if not 0 <= index < 3:
            return False
        if self.used_this_question:
            self._set_message("One potion per question.", 1.8)
            return True
        if self.charges[index] <= 0:
            self._set_message("That potion is empty for this run.", 1.8)
            return True
        if index == 0 and timer_target not in ("question", "run"):
            self._set_message("There is no active countdown to freeze.", 1.8)
            return True

        self.charges[index] -= 1
        self.used_this_question = True
        if index == 0:
            self.freeze_target = timer_target
            self.freeze_remaining = 8.0
            self._set_message("TIME FROZEN — 8 seconds!", 2.0)
            self._emit_burst(SCREEN_W - 170, SCREEN_H - 90, POTION_COLORS[index], 18)
        elif index == 1:
            self.swoop_remaining = 1.4
            clue = self._first_answer_character(question)
            if clue:
                hint = f"Spectral clue: the first answer starts with “{clue}”."
            else:
                hint = "Spectral clue: inspect the structure of the answer."
            if question is not None and hasattr(question, "set_hint"):
                question.set_hint(hint, 6200)
            self._set_message("The ghost revealed a spectral clue.", 2.0)
            self._emit_burst(SCREEN_W // 2, SCREEN_H // 2, POTION_COLORS[index], 24)
        else:
            data = question.question if question else {}
            course = data.get("course")
            theory = course.get("theory") if isinstance(course, dict) else None
            topic = data.get("topic", "")
            self.scroll_text = theory or FORMULA_HINTS.get(
                topic,
                "Identify the rule that connects the given values, then apply it carefully.",
            )
            self.scroll_remaining = 8.0
            self._set_message("Oracle scroll unsealed.", 2.0)
            self._emit_burst(SCREEN_W - 165, SCREEN_H - 150, POTION_COLORS[index], 14)
        return True

    @staticmethod
    def _first_answer_character(question):
        if question is None:
            return ""
        data = getattr(question, "question", {})
        blanks = data.get("blanks") or data.get("cells") or []
        for answers in blanks:
            if answers:
                value = str(answers[0]).strip()
                if value:
                    return value[0]
        answers = data.get("answers") or []
        if answers:
            value = str(answers[0]).strip()
            if value:
                return value[0]
        answer = data.get("answer")
        if answer is not None:
            value = str(answer).strip()
            return value[:1]
        return ""

    def _set_message(self, message, duration):
        self.message = message
        self.message_remaining = duration

    def _emit_burst(self, x, y, color, count):
        for _ in range(count):
            angle = self._rng.random() * math.tau
            speed = self._rng.uniform(24, 90)
            self.particles.append([
                float(x), float(y),
                math.cos(angle) * speed,
                math.sin(angle) * speed - 14,
                self._rng.uniform(0.45, 1.1),
                color,
            ])

    # Keep potion buttons in the visible lower-right area of the question screen.
    _BTN_W    = 56
    _BTN_GAP  = 6
    _TOTAL_BTN_W = 3 * _BTN_W + 2 * _BTN_GAP   # 180
    _SECTION_X   = SCREEN_W - _TOTAL_BTN_W - 14  # right-margin 14 px
    _SECTION_Y   = SCREEN_H - 125

    def draw_hud(self, surface):
        self.button_rects = []
        section_x = self._SECTION_X
        section_y = self._SECTION_Y

        # "SUPERPOWERS" label above the buttons so the player knows what they are
        label_font = get_font(11, bold=True)
        label_surf = label_font.render("⚗  SUPERPOWERS  ·  CLICK ONE", True, (200, 185, 230))
        surface.blit(label_surf, label_surf.get_rect(
            midtop=(section_x + self._TOTAL_BTN_W // 2, section_y)
        ))

        btn_top = section_y + label_surf.get_height() + 4

        for index, color in enumerate(POTION_COLORS):
            rect = pygame.Rect(
                section_x + index * (self._BTN_W + self._BTN_GAP),
                btn_top, self._BTN_W, 60,
            )
            self.button_rects.append(rect)
            enabled = self.charges[index] > 0 and not self.used_this_question
            base = color if enabled else (86, 82, 98)
            pygame.draw.rect(surface, (17, 15, 30), rect, border_radius=10)
            pygame.draw.rect(surface, (*base, 210), rect, 2, border_radius=10)
            cx, cy = rect.centerx, rect.y + 24
            pygame.draw.polygon(surface, (24, 22, 38), [
                (cx - 9, cy - 13), (cx + 9, cy - 13),
                (cx + 7, cy - 2), (cx + 12, cy + 10),
                (cx + 7, cy + 15), (cx - 7, cy + 15),
                (cx - 12, cy + 10), (cx - 7, cy - 2),
            ])
            pygame.draw.polygon(surface, base, [
                (cx - 8, cy + 5), (cx + 8, cy + 5),
                (cx + 10, cy + 10), (cx + 6, cy + 13),
                (cx - 6, cy + 13), (cx - 10, cy + 10),
            ])
            pygame.draw.rect(surface, base, (cx - 6, cy - 18, 12, 6), border_radius=2)
            pygame.draw.rect(surface, (235, 231, 245), (cx - 2, cy - 8, 3, 10), border_radius=1)
            charge_lbl = get_font(11, bold=True).render(
                f"× {self.charges[index]}", True,
                (244, 241, 252) if enabled else (145, 140, 155),
            )
            surface.blit(charge_lbl, charge_lbl.get_rect(center=(cx, rect.bottom + 5)))

            # Short name tooltip below the key label
            name_lbl = get_font(9, bold=False).render(
                POTION_NAMES[index], True,
                tuple(int(c * 0.75) for c in base) if enabled else (110, 105, 120),
            )
            surface.blit(name_lbl, name_lbl.get_rect(
                midtop=(cx, rect.bottom + 16)
            ))

        if self.freeze_remaining > 0:
            label = get_font(15, bold=True).render(
                f"FROZEN {self.freeze_remaining:0.1f}s", True, POTION_COLORS[0]
            )
            surface.blit(label, label.get_rect(midtop=(SCREEN_W - 116, 10)))

        if self.message_remaining > 0 and self.message:
            alpha = min(255, int(255 * min(1.0, self.message_remaining / 0.25)))
            panel = pygame.Surface((440, 42), pygame.SRCALPHA)
            pygame.draw.rect(panel, (12, 10, 25, 220), panel.get_rect(), border_radius=12)
            pygame.draw.rect(panel, (224, 190, 255, alpha), panel.get_rect(), 2, border_radius=12)
            text = get_font(15, bold=True).render(self.message, True, (240, 230, 255))
            panel.blit(text, text.get_rect(center=panel.get_rect().center))
            panel.set_alpha(alpha)
            surface.blit(panel, panel.get_rect(midtop=(SCREEN_W // 2, 60)))

        particle_layer = self._particle_layer
        particle_layer.fill((0, 0, 0, 0))
        for x, y, _vx, _vy, life, color in self.particles:
            alpha = max(0, min(220, int(220 * min(1.0, life))))
            radius = max(1, int(3 * min(1.0, life)))
            pygame.draw.circle(particle_layer, (*color, alpha), (int(x), int(y)), radius)
        surface.blit(particle_layer, (0, 0))

        if self.freeze_remaining > 0:
            self._draw_frost_vignette(surface)
        if self.swoop_remaining > 0:
            self._draw_ghost_swoop(surface)
        if self.scroll_remaining > 0:
            self._draw_scroll(surface)

    def _draw_frost_vignette(self, surface):
        overlay = self._frost_layer
        overlay.fill((0, 0, 0, 0))
        alpha = int(16 + 8 * (0.5 + 0.5 * math.sin(self.time * 4)))
        for i in range(7):
            inset = i * 7
            pygame.draw.rect(
                overlay, (76, 201, 240, max(0, alpha - i * 2)),
                (inset, inset, SCREEN_W - inset * 2, SCREEN_H - inset * 2),
                2, border_radius=28,
            )
        for index in range(12):
            x = (index * 91 + int(self.time * 31)) % SCREEN_W
            y = int((index * 59 + self.time * 42) % SCREEN_H)
            pygame.draw.line(overlay, (203, 244, 255, 100), (x, y), (x + 2, y + 6), 2)
        surface.blit(overlay, (0, 0))

    def _draw_ghost_swoop(self, surface):
        progress = 1.0 - self.swoop_remaining / 1.4
        x = int(-80 + progress * (SCREEN_W + 160))
        y = int(SCREEN_H * 0.42 + math.sin(progress * math.tau * 2) * 32)
        layer = self._effect_layer
        layer.fill((0, 0, 0, 0))
        pygame.draw.circle(layer, (128, 74, 188, 130), (x, y + 12), 28)
        pygame.draw.circle(layer, (190, 130, 245, 220), (x, y), 19)
        pygame.draw.circle(layer, (20, 15, 34, 255), (x - 6, y - 2), 3)
        pygame.draw.circle(layer, (20, 15, 34, 255), (x + 6, y - 2), 3)
        for _ in range(2):
            angle = self._rng.random() * math.tau
            px = x + math.cos(angle) * self._rng.uniform(14, 30)
            py = y + math.sin(angle) * self._rng.uniform(9, 24)
            pygame.draw.circle(layer, (164, 105, 220, 130), (int(px), int(py)), 4)
        surface.blit(layer, (0, 0))

    def _draw_scroll(self, surface):
        panel = pygame.Surface((260, 96), pygame.SRCALPHA)
        pygame.draw.rect(panel, (28, 19, 30, 238), panel.get_rect(), border_radius=10)
        pygame.draw.rect(panel, (255, 183, 3, 240), panel.get_rect(), 2, border_radius=10)
        pygame.draw.line(panel, (255, 214, 116, 210), (12, 25), (248, 25), 1)
        title = get_font(15, bold=True).render("ORACLE SCROLL", True, (255, 207, 89))
        panel.blit(title, (12, 7))
        words = self.scroll_text.split()
        line, lines = "", []
        font = get_font(12)
        for word in words:
            candidate = (line + " " + word).strip()
            if font.size(candidate)[0] <= 230:
                line = candidate
            else:
                lines.append(line)
                line = word
        if line:
            lines.append(line)
        for i, text in enumerate(lines[:3]):
            panel.blit(font.render(text, True, (240, 229, 204)), (12, 33 + i * 17))
        alpha = min(255, int(255 * min(1.0, self.scroll_remaining / 0.3)))
        panel.set_alpha(alpha)
        surface.blit(panel, panel.get_rect(topright=(SCREEN_W - 18, 115)))
