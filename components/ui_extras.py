import math

import pygame

from .font_manager import get_font
from .progression import (
    ACHIEVEMENTS,
    COSMETIC_LABELS,
    draw_cape,
    draw_ghost_cosmetic,
)
from .renderer import draw_ghost, draw_player
from .save_manager import COSMETIC_CATALOG
from .settings import SCREEN_H, SCREEN_W, SUBJECTS


_COSMETIC_ORDER = (
    "top_hat", "wizard_hat", "pumpkin_crown", "math_halo",
    "default_cape", "patchwork_dress", "starlight_trail", "binary_trail",
)

GRIMOIRE_NOTES = {
    "algebra": ("Arithmetic & Algebra", "Balance both sides of an equation.",
                "ax + b = c  →  x = (c - b) / a", "if a != 0:\n    x = (c - b) / a"),
    "logic": ("Logic", "Truth values combine through logical operators.",
              "¬P,  P ∧ Q,  P ∨ Q", "if premise and evidence:\n    conclusion = True"),
    "probability": ("Probability", "Measure outcomes relative to a sample space.",
                    "P(A) = favorable / total", "probability = favorable / total"),
    "sequences": ("Sequences", "Spot a repeated difference, ratio, or recurrence.",
                  "aₙ = a₁ + (n - 1)d", "next_term = current_term + difference"),
    "linear_algebra": ("Linear Algebra", "Systems can be represented with vectors and matrices.",
                       "A x = b", "solution = solve(matrix_A, vector_b)"),
    "functions": ("Functions", "A function maps each valid input to one output.",
                  "y = f(x)", "def f(x):\n    return rule(x)"),
    "calculus": ("Calculus", "Derivatives measure change; integrals accumulate it.",
                 "d/dx ∫ f(x) dx = f(x)", "rate = change_in_y / change_in_x"),
    "arithmetic_z": ("Arithmetic", "Divisibility and remainders reveal number structure.",
                     "a mod m = r", "remainder = a % modulus"),
    "primes": ("Prime Numbers", "A prime has exactly two positive divisors.",
               "n is prime iff no d in [2, √n] divides n",
               "is_prime = n > 1 and all(n % d for d in range(2, isqrt(n) + 1))"),
    "python": ("Coding & Algorithms", "Trace values and loops to understand a program.",
               "O(n) — work grows with input size", "for item in items:\n    process(item)"),
    "binary": ("Binary & Bits", "Each binary digit represents a power of two.",
               "1010₂ = 1·8 + 0·4 + 1·2 + 0·1", "value = sum(bit * 2**i for i, bit in enumerate(bits))"),
}


class _BaseOverlay:
    title = "TRICK OR THINK"

    def __init__(self):
        self.time = 0.0
        self.back_rect = pygame.Rect(28, SCREEN_H - 62, 132, 42)

    def update(self, dt):
        self.time += max(0.0, min(float(dt), 0.1))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
            return "back"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.back_rect.collidepoint(event.pos):
            return "back"
        return None

    def _draw_shell(self, surface, subtitle=""):
        surface.fill((12, 9, 25))
        for index in range(35):
            x = (index * 103 + int(self.time * (3 + index % 4))) % SCREEN_W
            y = (index * 67) % (SCREEN_H - 55)
            pulse = 100 + int(90 * (0.5 + 0.5 * math.sin(self.time * 2 + index)))
            pygame.draw.circle(surface, (pulse, pulse, min(255, pulse + 25)), (x, y), 1)
        _draw_text(surface, self.title, SCREEN_W // 2, 45, 28, (255, 201, 105), True)
        if subtitle:
            _draw_text(surface, subtitle, SCREEN_W // 2, 78, 14, (196, 186, 218), True)
        pygame.draw.rect(surface, (38, 27, 57), self.back_rect, border_radius=12)
        pygame.draw.rect(surface, (173, 120, 194), self.back_rect, 2, border_radius=12)
        _draw_text(surface, "‹  BACK", self.back_rect.centerx, self.back_rect.centery,
                   15, (239, 225, 246), True)


class ShopScreen(_BaseOverlay):
    title = "CANDY SHOP"

    # Category accent colours for card backgrounds
    _CAT_COLORS = {
        "hat":   (80,  50, 110),
        "cape":  (110, 40,  60),
        "trail": (30,  80, 100),
    }
    _CAT_ICONS = {
        "hat":   "🎩",
        "cape":  "🧣",
        "trail": "✨",
    }

    def __init__(self, save_manager, avatar="boy"):
        super().__init__()
        self.save_manager = save_manager
        self.avatar = avatar
        self.selected = 0       # gold-bordered card (owned / equipped)
        self.hovered  = None    # teal-bordered card (mouse hover – preview only)

        # Two columns of cards on the left side, big preview on the right
        card_w, card_h = 310, 86
        col_gap, row_gap = 12, 12
        col0_x, start_y = 42, 110
        self.cards = [
            pygame.Rect(
                col0_x + (index % 2) * (card_w + col_gap),
                start_y + (index // 2) * (card_h + row_gap),
                card_w, card_h,
            )
            for index in range(len(_COSMETIC_ORDER))
        ]
        # Wide preview panel on the right
        self.preview_rect = pygame.Rect(690, 110, 310, 460)
        self.action_rect = pygame.Rect(
            self.preview_rect.centerx - 72, self.preview_rect.bottom - 74, 144, 32
        )
        self.notice = ""
        self.notice_timer = 0.0

    def update(self, dt):
        super().update(dt)
        self.notice_timer = max(0.0, self.notice_timer - dt)
        mx, my = pygame.mouse.get_pos()
        win = pygame.display.get_window_size()
        from .settings import SCREEN_W as SW, SCREEN_H as SH
        sx = int(mx * SW / win[0]) if win[0] else mx
        sy = int(my * SH / win[1]) if win[1] else my
        if (
            not any(rect.collidepoint(sx, sy) for rect in self.cards)
            and not self.preview_rect.collidepoint(sx, sy)
        ):
            self.hovered = None

    def handle_event(self, event):
        result = super().handle_event(event)
        if result:
            return result
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                self.selected = (self.selected - 1) % len(_COSMETIC_ORDER)
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                self.selected = (self.selected + 1) % len(_COSMETIC_ORDER)
            elif event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 2) % len(_COSMETIC_ORDER)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 2) % len(_COSMETIC_ORDER)
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self._purchase_or_equip(_COSMETIC_ORDER[self.selected])
        elif event.type == pygame.MOUSEMOTION:
            for index, rect in enumerate(self.cards):
                if rect.collidepoint(event.pos):
                    self.hovered = index
                    break
            else:
                if not self.preview_rect.collidepoint(event.pos):
                    self.hovered = None
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.action_rect.collidepoint(event.pos):
                cosmetic_id = self._preview_cosmetic_id()
                self.selected = _COSMETIC_ORDER.index(cosmetic_id)
                self._purchase_or_equip(cosmetic_id)
                return None
            for index, rect in enumerate(self.cards):
                if rect.collidepoint(event.pos):
                    self.selected = index
                    self.hovered = index
                    break
        return None

    def _preview_cosmetic_id(self):
        index = self.hovered if self.hovered is not None else self.selected
        return _COSMETIC_ORDER[index]

    def _purchase_or_equip(self, cosmetic_id):
        if cosmetic_id in self.save_manager.get_unlocked_cosmetics():
            self.save_manager.equip_cosmetic(cosmetic_id)
            self.notice = f"Equipped {COSMETIC_LABELS[cosmetic_id]}."
        elif self.save_manager.unlock_cosmetic(cosmetic_id):
            self.save_manager.equip_cosmetic(cosmetic_id)
            self.notice = f"Unlocked & equipped {COSMETIC_LABELS[cosmetic_id]}!"
        else:
            price = COSMETIC_CATALOG[cosmetic_id]["price"]
            self.notice = f"Need {price} ✦ candies to unlock this."
        self.notice_timer = 2.5

    # ── cards ──────────────────────────────────────────────────────────
    def draw(self, surface):
        self._draw_shell(surface, "Spend Candies on hats, capes, and magical trails")

        # Balance badge top-right
        bal = self.save_manager.get_balance()
        bal_surf = get_font(16, bold=True).render(f"✦  {bal}  Candies", True, (255, 214, 116))
        bal_rect = bal_surf.get_rect(topright=(SCREEN_W - 22, 18))
        pygame.draw.rect(surface, (28, 18, 42),
                         bal_rect.inflate(24, 12), border_radius=12)
        pygame.draw.rect(surface, (200, 155, 65),
                         bal_rect.inflate(24, 12), 2, border_radius=12)
        surface.blit(bal_surf, bal_rect)

        unlocked = set(self.save_manager.get_unlocked_cosmetics())
        preview_id = self._preview_cosmetic_id()

        for index, cosmetic_id in enumerate(_COSMETIC_ORDER):
            self._draw_card(surface, index, cosmetic_id, unlocked, bal)

        self._draw_preview(surface, preview_id, unlocked)

        # Notice bar
        if self.notice_timer > 0:
            alpha = min(255, int(255 * min(1.0, self.notice_timer / 0.3)))
            n_surf = get_font(14, bold=True).render(self.notice, True, (255, 221, 130))
            n_surf.set_alpha(alpha)
            surface.blit(n_surf, n_surf.get_rect(
                midbottom=(SCREEN_W // 2, SCREEN_H - 14)
            ))

    def _draw_card(self, surface, index, cosmetic_id, unlocked, balance):
        rect   = self.cards[index]
        owned  = cosmetic_id in unlocked
        can_afford = balance >= COSMETIC_CATALOG[cosmetic_id]["price"]
        is_sel = index == self.selected
        is_hov = index == self.hovered
        cat    = COSMETIC_CATALOG[cosmetic_id]["category"]

        # Background gradient tinted by category
        bg_col = self._CAT_COLORS.get(cat, (50, 40, 70))
        if not owned and not can_afford:
            bg_col = tuple(c // 3 for c in bg_col)
        card_surf = pygame.Surface(rect.size, pygame.SRCALPHA)
        for row in range(rect.height):
            t = row / max(1, rect.height - 1)
            r = int(bg_col[0] * (1 - t * 0.4))
            g = int(bg_col[1] * (1 - t * 0.4))
            b = int(bg_col[2] * (1 - t * 0.4))
            pygame.draw.line(card_surf, (r, g, b, 230), (0, row), (rect.width, row))
        surface.blit(card_surf, rect.topleft)

        # Border
        if is_sel:
            border = (255, 199, 101); bw = 3
        elif is_hov:
            border = (80, 220, 240); bw = 2
        elif owned:
            border = (140, 110, 170); bw = 1
        else:
            border = (60, 50, 80); bw = 1
        pygame.draw.rect(surface, border, rect, bw, border_radius=13)

        # Category icon circle
        icon_cx, icon_cy = rect.x + 36, rect.centery
        pygame.draw.circle(surface, (*self._CAT_COLORS.get(cat, (50,40,70)), 200),
                           (icon_cx, icon_cy), 24)
        pygame.draw.circle(surface, border, (icon_cx, icon_cy), 24, 1)
        icon_surf = get_font(20, bold=True).render(
            self._CAT_ICONS.get(cat, "?"), True, (255, 255, 255)
        )
        surface.blit(icon_surf, icon_surf.get_rect(center=(icon_cx, icon_cy)))

        # Name
        name_col = (255, 240, 210) if owned else (190, 180, 205)
        name_surf = get_font(15, bold=True).render(
            COSMETIC_LABELS[cosmetic_id], True, name_col
        )
        surface.blit(name_surf, (rect.x + 70, rect.y + 14))

        # Category + status row
        status = (
            "EQUIPPED"
            if self.save_manager.get_equipped_cosmetic(cat) == cosmetic_id
            else "OWNED"
            if owned
            else f"{COSMETIC_CATALOG[cosmetic_id]['price']} ✦"
        )
        stat_col = (
            (100, 240, 160) if status == "EQUIPPED"
            else (140, 210, 255) if status == "OWNED"
            else (255, 185, 80) if can_afford
            else (160, 140, 160)
        )
        sub_surf = get_font(12, bold=True).render(
            f"{cat.upper()}  ·  {status}", True, stat_col
        )
        surface.blit(sub_surf, (rect.x + 70, rect.y + 46))

        # "PREVIEW" ghost tag for unowned hovered items
        if is_hov and not owned:
            tag = get_font(10, bold=True).render("PREVIEW", True, (80, 220, 240))
            surface.blit(tag, tag.get_rect(topright=(rect.right - 8, rect.top + 7)))

    # ── preview panel ───────────────────────────────────────────────────
    def _draw_preview(self, surface, selected_id, unlocked):
        panel = self.preview_rect
        pygame.draw.rect(surface, (18, 12, 32), panel, border_radius=20)
        pygame.draw.rect(surface, (130, 100, 165), panel, 2, border_radius=20)

        # Header
        _draw_text(surface, "LIVE PREVIEW", panel.centerx, panel.y + 22,
                   15, (255, 208, 112), True)

        cat = COSMETIC_CATALOG[selected_id]["category"]

        # Resolve what to display: previewing item + keep other equipped slots
        equipped_hat   = self.save_manager.get_equipped_cosmetic("hat")
        equipped_cape  = self.save_manager.get_equipped_cosmetic("cape")
        equipped_trail = self.save_manager.get_equipped_cosmetic("trail")

        preview_hat   = selected_id if cat == "hat"   else equipped_hat
        preview_cape  = selected_id if cat == "cape"  else equipped_cape
        preview_trail = selected_id if cat == "trail" else equipped_trail

        # ── Draw ghost on the right, bigger ──────────────────────────
        gx = panel.x + panel.width - 80
        gy = panel.y + 155 + int(math.sin(self.time * 2.5) * 6)
        ghost_scale = 1.8
        # Hide the built-in top-hat whenever a custom hat is previewed
        custom_hat = preview_hat and preview_hat != "top_hat"
        draw_ghost(surface, gx - int(24 * ghost_scale), gy,
                   frame=int(self.time * 10), speaking=False,
                   scale=ghost_scale, no_hat=custom_hat)
        if custom_hat:
            draw_ghost_cosmetic(
                surface,
                gx - int(24 * ghost_scale), gy,
                preview_hat, self.time, scale=ghost_scale,
            )

        # ── Draw player on the left, bigger ──────────────────────────
        px_char = panel.x + 28
        py_char = panel.y + 165
        player_scale = 1.8

        draw_cape(surface, px_char, py_char, preview_cape, self.time, player_scale)
        draw_cape(surface, px_char, py_char, preview_trail, self.time, player_scale)
        draw_player(surface, px_char, py_char,
                    facing_right=True,
                    frame=int(self.time * 15),
                    avatar=self.avatar,
                    scale=player_scale,
                    outfit=preview_cape)

        # ── Item description beneath ──────────────────────────────────
        sep_y = panel.y + 310
        pygame.draw.line(surface, (80, 65, 100),
                         (panel.x + 20, sep_y), (panel.right - 20, sep_y), 1)

        item_name = COSMETIC_LABELS[selected_id]
        price     = COSMETIC_CATALOG[selected_id]["price"]
        owned     = selected_id in unlocked
        status    = (
            "EQUIPPED"
            if self.save_manager.get_equipped_cosmetic(cat) == selected_id
            else "OWNED" if owned
            else f"{price} ✦ Candies"
        )
        stat_col = (
            (100, 240, 160) if status == "EQUIPPED"
            else (140, 210, 255) if status == "OWNED"
            else (255, 185, 80)
        )

        _draw_text(surface, item_name, panel.centerx, sep_y + 24, 16, (255, 235, 200), True)
        _draw_text(surface, status, panel.centerx, sep_y + 52, 14, stat_col, True)

        equipped = self.save_manager.get_equipped_cosmetic(cat) == selected_id
        can_afford = self.save_manager.get_balance() >= price
        action_label = (
            "EQUIPPED" if equipped
            else "EQUIP" if owned
            else f"BUY  {price} ✦" if can_afford
            else f"NEED  {price} ✦"
        )
        action_color = (100, 145, 105) if equipped else (112, 75, 145)
        if not equipped and self.action_rect.collidepoint(pygame.mouse.get_pos()):
            action_color = (145, 100, 185)
        pygame.draw.rect(surface, action_color, self.action_rect, border_radius=9)
        pygame.draw.rect(surface, (205, 170, 230), self.action_rect, 1, border_radius=9)
        action_surf = get_font(13, bold=True).render(
            action_label, True, (245, 235, 255)
        )
        surface.blit(action_surf, action_surf.get_rect(center=self.action_rect.center))

        # Category badge
        cat_surf = get_font(11, bold=True).render(cat.upper(), True, (160, 140, 190))
        cat_badge = cat_surf.get_rect(midbottom=(panel.centerx, panel.bottom - 14))
        pygame.draw.rect(surface, (35, 25, 52),
                         cat_badge.inflate(20, 10), border_radius=8)
        surface.blit(cat_surf, cat_badge)


class TrophiesScreen(_BaseOverlay):
    title = "TROPHIES"

    def __init__(self, save_manager):
        super().__init__()
        self.save_manager = save_manager
        self.cards = [
            pygame.Rect(72 + (index % 2) * 450, 138 + (index // 2) * 126, 420, 104)
            for index in range(len(ACHIEVEMENTS))
        ]

    def draw(self, surface):
        self._draw_shell(surface, "Every badge has a story — keep learning to earn them")
        unlocked = set(self.save_manager.get_unlocked_achievements())
        for (achievement_id, (title, description, color)), rect in zip(ACHIEVEMENTS.items(), self.cards):
            earned = achievement_id in unlocked
            card_color = color if earned else (93, 84, 106)
            pygame.draw.rect(surface, (27, 20, 42), rect, border_radius=15)
            pygame.draw.rect(surface, card_color, rect, 2 if earned else 1, border_radius=15)
            pygame.draw.circle(surface, card_color, (rect.x + 42, rect.centery), 22)
            if earned:
                pygame.draw.polygon(surface, (33, 24, 40), [
                    (rect.x + 42, rect.centery - 13), (rect.x + 46, rect.centery - 3),
                    (rect.x + 57, rect.centery - 2), (rect.x + 49, rect.centery + 4),
                    (rect.x + 52, rect.centery + 15), (rect.x + 42, rect.centery + 9),
                    (rect.x + 32, rect.centery + 15), (rect.x + 35, rect.centery + 4),
                    (rect.x + 27, rect.centery - 2), (rect.x + 38, rect.centery - 3),
                ])
            else:
                pygame.draw.circle(surface, (45, 39, 55), (rect.x + 42, rect.centery), 11)
                pygame.draw.rect(surface, (45, 39, 55), (rect.x + 34, rect.centery, 16, 11), border_radius=3)
            _draw_text(surface, title if earned else "???  (Locked)",
                       rect.x + 80, rect.y + 28, 17, card_color)
            _draw_text(surface, description, rect.x + 80, rect.y + 60,
                       13, (220, 212, 230) if earned else (143, 136, 155))


class HowToPlayScreen(_BaseOverlay):
    title = "HOW TO PLAY"

    def __init__(self):
        super().__init__()
        self.page = 0
        self.pages = (
            (
                ("MOVE", "Explore the village and enter houses."),
                ("INTERACT", "Knock at a nearby doorway."),
                ("ANSWER", "Fill each blank or click table cells."),
                ("HINT", "Ask your ghost companion for help."),
            ),
            (
                ("POTIONS", "Use one flask on a question."),
                ("COMBOS", "Streak rewards grow at 3, 5, and 10."),
                ("PAUSE / BACK", "Return to the previous screen."),
                ("TIP", "Wrong answers reset your streak; take a breath and retry."),
            ),
        )
        self.keycaps = (
            (("W", "A", "S", "D", "↑", "←", "↓", "→"), ("E", "ENTER"), ("ENTER",), ("H",)),
            ((), (), ("ESC",), ()),
        )

    def handle_event(self, event):
        result = super().handle_event(event)
        if result:
            return result
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                self.page = (self.page - 1) % len(self.pages)
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                self.page = (self.page + 1) % len(self.pages)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if pygame.Rect(SCREEN_W - 160, SCREEN_H - 65, 130, 42).collidepoint(event.pos):
                self.page = (self.page + 1) % len(self.pages)
        return None

    def draw(self, surface):
        self._draw_shell(surface, "A field guide to the haunted learning worlds")
        panel = pygame.Rect(120, 122, 784, 420)
        pygame.draw.rect(surface, (25, 19, 43), panel, border_radius=20)
        pygame.draw.rect(surface, (174, 130, 192), panel, 2, border_radius=20)
        for index, (label, text) in enumerate(self.pages[self.page]):
            y = 172 + index * 80
            badge = pygame.Rect(155, y - 16, 178, 42)
            pygame.draw.rect(surface, (62, 43, 79), badge, border_radius=11)
            pygame.draw.rect(surface, (202, 155, 214), badge, 1, border_radius=11)
            _draw_text(surface, label, badge.centerx, badge.centery, 14, (255, 213, 125), True)
            _draw_text(surface, text, 360, y + 5, 16, (237, 228, 245))
            keys = self.keycaps[self.page][index]
            if keys:
                _draw_keycaps(surface, keys, 788 if len(keys) > 2 else 836,
                              y + 5, right_edge=panel.right - 16)
        if self.page == 1:
            _draw_text(
                surface,
                "Click a potion to freeze time  ·  reveal a clue  ·  show a formula hint",
                panel.centerx, panel.bottom - 24, 13, (190, 177, 209), True,
            )
        _draw_text(surface, f"{self.page + 1} / {len(self.pages)}", SCREEN_W // 2, 570,
                   14, (190, 179, 209), True)
        next_rect = pygame.Rect(SCREEN_W - 160, SCREEN_H - 65, 130, 42)
        pygame.draw.rect(surface, (48, 34, 69), next_rect, border_radius=12)
        pygame.draw.rect(surface, (195, 147, 213), next_rect, 2, border_radius=12)
        _draw_text(surface, "NEXT  ›", next_rect.centerx, next_rect.centery, 14,
                   (244, 229, 248), True)


class GrimoireScreen(_BaseOverlay):
    title = "MATH & CODING GRIMOIRE"

    def __init__(self, save_manager):
        super().__init__()
        self.save_manager = save_manager
        self.entries = self._entries()
        self.selected = 0
        self.show_all = False
        self.study_rect = pygame.Rect(SCREEN_W - 250, SCREEN_H - 62, 208, 42)
        self.entry_rects = [
            pygame.Rect(44, 126 + index * 40, 248, 36)
            for index in range(len(self.entries))
        ]

    @staticmethod
    def _entries():
        items = []
        seen = set()
        for subject in SUBJECTS:
            key = subject["id"]
            note = GRIMOIRE_NOTES.get(key)
            if note:
                items.append((key, *note))
                seen.add(key)
        if "primes" not in seen:
            items.append(("primes", *GRIMOIRE_NOTES["primes"]))
        return items

    def handle_event(self, event):
        result = super().handle_event(event)
        if result:
            return result
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(self.entries)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(self.entries)
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.show_all = not self.show_all
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.study_rect.collidepoint(event.pos):
                self.show_all = not self.show_all
            else:
                for index, rect in enumerate(self.entry_rects):
                    if rect.collidepoint(event.pos):
                        self.selected = index
                        break
        elif event.type == pygame.MOUSEMOTION:
            for index, rect in enumerate(self.entry_rects):
                if rect.collidepoint(event.pos):
                    self.selected = index
                    break
        return None

    def draw(self, surface):
        self._draw_shell(surface, "Unlock notes by visiting worlds, or toggle study mode")
        unlocked = set(self.save_manager.get_unlocked_topics())
        panel = pygame.Rect(316, 122, 664, 430)
        pygame.draw.rect(surface, (32, 24, 36), panel, border_radius=15)
        pygame.draw.rect(surface, (178, 145, 94), panel, 2, border_radius=15)
        for index, (key, title, *_rest) in enumerate(self.entries):
            rect = self.entry_rects[index]
            active = self.selected == index
            available = key in unlocked or self.show_all
            fill = (72, 53, 68) if active else (34, 27, 41)
            color = (255, 211, 121) if available else (119, 108, 116)
            pygame.draw.rect(surface, fill, rect, border_radius=9)
            if active:
                pygame.draw.rect(surface, color, rect, 2, border_radius=9)
            label = get_font(13, bold=True).render(
                title if available else "???  (Locked)", True, color
            )
            surface.blit(label, label.get_rect(midleft=(rect.x + 10, rect.centery)))

        selected = self.entries[self.selected]
        key, title, description, formula, code = selected
        available = key in unlocked or self.show_all
        if available:
            # Title — centred
            _draw_text(surface, title.upper(), panel.centerx, panel.y + 36,
                       22, (255, 215, 136), True)
            # Description — centred, wrapped manually
            _draw_text(surface, description, panel.centerx, panel.y + 82,
                       15, (231, 220, 207), True)
            # Formula section header — centred
            _draw_text(surface, "— FORMULA / IDEA —", panel.centerx, panel.y + 130,
                       13, (192, 169, 122), True)
            # Formula value — centred
            _draw_text(surface, formula, panel.centerx, panel.y + 165,
                       19, (252, 239, 206), True)
            # Code section header — centred
            _draw_text(surface, "— CODE SPELL —", panel.centerx, panel.y + 240,
                       13, (192, 169, 122), True)
            code_rect = pygame.Rect(panel.x + 25, panel.y + 265, panel.width - 50, 110)
            pygame.draw.rect(surface, (18, 23, 25), code_rect, border_radius=10)
            pygame.draw.rect(surface, (87, 138, 116), code_rect, 1, border_radius=10)
            for row, line in enumerate(code.splitlines()[:3]):
                _draw_text(surface, line, code_rect.centerx,
                           code_rect.y + 22 + row * 28, 15, (146, 234, 183), True)
        else:
            _draw_text(surface, "This page is sealed.", panel.centerx, panel.centery - 12,
                       22, (174, 156, 169), True)
            _draw_text(surface, "Visit its haunted world to unlock the lesson.",
                       panel.centerx, panel.centery + 28, 14, (145, 132, 150), True)
        pygame.draw.rect(surface, (51, 38, 59), self.study_rect, border_radius=12)
        pygame.draw.rect(surface, (197, 149, 95), self.study_rect, 2, border_radius=12)
        label = "STUDY ALL: ON" if self.show_all else "STUDY ALL: OFF"
        _draw_text(surface, label, self.study_rect.centerx, self.study_rect.centery,
                   14, (255, 224, 159), True)


def _draw_text(surface, text, x, y, size, color, center=False):
    image = get_font(size, bold=True).render(str(text), True, color)
    rect = image.get_rect()
    if center:
        rect.center = (int(x), int(y))
    else:
        rect.topleft = (int(x), int(y))
    surface.blit(image, rect)


def _draw_keycaps(surface, keys, center_x, center_y, right_edge=None):
    font = get_font(12, bold=True)
    widths = [max(28, font.size(key)[0] + 14) for key in keys]
    gap = 4
    total_width = sum(widths) + gap * max(0, len(widths) - 1)
    x = (
        int(right_edge - total_width)
        if right_edge is not None
        else int(center_x - total_width // 2)
    )
    for key, width in zip(keys, widths):
        rect = pygame.Rect(x, center_y - 15, width, 30)
        pygame.draw.rect(surface, (20, 17, 33), rect, border_radius=6)
        pygame.draw.rect(surface, (193, 159, 211), rect, 1, border_radius=6)
        _draw_text(surface, key, rect.centerx, rect.centery, 12, (245, 226, 255), True)
        x += width + gap
