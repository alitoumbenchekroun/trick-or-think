# ─────────────────────────────────────────────
#  question_screen.py  –  100% Interactive Quiz & Course Lab UI
#  Widgets:
#    - "matrix_fill"   : 2x2 matrix grid with brackets
#    - "truth_table"   : clickable 0/1 truth table cells
#    - "geometry_fill" : live geometric figure + inline blanks
#    - "prob_grid"     : interactive sample-space tiles + fraction box
#    - "fill_blank"    : inline input boxes in equations/code/bits
#    - "mcq"           : fallback 4-choice buttons if ever used
#  Interactive Course Lab:
#    - Pure theory + interactive sandbox (gate simulator, 8-bit
#      weight toggles, generic formula card) — never spoils answers.
# ─────────────────────────────────────────────
import pygame
import math
import random
import re
from .settings   import *
from .renderer   import (draw_text, draw_wrapped_text, draw_ghost,
                         draw_speech_bubble, render_text_surface)
from .font_manager import get_font
from .ghost_ai import random_correct_reaction, random_wrong_reaction


def _logical_mouse_pos():
    mx, my = pygame.mouse.get_pos()
    win_w, win_h = pygame.display.get_window_size()
    if win_w <= 0 or win_h <= 0:
        return mx, my
    return int(mx * SCREEN_W / win_w), int(my * SCREEN_H / win_h)


def _format_math_notation(text: str) -> str:
    subscript_chars = str.maketrans("0123456789nij+", "₀₁₂₃₄₅₆₇₈₉ₙᵢⱼ₊")
    superscripts = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    subscript_letters = str.maketrans({
    "n": "ₙ",
    "i": "ᵢ",
    "j": "ⱼ",
})
    text = re.sub(
        r"_\{([^{}]+)\}",
        lambda m: m.group(1).translate(subscript_chars),
        text,
    )
    text = re.sub(
        r"_([A-Za-z0-9]+)",
        lambda m: m.group(1).translate(subscript_chars),
        text,
    )
    text = re.sub(
        r"_([A-Za-z0-9]+)",
        lambda m: m.group(1).translate(subscript_chars),
        text,
    )
    text = re.sub(r"\^\((-?\d+)\)", lambda m: m.group(1).translate(superscripts), text)
    text = re.sub(r"\^(-?\d+)", lambda m: m.group(1).translate(superscripts), text)
    text = re.sub(r"(?<=[A-Za-z)\]])\^T\b", "ᵀ", text)
    text = re.sub(r"<->", "↔", text)
    text = re.sub(r"->", "→", text)
    text = text.replace("|-", "⊢")
    text = text.replace("+/-", "±").replace("!=", "≠")
    text = text.replace("<=", "≤").replace(">=", "≥")
    text = re.sub(r"([\w)!])\s*\*(?!\*)\s*([\w(])", r"\1 × \2", text)
    text = re.sub(r"\bsqrt\(([^()]*)\)", r"√\1", text)
    text = re.sub(r"\bpi\b", "π", text)
    text = re.sub(r"\bdeg\b", "°", text)
    text = re.sub(r"\bsubset\b", "⊆", text)
    text = re.sub(r"\bintersect\b", "∩", text)
    text = re.sub(r"\b([A-Z])\s+and\s+([A-Z])\b", r"\1 ∩ \2", text)
    text = re.sub(r"\b([A-Z])\s+or\s+([A-Z])\b", r"\1 ∪ \2", text)
    text = re.sub(r"\bNOT\s+([A-Z])\b", lambda m: m.group(1) + "\u0304", text)
    text = re.sub(r"(?<=[\w\u0304)])\s+AND\s+(?=[\w\u0304(])", " ∧ ", text)
    text = re.sub(r"(?<=[\w\u0304)])\s+OR\s+(?=[\w\u0304(])", " ∨ ", text)
    return text.replace("{}", "∅")


def _normalize_blank_answer(val: str) -> str:
    s = val.strip().lower()
    s = re.sub(r"\s+", "", s)
    if s.startswith("+") and len(s) > 1:
        s = s[1:]
    return s


def _has_answer_scaffold(question: dict) -> bool:
    template = question.get("template", "")
    if "{0}" not in template:
        return False
    before_answer = template.split("{0}", 1)[0]
    return (
        len(re.findall(r"\d+(?:\.\d+)?", before_answer)) >= 2
        and any(operator in before_answer for operator in ("+", "-", "*", "/", "^", "C("))
    )


def _answer_only_template(question: dict) -> str:
    template = question.get("template", "")
    blank_count = len(question.get("blanks") or [])
    if not blank_count:
        blank_count = len(re.findall(r"\{\d+\}", template))
    placeholders = question.get("placeholders") or []
    fields = []
    for index in range(blank_count):
        label = str(placeholders[index]).strip().rstrip(" =:") if index < len(placeholders) else ""
        if not label or re.fullmatch(r"[-+]?\d+(?:\.\d+)?", label):
            label = f"Answer {index + 1}"
        fields.append(f"{label} = {{{index}}}")
    return "    |    ".join(fields) if fields else template


# ══════════════════════════════════════════════
#  Per-subject visual identity
# ══════════════════════════════════════════════
THEMES = {
    "seq_patterns": {
        "accent": (110, 255, 195), "accent2": (40, 195, 130),
        "panel_top": (14, 34, 26), "panel_bottom": (8, 18, 14), "frame": (40, 200, 130),
        "icons": ["u_n", "Σ", "q^n", "∞", "+r", "a_1"], "deco": "graph",
        "title": "SEQUENCE SANCTUM", "callout": "Follow the recurrence to infinity!", "btn_style": "circuit",
    },
    "la_overview": {
        "accent": (120, 195, 255), "accent2": (60, 135, 220),
        "panel_top": (16, 34, 58), "panel_bottom": (9, 18, 32), "frame": (90, 170, 255),
        "icons": ["v", "A", "Ax=b", "λ", "⊗", "det"], "deco": "blueprint",
        "title": "VECTOR SPACE VAULT", "callout": "Explore the language of linear systems!", "btn_style": "ribbon",
    },
    "math_functions": {
        "accent": (140, 205, 255), "accent2": (75, 145, 225),
        "panel_top": (16, 30, 55), "panel_bottom": (8, 16, 32), "frame": (95, 165, 245),
        "icons": ["f(x)", "x", "y", "→", "domain", "range"], "deco": "graph",
        "title": "FUNCTION OBSERVATORY", "callout": "Every input has its output!", "btn_style": "ribbon",
    },
    "function_graphs": {
        "accent": (115, 205, 255), "accent2": (55, 135, 220),
        "panel_top": (14, 30, 58), "panel_bottom": (7, 15, 32), "frame": (75, 160, 245),
        "icons": ["x", "y", "vertex", "↗", "↘", "f(x)"], "deco": "blueprint",
        "title": "GRAPH GALLERY", "callout": "Read the curve; uncover the rule!", "btn_style": "ribbon",
    },
    "function_composition": {
        "accent": (165, 220, 255), "accent2": (85, 155, 225),
        "panel_top": (18, 30, 50), "panel_bottom": (8, 14, 26), "frame": (105, 175, 245),
        "icons": ["f(g(x))", "f∘g", "input", "output", "f⁻¹", "g(x)"], "deco": "graph",
        "title": "COMPOSITION CHAMBER", "callout": "Inside function first!", "btn_style": "ribbon",
    },
    "math_calculus": {
        "accent": (220, 145, 255), "accent2": (155, 80, 205),
        "panel_top": (34, 18, 52), "panel_bottom": (18, 9, 30), "frame": (185, 110, 235),
        "icons": ["lim", "dx", "∫", "dy/dx", "Δx", "∞"], "deco": "graph",
        "title": "CALCULUS CRYPT", "callout": "Track change, one instant at a time!", "btn_style": "ribbon",
    },
    "calculus_derivatives": {
        "accent": (210, 135, 250), "accent2": (145, 75, 205),
        "panel_top": (30, 17, 48), "panel_bottom": (15, 8, 27), "frame": (175, 100, 230),
        "icons": ["f'(x)", "dy/dx", "slope", "Δy", "Δx", "lim"], "deco": "graph",
        "title": "DERIVATIVE DUNGEON", "callout": "Measure the instant of change!", "btn_style": "ribbon",
    },
    "calculus_integrals": {
        "accent": (235, 155, 255), "accent2": (170, 90, 215),
        "panel_top": (38, 18, 52), "panel_bottom": (20, 8, 30), "frame": (200, 115, 240),
        "icons": ["∫", "dx", "area", "Σ", "F(b)-F(a)", "∞"], "deco": "graph",
        "title": "INTEGRAL CATACOMB", "callout": "Add the tiny pieces together!", "btn_style": "ribbon",
    },
    "geometry_vectors": {
        "accent": (120, 195, 255), "accent2": (60, 135, 220),
        "panel_top": (16, 34, 58), "panel_bottom": (9, 18, 32), "frame": (90, 170, 255),
        "icons": ["u⃗", "v⃗", "·", "||u||", "(x,y)", "⊥"], "deco": "blueprint",
        "title": "VECTOR OBSERVATORY", "callout": "Magnitude and direction rule space!", "btn_style": "ribbon",
    },
    "logic_sets": {
        "accent": (110, 255, 150), "accent2": (35, 200, 85),
        "panel_top": (14, 32, 18), "panel_bottom": (7, 16, 10), "frame": (40, 220, 90),
        "icons": ["∪", "∩", "⊆", "∅", "|A|", "∖"], "deco": "circuit",
        "title": "SET THEORY VAULT", "callout": "Nothing escapes the universal set!", "btn_style": "gate",
    },
    "prob_expectation": {
        "accent": (255, 205, 85), "accent2": (205, 135, 30),
        "panel_top": (42, 26, 12), "panel_bottom": (24, 14, 8), "frame": (220, 170, 50),
        "icons": ["E[X]", "Var", "σ", "μ", "∑", "p_i"], "deco": "casino",
        "title": "EXPECTED VALUE PARLOR", "callout": "Beat the house average!", "btn_style": "chip",
    },
    "py_algorithms": {
        "accent": (130, 250, 140), "accent2": (60, 195, 70),
        "panel_top": (16, 22, 18), "panel_bottom": (9, 13, 10), "frame": (90, 220, 90),
        "icons": ["O(n)", "log n", "sort", "bisect", "dp", "[]"], "deco": "terminal",
        "title": "ALGORITHM ARENA", "callout": "Optimize before time runs out!", "btn_style": "terminal",
    },
    "bin_bitmasks": {
        "accent": (70, 250, 195), "accent2": (25, 185, 135),
        "panel_top": (10, 30, 24), "panel_bottom": (5, 16, 12), "frame": (35, 220, 165),
        "icons": ["1<<k", "&", "|", "^", "0xFF", "LSB"], "deco": "bitworld",
        "title": "REGISTER REACTOR", "callout": "Master every flag in the CPU!", "btn_style": "register",
    },
    "algebra_equations": {
        "accent": (120, 255, 160), "accent2": (45, 200, 100),
        "panel_top": (16, 34, 22), "panel_bottom": (8, 18, 12), "frame": (0, 180, 75),
        "icons": ["x", "=", "+", "y", "Σ", "∫", "≈", "√"], "deco": "matrix",
        "title": "EQUATION CHAMBER", "callout": "Solve for the ghost in the machine!", "btn_style": "circuit",
    },
    "algebra_matrices": {
        "accent": (150, 255, 190), "accent2": (40, 190, 90),
        "panel_top": (16, 34, 22), "panel_bottom": (8, 18, 12), "frame": (0, 180, 75),
        "icons": ["[", "]", "λ", "A", "det", "M"], "deco": "matrix",
        "title": "MATRIX VAULT", "callout": "Rows and columns of doom!", "btn_style": "circuit",
    },
    "algebra_polynomials": {
        "accent": (140, 240, 255), "accent2": (60, 180, 230),
        "panel_top": (14, 30, 40), "panel_bottom": (8, 16, 22), "frame": (70, 190, 240),
        "icons": ["x²", "x³", "Σ", "f(x)", "!", "÷"], "deco": "graph",
        "title": "POLYNOMIAL PARLOR", "callout": "Factor it... if you dare!", "btn_style": "ribbon",
    },
    "geometry_shapes": {
        "accent": (130, 200, 255), "accent2": (70, 140, 220),
        "panel_top": (16, 34, 58), "panel_bottom": (9, 18, 32), "frame": (90, 170, 255),
        "icons": ["△", "□", "⬠", "∠", "π", "°"], "deco": "blueprint",
        "title": "SHAPES ATELIER", "callout": "Every angle hides a secret!", "btn_style": "ribbon",
    },
    "geometry_triangles": {
        "accent": (120, 190, 255), "accent2": (60, 130, 210),
        "panel_top": (16, 34, 58), "panel_bottom": (9, 18, 32), "frame": (90, 170, 255),
        "icons": ["△", "a²", "b²", "c²", "√", "θ"], "deco": "blueprint",
        "title": "TRIANGLE TOWER", "callout": "Three sides, one truth: Pythagoras!", "btn_style": "ribbon",
    },
    "geometry_circles": {
        "accent": (150, 210, 255), "accent2": (80, 150, 230),
        "panel_top": (16, 34, 58), "panel_bottom": (9, 18, 32), "frame": (90, 170, 255),
        "icons": ["○", "πr²", "2πr", "π", "°", "θ"], "deco": "blueprint",
        "title": "CIRCLE SHRINE", "callout": "π is forever. So is this ghost!", "btn_style": "ribbon",
    },
    "logic_boolean": {
        "accent": (80, 255, 130), "accent2": (30, 200, 80),
        "panel_top": (14, 32, 18), "panel_bottom": (7, 16, 10), "frame": (40, 220, 90),
        "icons": ["∧", "∨", "¬", "T", "F", "⊕"], "deco": "circuit",
        "title": "BOOLEAN BONEYARD", "callout": "True or false... the gate decides!", "btn_style": "gate",
    },
    "logic_proofs": {
        "accent": (90, 255, 150), "accent2": (35, 200, 85),
        "panel_top": (14, 32, 18), "panel_bottom": (7, 16, 10), "frame": (40, 220, 90),
        "icons": ["⊢", "∀", "∃", "∴", "≡", "⇒"], "deco": "circuit",
        "title": "PROOF CRYPT", "callout": "QED or RIP!", "btn_style": "gate",
    },
    "logic_fallacies": {
        "accent": (200, 255, 120), "accent2": (120, 220, 50),
        "panel_top": (18, 32, 14), "panel_bottom": (9, 16, 8), "frame": (120, 220, 40),
        "icons": ["?", "!", "¬", "≡", "X", "??"], "deco": "circuit",
        "title": "FALLACY FUNHOUSE", "callout": "Beware the haunted syllogism!", "btn_style": "gate",
    },
    "prob_basic": {
        "accent": (255, 210, 75), "accent2": (210, 140, 30),
        "panel_top": (42, 26, 12), "panel_bottom": (24, 14, 8), "frame": (220, 170, 50),
        "icons": ["🎲", "P(", ")", "/", "%", "½"], "deco": "casino",
        "title": "ODDS OBSERVATORY", "callout": "The dice are haunted!", "btn_style": "chip",
    },
    "prob_conditional": {
        "accent": (255, 195, 80), "accent2": (200, 130, 25),
        "panel_top": (42, 26, 12), "panel_bottom": (24, 14, 8), "frame": (220, 170, 50),
        "icons": ["P|", "B", "A", "∩", "÷", "%"], "deco": "casino",
        "title": "CONDITIONAL CASINO", "callout": "Given that you're already scared...", "btn_style": "chip",
    },
    "prob_combos": {
        "accent": (255, 225, 90), "accent2": (190, 120, 20),
        "panel_top": (42, 26, 12), "panel_bottom": (24, 14, 8), "frame": (220, 170, 50),
        "icons": ["C(n,k)", "!", "n", "k", "Σ", "×"], "deco": "casino",
        "title": "COUNTING CARNIVAL", "callout": "n choose k... choose wisely!", "btn_style": "chip",
    },
    "py_basics": {
        "accent": (120, 245, 120), "accent2": (60, 190, 60),
        "panel_top": (16, 22, 18), "panel_bottom": (9, 13, 10), "frame": (90, 220, 90),
        "icons": ["py", "()", "def", "if", ":", "="], "deco": "terminal",
        "title": "SERPENT SCRIPTORIUM", "callout": "Slither through the syntax!", "btn_style": "terminal",
    },
    "py_lists": {
        "accent": (130, 255, 130), "accent2": (50, 200, 50),
        "panel_top": (16, 22, 18), "panel_bottom": (9, 13, 10), "frame": (90, 220, 90),
        "icons": ["[ ]", "for", "in", "len", "append", "0"], "deco": "terminal",
        "title": "LIST LAIR", "callout": "Indexed by moonlight!", "btn_style": "terminal",
    },
    "py_functions": {
        "accent": (140, 250, 140), "accent2": (70, 200, 70),
        "panel_top": (16, 22, 18), "panel_bottom": (9, 13, 10), "frame": (90, 220, 90),
        "icons": ["f(x)", "def", "return", "λ", "()", ":"], "deco": "terminal",
        "title": "FUNCTION FORGE", "callout": "return BOO()", "btn_style": "terminal",
    },
    "bin_convert": {
        "accent": (55, 245, 185), "accent2": (20, 180, 130),
        "panel_top": (10, 30, 24), "panel_bottom": (5, 16, 12), "frame": (35, 220, 165),
        "icons": ["0b", "1", "0", "2", "10", "FF"], "deco": "bitworld",
        "title": "CONVERTER CRYPT", "callout": "Translate the dead language of machines!", "btn_style": "register",
    },
    "bin_ops": {
        "accent": (75, 255, 200), "accent2": (25, 190, 140),
        "panel_top": (10, 30, 24), "panel_bottom": (5, 16, 12), "frame": (35, 220, 165),
        "icons": ["&", "|", "^", "~", "<<", ">>"], "deco": "bitworld",
        "title": "BIT-WISE DUNGEON", "callout": "Shift the shadows, mask the truth!", "btn_style": "register",
    },
    "bin_hex": {
        "accent": (90, 255, 215), "accent2": (30, 200, 150),
        "panel_top": (10, 30, 24), "panel_bottom": (5, 16, 12), "frame": (35, 220, 165),
        "icons": ["0x", "A", "F", "10", "16", "xFF"], "deco": "bitworld",
        "title": "HEX HAUNT", "callout": "Sixteen spirits per byte!", "btn_style": "register",
    },
}

_DEFAULT_THEME = {
    "accent": (255, 200, 85), "accent2": (180, 120, 30),
    "panel_top": (32, 18, 44), "panel_bottom": (18, 9, 26), "frame": (220, 160, 50),
    "icons": ["?", "!", "*", "Σ", "√", "π"], "deco": "matrix",
    "title": "MYSTERY HOUSE", "callout": "Who knows what lurks here?", "btn_style": "ribbon",
}


# ══════════════════════════════════════════════
#  Atmospheric decorations
# ══════════════════════════════════════════════
def _deco_matrix(surface, px, py, pw, ph, t, accent, accent2):
    cols = 5
    for c in range(cols):
        x = px + 18 + c * ((pw - 36) // (cols - 1))
        base = (t * 0.12 + c * 40) % (ph + 60)
        for k in range(4):
            yy = int(base - k * 22)
            if 10 < yy < ph - 14:
                alpha = 200 - k * 55
                ch = "01xy=+Σ"[(c + k + int(t * 0.02)) % 7]
                img = pygame.font.SysFont("Courier New", 13, bold=True).render(ch, True, accent)
                img.set_alpha(alpha)
                surface.blit(img, (x, py + yy))


def _deco_graph(surface, px, py, pw, ph, t, accent, accent2):
    ox, oy = px + 26, py + 32
    pts = [(ox + i, oy + int(22 * math.sin(t * 0.05 + i * 0.08))) for i in range(0, 150, 4)]
    if len(pts) > 1:
        pygame.draw.lines(surface, accent, False, pts, 2)


def _deco_blueprint(surface, px, py, pw, ph, t, accent, accent2):
    cx, cy = px + pw - 64, py + 46
    r = 26
    pygame.draw.circle(surface, accent, (cx, cy), r, 1)
    ang = t * 0.02
    pts = [
        (cx + int(r * math.cos(ang + k * 2.094)), cy + int(r * math.sin(ang + k * 2.094)))
        for k in range(3)
    ]
    pygame.draw.polygon(surface, accent, pts, 1)


def _deco_circuit(surface, px, py, pw, ph, t, accent, accent2):
    trace_y = py + 12
    pxs = (t * 3) % (pw - 40)
    pygame.draw.line(surface, accent2, (px + 20, trace_y), (px + pw - 20, trace_y), 1)
    pygame.draw.circle(surface, accent, (int(px + 20 + pxs), trace_y), 3)


_DIE_PIPS = {
    1: ((13, 13),),
    2: ((8, 8), (18, 18)),
    3: ((8, 8), (13, 13), (18, 18)),
    4: ((8, 8), (18, 8), (8, 18), (18, 18)),
    5: ((8, 8), (18, 8), (13, 13), (8, 18), (18, 18)),
    6: ((8, 8), (18, 8), (8, 13), (18, 13), (8, 18), (18, 18)),
}


def _deco_casino(surface, px, py, pw, ph, t, accent, accent2, dice_values):
    rolling = t < 900
    bob = math.sin(t * (0.06 if rolling else 0.012)) * (5 if rolling else 2)
    faces = (
        (int(t // 90) % 6 + 1, (int(t // 90) * 5 + 2) % 6 + 1)
        if rolling else dice_values
    )
    for dx, pips in zip((40, 86), faces):
        drect = pygame.Rect(px + pw - 120 + dx, py + 54 + int(bob), 26, 26)
        pygame.draw.rect(surface, (245, 240, 230), drect, border_radius=5)
        pygame.draw.rect(surface, (150, 60, 60), drect, 2, border_radius=5)
        for ox_, oy_ in _DIE_PIPS[pips]:
            pygame.draw.circle(surface, (30, 30, 40), (drect.x + ox_, drect.y + oy_), 2)


def _deco_terminal(surface, px, py, pw, ph, t, accent, accent2):
    fnt = pygame.font.SysFont("Courier New", 11, bold=True)
    prompt = ">>> import spooky"
    shown = prompt[: (t // 120) % (len(prompt) + 1)]
    surface.blit(fnt.render(shown, True, accent), (px + 22, py + ph - 38))


def _deco_bitworld(surface, px, py, pw, ph, t, accent, accent2):
    fnt = pygame.font.SysFont("Courier New", 12, bold=True)
    seed = int(t * 0.01)
    for i in range(22):
        bit = ((seed >> (i % 8)) ^ i) & 1
        col = accent if bit else (30, 70, 55)
        surface.blit(fnt.render(str(bit), True, col), (px + 22 + i * 18, py + 14))


_DECOS = {
    "matrix": _deco_matrix, "graph": _deco_graph, "blueprint": _deco_blueprint,
    "circuit": _deco_circuit, "casino": _deco_casino, "terminal": _deco_terminal,
    "bitworld": _deco_bitworld,
}


def _draw_halloween_layer(surface, px, py, pw, ph, t, accent):
    for wx, wy, flip in ((px + 4, py + 4, 1), (px + pw - 4, py + 4, -1)):
        for s in range(5):
            ang = math.pi / 2 + (s - 2) * 0.28 * flip
            ex = wx + int(math.cos(ang) * 46)
            ey = wy + int(math.sin(ang) * 46) - 8
            pygame.draw.line(surface, (150, 150, 170), (wx, wy), (ex, ey), 1)
    jx, jy = px + pw - 34, py + ph - 34
    pygame.draw.ellipse(surface, (225, 115, 20), (jx - 12, jy - 9, 24, 19))
    pygame.draw.ellipse(surface, (255, 150, 40), (jx - 6, jy - 9, 12, 19))
    pygame.draw.polygon(surface, (255, 220, 70), [(jx - 7, jy - 3), (jx - 3, jy - 5), (jx - 4, jy - 1)])
    pygame.draw.polygon(surface, (255, 220, 70), [(jx + 3, jy - 5), (jx + 7, jy - 3), (jx + 4, jy - 1)])


def _draw_playing_card(surface, cx, cy, rank, color, angle, back=False):
    card = pygame.Surface((34, 46), pygame.SRCALPHA)
    if back:
        pygame.draw.rect(card, (45, 28, 68), (0, 0, 34, 46), border_radius=4)
        pygame.draw.rect(card, color, (2, 2, 30, 42), 2, border_radius=3)
        for y in range(8, 42, 8):
            pygame.draw.line(card, color, (5, y), (29, y + 5), 1)
            pygame.draw.line(card, color, (5, y + 5), (29, y), 1)
    else:
        pygame.draw.rect(card, (245, 239, 220), (0, 0, 34, 46), border_radius=4)
        pygame.draw.rect(card, color, (1, 1, 32, 44), 2, border_radius=4)
        rank_surf = get_font(12, bold=True).render(rank, True, color)
        card.blit(rank_surf, (4, 3))
        pygame.draw.polygon(
            card, color,
            [(17, 18), (22, 24), (17, 30), (12, 24)],
        )
    rotated = pygame.transform.rotate(card, angle)
    surface.blit(rotated, rotated.get_rect(center=(cx, cy)))


def _draw_shuffling_cards(surface, cx, cy, t, accent, accent2):
    phase = t * 0.012
    slide = int(math.sin(phase) * 12)
    bob = int(math.cos(phase * 2) * 3)
    _draw_playing_card(surface, cx, cy + bob, "", accent, math.sin(phase) * 5, back=True)
    _draw_playing_card(
        surface, cx - 7 + slide, cy + 4, "A", (205, 65, 75),
        -14 + math.sin(phase) * 12,
    )
    _draw_playing_card(
        surface, cx + 7 - slide, cy - 3, "7", accent2,
        14 - math.sin(phase) * 12,
    )


def _draw_dimension_easter_egg(surface, cx, cy, t, deco, accent, accent2):
    phase = t * 0.025
    if deco in ("matrix", "graph"):
        bob = int(math.sin(phase) * 5)
        draw_text(surface, "x = BOO", cx, cy + bob, get_font(13, bold=True), accent, center=True)
        pygame.draw.circle(surface, accent2, (cx - 33, cy + bob - 8), 2)
        pygame.draw.circle(surface, accent2, (cx + 34, cy + bob + 8), 2)
    elif deco == "blueprint":
        radius = 19
        points = [
            (cx + int(radius * math.cos(phase + k * 2 * math.pi / 3)),
             cy + int(radius * math.sin(phase + k * 2 * math.pi / 3)))
            for k in range(3)
        ]
        pygame.draw.circle(surface, accent2, (cx, cy), 25, 1)
        pygame.draw.polygon(surface, accent, points, 2)
        pygame.draw.circle(surface, accent2, (cx, cy), 3)
    elif deco == "circuit":
        pygame.draw.line(surface, accent2, (cx - 32, cy), (cx + 32, cy), 2)
        pulse_x = cx - 28 + int((t * 0.04) % 56)
        pygame.draw.circle(surface, accent, (pulse_x, cy), 5)
        pygame.draw.circle(surface, accent2, (cx - 32, cy), 3)
        pygame.draw.circle(surface, accent2, (cx + 32, cy), 3)
    elif deco == "terminal":
        for segment in range(6):
            angle = phase - segment * 0.48
            x = cx + int(math.cos(angle) * 21)
            y = cy + int(math.sin(angle) * 10)
            color = accent if segment < 4 else accent2
            pygame.draw.circle(surface, color, (x, y), 5 if segment == 0 else 4)
        pygame.draw.circle(surface, (18, 30, 20), (cx + int(math.cos(phase) * 21) - 1, cy + int(math.sin(phase) * 10) - 1), 1)
    elif deco == "bitworld":
        bob = int(math.sin(phase) * 4)
        pygame.draw.circle(surface, accent, (cx, cy - 5 + bob), 14)
        pygame.draw.rect(surface, accent, (cx - 14, cy - 5 + bob, 28, 18))
        for foot_x in (cx - 9, cx, cx + 9):
            pygame.draw.circle(surface, accent, (foot_x, cy + 12 + bob), 5)
        pygame.draw.circle(surface, (8, 24, 20), (cx - 5, cy - 7 + bob), 2)
        pygame.draw.circle(surface, (8, 24, 20), (cx + 5, cy - 7 + bob), 2)
        bit = str(int(t // 250) % 2)
        draw_text(surface, bit, cx, cy + 4 + bob, get_font(10, bold=True), (8, 24, 20), center=True)


# ══════════════════════════════════════════════
#  Math overline & typography helpers
# ══════════════════════════════════════════════
def _render_overlined_glyph(glyph: str, font: pygame.font.Font, color) -> pygame.Surface:
    txt_surf = font.render(glyph, True, color).convert_alpha()
    bar_h = max(2, font.get_linesize() // 13)
    bar_y = max(1, int(txt_surf.get_height() * 0.14))
    out = pygame.Surface((txt_surf.get_width(), txt_surf.get_height()), pygame.SRCALPHA)
    out.blit(txt_surf, (0, 0))
    pygame.draw.line(out, color, (1, bar_y), (max(1, txt_surf.get_width() - 2), bar_y), bar_h)
    return out


def _render_matrix_block(rows: list[list[str]], font: pygame.font.Font, color, bracket_color=None) -> pygame.Surface:
    """Renders a true 2D mathematical matrix with crisp vector square brackets."""
    if bracket_color is None:
        bracket_color = color

    n_rows = len(rows)
    n_cols = max((len(r) for r in rows), default=0)
    cell_surfs = [
        [font.render(_format_math_notation(cell.strip()), True, color).convert_alpha() for cell in row]
        for row in rows
    ]

    col_widths = [0] * n_cols
    for r in cell_surfs:
        for c_idx, surf in enumerate(r):
            col_widths[c_idx] = max(col_widths[c_idx], surf.get_width())

    row_h = font.get_linesize()
    col_gap = 14
    row_gap = 2
    pad_x = 9
    pad_y = 3

    inner_w = sum(col_widths) + col_gap * max(0, n_cols - 1)
    inner_h = n_rows * row_h + row_gap * max(0, n_rows - 1)
    total_w = inner_w + pad_x * 2
    total_h = inner_h + pad_y * 2

    out = pygame.Surface((max(1, total_w), max(1, total_h)), pygame.SRCALPHA)

    # Subtle dark backing so matrix cells pop cleanly over any background
    pygame.draw.rect(out, (0, 0, 0, 75), (2, 1, total_w - 4, total_h - 2), border_radius=5)

    # Crisp left & right square brackets
    hook = 5
    bx_l, bx_r = 2, total_w - 3
    by_t, by_b = 2, total_h - 3
    pygame.draw.lines(out, bracket_color, False, [(bx_l + hook, by_t), (bx_l, by_t), (bx_l, by_b), (bx_l + hook, by_b)], 2)
    pygame.draw.lines(out, bracket_color, False, [(bx_r - hook, by_t), (bx_r, by_t), (bx_r, by_b), (bx_r - hook, by_b)], 2)

    # Draw cells centered within each column
    cur_y = pad_y
    for r in cell_surfs:
        cur_x = pad_x
        for c_idx, surf in enumerate(r):
            cw = col_widths[c_idx]
            out.blit(surf, (cur_x + (cw - surf.get_width()) // 2, cur_y + (row_h - surf.get_height()) // 2))
            cur_x += cw + col_gap
        cur_y += row_h + row_gap

    return out


_MATRIX_RE = re.compile(
    r"\[\s*\[[^\[\]]+\](?:\s*,\s*\[[^\[\]]+\])+\s*\]"
    r"|\[\[[^\[\]]+;[^\[\]]+\]\]"
)


def _parse_matrix_token(token: str):
    """Parses either '[[1, 2], [3, 4]]' or '[[1, 2; 3, 4]]' into [['1', '2'], ['3', '4']]."""
    if not (token.startswith("[[") and token.endswith("]]")):
        return None
    inner = token[1:-1].strip()

    # Format A: Python nested list style -> [[1, 2], [0, 3]]
    if inner.startswith("[") and inner.endswith("]"):
        raw_rows = re.findall(r"\[([^\[\]]+)\]", inner)
        rows = [[c.strip() for c in r.split(",")] for r in raw_rows if r.strip()]
        if len(rows) >= 2:
            return rows

    # Format B: Semicolon style -> [[1, 2; 0, 3]]
    if ";" in inner:
        content = inner.strip("[]").strip()
        rows = [[c.strip() for c in row.split(",")] for row in content.split(";") if row.strip()]
        return rows if len(rows) >= 2 else None

    return None


def _render_math_line(text: str, font: pygame.font.Font, color, accent_color=None) -> pygame.Surface:
    """Renders text with inline 2D matrices, overlines, and superscripts."""
    tokens = re.split(f"({_MATRIX_RE.pattern})", text)
    segments = []
    base_h = font.get_height()
    sup_font = get_font(max(9, int(base_h * 0.48)), bold=True)

    for tok in tokens:
        if not tok:
            continue
        mat_rows = _parse_matrix_token(tok)
        if mat_rows is not None:
            mat_surf = _render_matrix_block(mat_rows, font, color, bracket_color=accent_color or color)
            segments.append((mat_surf, "center"))
            continue

        parts = re.split(r"([A-Z]\u0304|ᵀ|lim\(x→[^()]*\))", tok)
        for part in parts:
            if not part:
                continue
            limit_match = re.fullmatch(r"lim\(x→([^()]*)\)", part)
            if limit_match:
                lim_img = font.render("lim", True, color).convert_alpha()
                sub_font = get_font(max(9, int(base_h * 0.62)), bold=True)
                sub_img = sub_font.render(
                    f"x→{limit_match.group(1)}", True, color
                ).convert_alpha()
                limit_surf = pygame.Surface(
                    (lim_img.get_width() + sub_img.get_width() + 1, base_h),
                    pygame.SRCALPHA,
                )
                limit_surf.blit(lim_img, (0, 0))
                limit_surf.blit(sub_img, (lim_img.get_width() + 1, base_h - sub_img.get_height()))
                segments.append((limit_surf, "center"))
            elif part == "ᵀ":
                segments.append((sup_font.render("T", True, color).convert_alpha(), "top"))
            elif len(part) == 2 and part[1] == "\u0304":
                segments.append((_render_overlined_glyph(part[0], font, color), "center"))
            else:
                segments.append((font.render(part, True, color).convert_alpha(), "center"))

    if not segments:
        return font.render("", True, color).convert_alpha()

    max_h = max(seg.get_height() for seg, _ in segments)
    total_w = sum(seg.get_width() for seg, _ in segments)
    out = pygame.Surface((max(1, total_w), max(1, max_h)), pygame.SRCALPHA)

    cur_x = 0
    for seg, mode in segments:
        y_off = 1 if mode == "top" else (max_h - seg.get_height()) // 2
        out.blit(seg, (cur_x, y_off))
        cur_x += seg.get_width()
    return out


def _draw_wrapped_text_with_overlines(
    surface, text: str, x: int, y: int, font: pygame.font.Font, color,
    max_width: int, line_gap: int = 4, accent_color=None, centered=False,
    max_height=None,
):
    """Word-wraps text without splitting inside matrix blocks, supporting variable line heights."""
    lines = []
    for paragraph in text.splitlines():
        raw_words = re.findall(_MATRIX_RE.pattern + r"|\S+", paragraph)
        cur = ""
        for word in raw_words:
            candidate = f"{cur} {word}".strip() if cur else word
            cand_w = _render_math_line(candidate, font, color, accent_color).get_width()
            if cand_w <= max_width or not cur:
                cur = candidate
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)

    rendered = [
        _render_math_line(line, font, color, accent_color)
        for line in lines
    ]
    line_heights = [
        max(font.get_linesize(), line_surf.get_height())
        for line_surf in rendered
    ]
    total_height = sum(line_heights) + max(0, len(rendered) - 1) * line_gap
    scale = min(
        1.0,
        max_width / max((line.get_width() for line in rendered), default=1),
    )
    if max_height is not None and total_height > max_height:
        scale = min(scale, max_height / total_height)

    if scale < 1:
        rendered = [
            pygame.transform.smoothscale(
                line_surf,
                (
                    max(1, int(line_surf.get_width() * scale)),
                    max(1, int(line_surf.get_height() * scale)),
                ),
            )
            for line_surf in rendered
        ]
        line_heights = [max(1, int(height * scale)) for height in line_heights]
        line_gap = max(0, int(line_gap * scale))
        total_height = sum(line_heights) + max(0, len(rendered) - 1) * line_gap

    cur_y = y + (
        max(0, (max_height - total_height) // 2)
        if max_height is not None else 0
    )
    for line_surf, line_height in zip(rendered, line_heights):
        line_x = x + (
            max(0, (max_width - line_surf.get_width()) // 2)
            if centered else 0
        )
        surface.blit(line_surf, (line_x, cur_y))
        cur_y += line_height + line_gap


def _mix(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


# ══════════════════════════════════════════════
#  QuestionScreen (Multi-Widget + Interactive Course Lab)
# ══════════════════════════════════════════════
class QuestionScreen:
    def __init__(
        self, question: dict, subject: dict, font_sm, font_md, font_lg,
        avatar="boy", timer_seconds=None,
    ):
        self.question   = dict(question)
        self.difficulty = str(self.question.get("difficulty", "Beginner"))
        if self.difficulty.lower() in ("intermediate", "advanced"):
            if _has_answer_scaffold(self.question):
                self.question["template"] = _answer_only_template(self.question)
            if self.question.get("type") != "matrix_fill":
                self.question["placeholders"] = [
                    "answer" if re.fullmatch(r"[-+]?\d+(?:\.\d+)?", str(value).strip()) else value
                    for value in self.question.get("placeholders") or []
                ]
        self.subject    = subject
        self.font_sm    = font_sm
        self.font_body  = get_font(20)
        self.font_md    = font_md
        self.font_lg    = font_lg
        self.avatar     = avatar if avatar in ("boy", "girl") else "boy"
        self.confirmed  = False
        self.result     = None
        self.timer_seconds = (
            max(1.0, float(timer_seconds)) if timer_seconds is not None else None
        )
        self.timer_remaining_ms = (
            self.timer_seconds * 1000 if self.timer_seconds is not None else None
        )
        self.timer_frozen = False
        self.timed_out = False

        self._show_timer  = 0
        self._hint_text   = ""
        self._hint_timer  = 0
        self._hint_duration_ms = 9000
        self._reaction_text = ""
        self.reaction_text = ""
        self._reaction_timer = 0
        self._reaction_duration = 0
        self._shake_timer = 0
        self._happy_timer = 0
        self._ghost_frame = 0
        self._t           = 0

        # Interactive Course Lab state (pure theory + interactive widget)
        self.show_course      = False
        self._course_btn_rect = pygame.Rect(0, 0, 0, 0)
        self._lab_gate_a      = 1
        self._lab_gate_b      = 0
        self._lab_gate_a_rect = pygame.Rect(0, 0, 0, 0)
        self._lab_gate_b_rect = pygame.Rect(0, 0, 0, 0)
        self._lab_bits        = [0, 0, 0, 0, 1, 0, 1, 0]  # 8-bit interactive sandbox
        self._lab_bit_rects   = []
        self._lab_demo_kind   = ""
        self._lab_demo_values = []
        self._lab_demo_buttons = []

        self.theme = THEMES.get(subject.get("id", ""), _DEFAULT_THEME)
        self._dice_values = (
            (random.randint(1, 6), random.randint(1, 6))
            if self.theme["deco"] == "casino" else None
        )
        self._particles = []
        self._close_rect  = pygame.Rect(0, 0, 0, 0)
        self._submit_rect = pygame.Rect(0, 0, 0, 0)

        self.q_type = question.get("type", "fill_blank")

        # ── Initialize widget-specific state ──
        if self.q_type == "matrix_fill":
            self._blanks_accepted = question.get("cells", [["0"], ["0"], ["0"], ["0"]])
            self._blank_inputs    = ["", "", "", ""]
            self._blank_results   = [None, None, None, None]
            self._active_blank    = 0
            self._blank_rects     = []

        elif self.q_type == "truth_table":
            self._tt_answers   = question.get("answers", [])
            self._tt_inputs    = ["?" for _ in self._tt_answers]
            self._tt_results   = [None for _ in self._tt_answers]
            self._tt_btn_rects = []

        elif self.q_type == "prob_grid":
            self._pg_outcomes  = question.get("outcomes", [])
            self._pg_favorable = set(question.get("favorable", []))
            self._pg_selected  = set()
            self._pg_tile_rects = []
            self._blanks_accepted = question.get("blanks", [[""]])
            self._blank_inputs    = ["" for _ in self._blanks_accepted]
            self._blank_results   = [None for _ in self._blanks_accepted]
            self._active_blank    = 0
            self._blank_rects     = []

        else:  # "fill_blank" or "geometry_fill"
            self._blanks_accepted = question.get("blanks", [[""]])
            n = len(self._blanks_accepted)
            self._blank_inputs    = ["" for _ in range(n)]
            self._blank_results   = [None for _ in range(n)]
            self._active_blank    = 0
            self._blank_rects     = []

        if hasattr(self, "_blank_inputs"):
            self._blank_cursors = [0 for _ in self._blank_inputs]

    def set_hint(self, text: str, duration_ms: int = 9000):
        self._hint_text  = text
        self._hint_timer = 0
        self._hint_duration_ms = max(1, duration_ms)

    def set_reaction(
        self, text: str, duration_ms: int = 2600, shake: bool = False, happy: bool = False
    ):
        self._reaction_text = text
        self.reaction_text = text
        self._reaction_timer = 0
        self._reaction_duration = duration_ms
        if shake:
            self._shake_timer = duration_ms
        if happy:
            self._happy_timer = duration_ms

    def _clear_reaction(self):
        self._reaction_text = ""
        self.reaction_text = ""
        self._reaction_timer = 0
        self._shake_timer = 0
        self._happy_timer = 0

    def reset_after_wrong(self):
        if hasattr(self, "_blank_inputs"):
            self._blank_inputs = ["" for _ in self._blank_inputs]
            self._blank_results = [None for _ in self._blank_results]
            self._blank_cursors = [0 for _ in self._blank_inputs]
            self._active_blank = 0
        if hasattr(self, "_tt_inputs"):
            self._tt_inputs = ["?" for _ in self._tt_inputs]
            self._tt_results = [None for _ in self._tt_results]
        if hasattr(self, "_pg_selected"):
            self._pg_selected.clear()
        self.confirmed = False
        self.result = None
        self.timed_out = False
        if self.timer_seconds is not None:
            self.timer_remaining_ms = self.timer_seconds * 1000
        self._show_timer = 0
        self._particles.clear()
        self._clear_reaction()

    # ── Event handling ────────────────────────
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.show_course:
                self.show_course = False
                return None
            return "close"

        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 0) == 1:
            mx, my = event.pos
            if self._close_rect.collidepoint(mx, my):
                return "close"
            if self._course_btn_rect.collidepoint(mx, my):
                self.show_course = not self.show_course
                return None

            # Interactive Course Lab clicks (when open)
            if self.show_course:
                if self._lab_gate_a_rect.collidepoint(mx, my):
                    self._lab_gate_a ^= 1
                    return None
                if self._lab_gate_b_rect.collidepoint(mx, my):
                    self._lab_gate_b ^= 1
                    return None
                for b_idx, brect in enumerate(self._lab_bit_rects):
                    if brect.collidepoint(mx, my):
                        self._lab_bits[b_idx] ^= 1
                        return None
                for rect, value_index, step in self._lab_demo_buttons:
                    if rect.collidepoint(mx, my):
                        self._adjust_lab_demo(value_index, step)
                        return None

        if self.confirmed:
            return None

        # ── 1. Truth Table clicks ──
        if self.q_type == "truth_table":
            if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 0) == 1:
                mx, my = event.pos
                for idx, rect in enumerate(self._tt_btn_rects):
                    if rect.collidepoint(mx, my):
                        cur = self._tt_inputs[idx]
                        self._tt_inputs[idx] = "1" if cur in ("?", "0") else "0"
                        return None
                if self._submit_rect.collidepoint(mx, my):
                    self._submit_truth_table()
                    return None
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self._submit_truth_table()
                return None
            return None

        # ── 2. Probability Grid clicks + fraction input ──
        if self.q_type == "prob_grid":
            if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 0) == 1:
                mx, my = event.pos
                for idx, trect in enumerate(self._pg_tile_rects):
                    if trect.collidepoint(mx, my):
                        if idx in self._pg_selected:
                            self._pg_selected.remove(idx)
                        else:
                            self._pg_selected.add(idx)
                        return None

        # ── 3. Text-box based widgets (matrix_fill, fill_blank, geometry_fill, prob_grid) ──
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 0) == 1:
            mx, my = event.pos
            for idx, brect in enumerate(self._blank_rects):
                if brect.collidepoint(mx, my):
                    self._active_blank = idx
                    typed = self._blank_inputs[idx]
                    text_left = brect.centerx - self.font_body.size(typed)[0] // 2
                    self._blank_cursors[idx] = min(
                        range(len(typed) + 1),
                        key=lambda cursor: abs(
                            mx - text_left - self.font_body.size(typed[:cursor])[0]
                        ),
                    )
                    return None
            if self._submit_rect.collidepoint(mx, my):
                self._submit_boxes()
                return None

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB:
                n = len(self._blank_inputs)
                if n > 0:
                    step = -1 if (event.mod & pygame.KMOD_SHIFT) else 1
                    self._active_blank = (self._active_blank + step) % n
                return None
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_HOME, pygame.K_END):
                if self._blank_inputs:
                    idx = self._active_blank
                    cursor = self._blank_cursors[idx]
                    if event.key == pygame.K_LEFT:
                        cursor = max(0, cursor - 1)
                    elif event.key == pygame.K_RIGHT:
                        cursor = min(len(self._blank_inputs[idx]), cursor + 1)
                    elif event.key == pygame.K_HOME:
                        cursor = 0
                    else:
                        cursor = len(self._blank_inputs[idx])
                    self._blank_cursors[idx] = cursor
                return None
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if self._active_blank < len(self._blank_inputs) - 1 and not self._blank_inputs[self._active_blank + 1].strip():
                    self._active_blank += 1
                else:
                    self._submit_boxes()
                return None
            if event.key == pygame.K_BACKSPACE:
                if self._blank_inputs:
                    idx = self._active_blank
                    cur = self._blank_inputs[idx]
                    cursor = self._blank_cursors[idx]
                    if cursor > 0:
                        self._blank_inputs[idx] = cur[:cursor - 1] + cur[cursor:]
                        self._blank_cursors[idx] = cursor - 1
                return None
            if event.key == pygame.K_DELETE:
                if self._blank_inputs:
                    idx = self._active_blank
                    cur = self._blank_inputs[idx]
                    cursor = self._blank_cursors[idx]
                    if cursor < len(cur):
                        self._blank_inputs[idx] = cur[:cursor] + cur[cursor + 1:]
                return None
            ch = getattr(event, "unicode", "")
            if ch and ch.isprintable() and self._blank_inputs and len(self._blank_inputs[self._active_blank]) < 16:
                idx = self._active_blank
                cur = self._blank_inputs[idx]
                cursor = self._blank_cursors[idx]
                self._blank_inputs[idx] = cur[:cursor] + ch + cur[cursor:]
                self._blank_cursors[idx] = cursor + len(ch)
                return None
        return None

    # ── Submission & Validation ──────────────
    def _submit_truth_table(self):
        if "?" in self._tt_inputs:
            return
        all_ok = True
        for i, expected in enumerate(self._tt_answers):
            ok = (self._tt_inputs[i] == expected)
            self._tt_results[i] = ok
            if not ok:
                all_ok = False
        self.confirmed = True
        self.result = "correct" if all_ok else "wrong"
        self._clear_reaction()
        if not all_ok:
            self._tt_results = [False for _ in self._tt_results]
            self.set_reaction(random_wrong_reaction(), shake=True)
        else:
            self.set_reaction(random_correct_reaction(), happy=True)
        self._spawn_feedback_particles()

    def _submit_boxes(self):
        if all(not inp.strip() for inp in self._blank_inputs):
            return

        all_ok = True
        for i, accepted_list in enumerate(self._blanks_accepted):
            user_norm = _normalize_blank_answer(self._blank_inputs[i])
            valid_norms = {_normalize_blank_answer(ans) for ans in accepted_list}
            ok = user_norm in valid_norms
            self._blank_results[i] = ok
            if not ok:
                all_ok = False

        # Symmetric root pairs (e.g. (x - 2)(x - 3) or (x - 3)(x - 2))
        if not all_ok and len(self._blanks_accepted) == 2 and self.q_type != "matrix_fill":
            set0 = {_normalize_blank_answer(a) for a in self._blanks_accepted[0]}
            set1 = {_normalize_blank_answer(a) for a in self._blanks_accepted[1]}
            if set0 == set1 and len(set0) >= 2:
                u0 = _normalize_blank_answer(self._blank_inputs[0])
                u1 = _normalize_blank_answer(self._blank_inputs[1])
                if u0 in set0 and u1 in set1 and u0 != u1:
                    self._blank_results = [True, True]
                    all_ok = True

        # Check probability grid selected outcomes too
        if self.q_type == "prob_grid":
            if self._pg_selected != self._pg_favorable:
                all_ok = False

        self.confirmed = True
        self.result = "correct" if all_ok else "wrong"
        self._clear_reaction()
        if not all_ok:
            self._blank_results = [False for _ in self._blank_results]
            self.set_reaction(random_wrong_reaction(), shake=True)
        else:
            self.set_reaction(random_correct_reaction(), happy=True)
        self._spawn_feedback_particles()

    def _spawn_feedback_particles(self):
        cx, cy = SCREEN_W // 2, SCREEN_H // 2
        accent = self.theme["accent"]
        for _ in range(26 if self.result == "correct" else 18):
            ang = random.uniform(0, 2 * math.pi)
            spd = random.uniform(2.0, 6.5)
            col = (
                random.choice([(255, 200, 60), (255, 150, 90), (250, 120, 160), accent])
                if self.result == "correct" else (120, 255, 140)
            )
            self._particles.append({
                "x": cx, "y": cy - 60,
                "vx": math.cos(ang) * spd, "vy": math.sin(ang) * spd - 3,
                "life": 60, "col": col, "size": random.choice([3, 4, 5]),
            })

    def update(self, dt: int):
        self._t += dt
        self._ghost_frame += 1
        if (
            self.timer_remaining_ms is not None
            and not self.timer_frozen
            and not self.confirmed
        ):
            self.timer_remaining_ms = max(0.0, self.timer_remaining_ms - dt)
            if self.timer_remaining_ms <= 0:
                self.confirmed = True
                self.result = "wrong"
                self.timed_out = True
                self._clear_reaction()
                self.set_reaction("Time's up! The clock got spooky.", shake=True)
        if self._hint_text:
            self._hint_timer += dt
            if self._hint_timer >= self._hint_duration_ms:
                self._hint_text = ""
        if self._reaction_text:
            self._reaction_timer += dt
            if self._reaction_timer >= self._reaction_duration:
                self._reaction_text = ""
        if self._shake_timer > 0:
            self._shake_timer = max(0, self._shake_timer - dt)
        if self._happy_timer > 0:
            self._happy_timer = max(0, self._happy_timer - dt)
        for p in self._particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.12
            p["life"] -= 1
        self._particles = [p for p in self._particles if p["life"] > 0]
        if self.confirmed:
            self._show_timer += dt
            delay = 2300 if self.result == "wrong" else 1600
            if self._show_timer > delay:
                return self.result
        return None

    # ── Main Draw ────────────────────────────
    def draw(self, surface):
        t = self._t
        theme = self.theme
        accent, accent2 = theme["accent"], theme["accent2"]

        overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 192))
        surface.blit(overlay, (0, 0))

        pw, ph = 900, 550
        px, py = (SCREEN_W - pw) // 2, (SCREEN_H - ph) // 2
        grad = pygame.Surface((pw, ph))
        for row in range(ph):
            col = _mix(tuple(theme["panel_top"]), tuple(theme["panel_bottom"]), row / ph)
            grad.fill(col, (0, row, pw, 1))
        surface.blit(grad, (px, py))

        pygame.draw.rect(surface, theme["frame"], (px, py, pw, ph), 3, border_radius=18)
        pygame.draw.rect(surface, _mix(theme["frame"], (0, 0, 0), 0.6),
                         (px + 6, py + 6, pw - 12, ph - 12), 1, border_radius=14)

        # Close X button
        self._close_rect = pygame.Rect(px + pw - 50, py + 14, 34, 34)
        close_hover = self._close_rect.collidepoint(_logical_mouse_pos())
        pygame.draw.rect(surface, (150, 55, 65) if close_hover else (78, 38, 54),
                         self._close_rect, border_radius=8)
        pygame.draw.rect(surface, (255, 190, 92), self._close_rect, 2, border_radius=8)
        draw_text(surface, "X", self._close_rect.centerx, self._close_rect.centery,
                  self.font_md, WHITE, center=True)

        # Atmospheric deco & Halloween accents
        deco_fn = _DECOS.get(theme["deco"])
        if theme["deco"] == "casino":
            _deco_casino(surface, px, py, pw, ph, t, accent, accent2, self._dice_values)
        elif deco_fn:
            deco_fn(surface, px, py, pw, ph, t, accent, accent2)
        _draw_halloween_layer(surface, px, py, pw, ph, t, accent)

        # Header + Progression Step + Course Lab Button
        self._draw_header(surface, px, py, pw, t)

        # Problem Statement Plate
        has_matrix = bool(_MATRIX_RE.search(self.question.get("text", "")))        
        plate_y = py + 92
        plate_h = 86 if has_matrix else 66
        plate = pygame.Surface((pw - 64, plate_h), pygame.SRCALPHA)
        pygame.draw.rect(plate, (0, 0, 0, 112), (0, 0, pw - 64, plate_h), border_radius=10)
        pygame.draw.rect(plate, (*accent, 60), (0, 0, pw - 64, plate_h), 1, border_radius=10)
        surface.blit(plate, (px + 32, plate_y))
        is_probability = self.q_type == "prob_grid"
        _draw_wrapped_text_with_overlines(
            surface, _format_math_notation(self.question["text"]),
            px + 48, plate_y + (6 if is_probability else 10),
            self.font_body, WHITE, pw - 96, accent_color=accent,
            centered=is_probability,
            max_height=plate_h - 12 if is_probability else None,
        )

        # Render Active Interactive Widget
        if self.q_type == "matrix_fill":
            self._draw_matrix_widget(surface, px, py, pw, accent, accent2)
        elif self.q_type == "truth_table":
            self._draw_truth_table_widget(surface, px, py, pw, accent, accent2)
        elif self.q_type == "geometry_fill":
            self._draw_geometry_widget(surface, px, py, pw, accent, accent2)
        elif self.q_type == "prob_grid":
            self._draw_prob_grid_widget(surface, px, py, pw, accent, accent2)
        else:
            self._draw_inline_blanks(surface, px, py + 220, pw, accent, accent2)

        # Interactive Course Lab Drawer (pure theory + sandbox, never a hint)
        if self.show_course and self.question.get("course"):
            self._draw_course_lab(surface, px, py, pw, ph, accent, accent2)

        # Footer & Feedback
        if self.confirmed:
            self._draw_feedback(surface, px, py, pw, ph)

        if not self.show_course:
            egg_cx, egg_cy = px + pw - 98, py + ph - 88
            if theme["deco"] == "casino":
                _draw_shuffling_cards(surface, egg_cx, egg_cy, t, accent, accent2)
            else:
                _draw_dimension_easter_egg(
                    surface, egg_cx, egg_cy, t, theme["deco"], accent, accent2,
                )

        # Particles & Specto Hint Bubble (H key)
        for p in self._particles:
            img = pygame.Surface((p["size"] * 2, p["size"] * 2), pygame.SRCALPHA)
            pygame.draw.circle(img, (*p["col"], min(255, p["life"] * 6)),
                               (p["size"], p["size"]), p["size"])
            surface.blit(img, (int(p["x"]) - p["size"], int(p["y"]) - p["size"]))

        ghost_x = px + 14
        ghost_y = py + ph - 85
        draw_ghost(surface, ghost_x, ghost_y, frame=self._ghost_frame,
                   speaking=bool(self._hint_text or self._reaction_text),
                   avatar=self.avatar,
                   happy=(self.confirmed and self.result == "correct") or self._happy_timer > 0,
                   shaking=(self.confirmed and self.result == "wrong") or self._shake_timer > 0)

        if self._reaction_text:
            bubble_text = self._reaction_text
            alpha_frac = max(
                0.0, 1.0 - self._reaction_timer / max(1, self._reaction_duration)
            )
        elif self._hint_text:
            bubble_text = self._hint_text
            alpha_frac = max(0.0, 1.0 - self._hint_timer / self._hint_duration_ms)
        else:
            bubble_text = ""
            alpha_frac = 0.0
        if bubble_text:
            hint_surf = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            draw_speech_bubble(hint_surf, _format_math_notation(bubble_text),
                               ghost_x, ghost_y, self.font_body, max_width=340)
            hint_surf.set_alpha(int(255 * alpha_frac))
            surface.blit(hint_surf, (0, 0))

    # ══════════════════════════════════════════
    #  WIDGET 1: 2x2 Interactive Matrix Grid
    # ══════════════════════════════════════════
    def _draw_matrix_widget(self, surface, px, py, pw, accent, accent2):
        cx = SCREEN_W // 2
        has_matrix = bool(_MATRIX_RE.search(self.question.get("text", "")))        
        top_y = py + (200 if has_matrix else 188)
        placeholders = self.question.get("placeholders", ["11", "12", "21", "22"])
        cell_w = 96
        for idx, accepted in enumerate(self._blanks_accepted):
            choices = accepted if isinstance(accepted, (list, tuple)) else [accepted]
            placeholder = placeholders[idx] if idx < len(placeholders) else ""
            required_w = max(
                [self.font_body.size(str(answer))[0] + 24 for answer in choices]
                + [self.font_sm.size(str(placeholder))[0] + 24]
            )
            cell_w = max(cell_w, required_w)
        cell_h = 48
        gap_x, gap_y = 18, 16
        grid_w = cell_w * 2 + gap_x
        grid_h = cell_h * 2 + gap_y
        gx = cx - grid_w // 2

        # Outer workspace card
        card = pygame.Surface((grid_w + 130, grid_h + 36), pygame.SRCALPHA)
        pygame.draw.rect(card, (10, 14, 24, 165), (0, 0, grid_w + 130, grid_h + 36), border_radius=14)
        pygame.draw.rect(card, (*accent, 90), (0, 0, grid_w + 130, grid_h + 36), 1, border_radius=14)
        surface.blit(card, (gx - 65, top_y - 18))

        # Big Matrix Square Brackets [   ]
        bx_l, bx_r = gx - 18, gx + grid_w + 18
        by_t, by_b = top_y - 8, top_y + grid_h + 8
        pygame.draw.lines(surface, accent, False, [(bx_l + 12, by_t), (bx_l, by_t), (bx_l, by_b), (bx_l + 12, by_b)], 4)
        pygame.draw.lines(surface, accent, False, [(bx_r - 12, by_t), (bx_r, by_t), (bx_r, by_b), (bx_r - 12, by_b)], 4)

        self._blank_rects = []

        for idx in range(4):
            r, c = idx // 2, idx % 2
            rect = pygame.Rect(gx + c * (cell_w + gap_x), top_y + r * (cell_h + gap_y), cell_w, cell_h)
            self._blank_rects.append(rect)
            self._draw_single_input_box(surface, rect, idx, placeholders[idx], accent)

        self._draw_validate_button(surface, top_y + grid_h + 26, accent, accent2)

    # ══════════════════════════════════════════
    #  WIDGET 2: Interactive Truth Table (0 / 1)
    # ══════════════════════════════════════════
    def _draw_truth_table_widget(self, surface, px, py, pw, accent, accent2):
        headers = self.question.get("headers", ["P", "Q", "Out"])
        rows = self.question.get("rows", [])
        n_cols = len(headers)
        col_w = 126
        row_h = 38
        table_w = col_w * n_cols
        tx = SCREEN_W // 2 - table_w // 2
        ty = py + 174

        # Header row
        pygame.draw.rect(surface, _mix(accent, (18, 22, 34), 0.72), (tx, ty, table_w, row_h), border_top_left_radius=10, border_top_right_radius=10)
        pygame.draw.rect(surface, accent, (tx, ty, table_w, row_h), 2, border_top_left_radius=10, border_top_right_radius=10)
        for c, h_txt in enumerate(headers):
            lbl = _format_math_notation(h_txt)
            draw_text(surface, lbl, tx + c * col_w + col_w // 2, ty + row_h // 2, self.font_body, accent, center=True)

        self._tt_btn_rects = []
        ans_idx = 0
        for r_idx, row in enumerate(rows):
            ry = ty + (r_idx + 1) * row_h
            bg = (16, 20, 32) if r_idx % 2 == 0 else (22, 27, 42)
            pygame.draw.rect(surface, bg, (tx, ry, table_w, row_h))
            pygame.draw.rect(surface, tuple(int(v * 0.45) for v in accent), (tx, ry, table_w, row_h), 1)

            for c, val in enumerate(row):
                cx_cell = tx + c * col_w + col_w // 2
                cy_cell = ry + row_h // 2
                if val is not None:
                    col_v = (120, 255, 160) if val == "1" else (180, 190, 210)
                    draw_text(surface, val, cx_cell, cy_cell, self.font_body, col_v, center=True)
                else:
                    btn_r = pygame.Rect(tx + c * col_w + 18, ry + 4, col_w - 36, row_h - 8)
                    self._tt_btn_rects.append(btn_r)
                    cur_v = self._tt_inputs[ans_idx]
                    res_v = self._tt_results[ans_idx]

                    if self.confirmed:
                        b_fill = (26, 120, 58) if res_v else (140, 34, 38)
                        b_bord = (120, 255, 150) if res_v else (255, 110, 100)
                    elif cur_v == "1":
                        b_fill = _mix(accent, (18, 28, 24), 0.65)
                        b_bord = accent
                    elif cur_v == "0":
                        b_fill = (35, 42, 62)
                        b_bord = (130, 155, 200)
                    else:
                        b_fill = (26, 30, 44)
                        b_bord = accent2

                    pygame.draw.rect(surface, b_fill, btn_r, border_radius=7)
                    pygame.draw.rect(surface, b_bord, btn_r, 2, border_radius=7)
                    disp = cur_v if cur_v != "?" else "click: 0/1"
                    fnt_use = self.font_body if cur_v != "?" else get_font(14, bold=True)
                    draw_text(surface, disp, btn_r.centerx, btn_r.centery, fnt_use, WHITE, center=True)

                    ans_idx += 1

        self._draw_validate_button(surface, ty + (len(rows) + 1) * row_h + 16, accent, accent2)

    # ══════════════════════════════════════════
    #  WIDGET 3: Live Geometric Diagram + Blanks
    # ══════════════════════════════════════════
    def _draw_geometry_widget(self, surface, px, py, pw, accent, accent2):
        shape = self.question.get("shape", "triangle")
        labels = [_format_math_notation(lbl) for lbl in self.question.get("labels", [])]

        # Left visual diagram card
        diag_rect = pygame.Rect(px + 16, py + 171, 280, 185)
        diag_surf = pygame.Surface((diag_rect.width, diag_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(diag_surf, (10, 18, 34, 180), (0, 0, diag_rect.width, diag_rect.height), border_radius=12)
        pygame.draw.rect(diag_surf, (*accent, 110), (0, 0, diag_rect.width, diag_rect.height), 1, border_radius=12)
        surface.blit(diag_surf, diag_rect.topleft)

        cx, cy = diag_rect.centerx, diag_rect.centery - 6
        if shape == "right_triangle":
            p1, p2, p3 = (cx - 55, cy + 42), (cx + 55, cy + 42), (cx - 55, cy - 42)
            pygame.draw.polygon(surface, accent, [p1, p2, p3], 3)
            pygame.draw.rect(surface, accent2, (p1[0], p1[1] - 14, 14, 14), 2)
        elif shape == "triangle":
            pts = [(cx, cy - 46), (cx - 62, cy + 42), (cx + 62, cy + 42)]
            pygame.draw.polygon(surface, accent, pts, 3)
        elif shape == "square":
            pygame.draw.rect(surface, accent, (cx - 42, cy - 42, 84, 84), 3)
        elif shape == "rectangle":
            pygame.draw.rect(surface, accent, (cx - 62, cy - 34, 124, 68), 3)
        elif shape == "trapezoid":
            pts = [(cx - 38, cy - 34), (cx + 38, cy - 34), (cx + 66, cy + 34), (cx - 66, cy + 34)]
            pygame.draw.polygon(surface, accent, pts, 3)
        elif shape == "hexagon":
            pts = [(cx + int(48 * math.cos(k * math.pi / 3)), cy + int(48 * math.sin(k * math.pi / 3))) for k in range(6)]
            pygame.draw.polygon(surface, accent, pts, 3)
        elif shape == "cube":
            pygame.draw.rect(surface, accent, (cx - 44, cy - 24, 64, 64), 2)
            pygame.draw.rect(surface, accent2, (cx - 20, cy - 44, 64, 64), 2)
            for dx, dy in ((-44, -24), (20, -24), (-44, 40), (20, 40)):
                pygame.draw.line(surface, accent, (cx + dx, cy + dy), (cx + dx + 24, cy + dy - 20), 2)
        else:  # circle
            pygame.draw.circle(surface, accent, (cx, cy), 46, 3)
            pygame.draw.line(surface, accent2, (cx, cy), (cx + 46, cy), 2)
            pygame.draw.circle(surface, accent, (cx, cy), 3)

        # Dimension tags along bottom of diagram card
        tag_font = get_font(14, bold=True)
        tag_rows = []
        tag_max_width = diag_rect.width - 24
        for label in labels:
            candidate = f"{tag_rows[-1]}   |   {label}" if tag_rows else label
            if tag_rows and tag_font.size(candidate)[0] > tag_max_width:
                tag_rows.append(label)
            elif tag_rows:
                tag_rows[-1] = candidate
            else:
                tag_rows.append(label)
        tag_line_height = tag_font.get_linesize()
        tag_y = diag_rect.bottom - 12 - (len(tag_rows) - 1) * tag_line_height
        for row_index, tag_row in enumerate(tag_rows):
            draw_text(
                surface, tag_row, diag_rect.centerx,
                tag_y + row_index * tag_line_height,
                tag_font, accent, center=True,
            )

        # Right interactive input equation area
        self._draw_inline_blanks(
            surface, px + 300, py + 212, pw - 300, accent, accent2,
            center_x=px + 600, workspace_padding=5,
        )

    # ══════════════════════════════════════════
    #  WIDGET 4: Interactive Probability Sample Grid
    # ══════════════════════════════════════════
    def _draw_prob_grid_widget(self, surface, px, py, pw, accent, accent2):
        outcomes = self._pg_outcomes
        n = len(outcomes)
        tile_w = 64 if n <= 6 else 56
        tile_h = 42
        gap = 10
        row_w = n * tile_w + (n - 1) * gap
        sx = SCREEN_W // 2 - row_w // 2
        sy = py + 176

        self._pg_tile_rects = []
        for idx, label in enumerate(outcomes):
            rect = pygame.Rect(sx + idx * (tile_w + gap), sy, tile_w, tile_h)
            self._pg_tile_rects.append(rect)
            selected = idx in self._pg_selected

            if self.confirmed:
                if self.result == "wrong":
                    if selected:
                        fill_c, bord_c = (135, 34, 38), (255, 110, 100)
                    else:
                        fill_c, bord_c = (22, 26, 38), (90, 100, 120)
                elif selected and idx in self._pg_favorable:
                    fill_c, bord_c = (26, 125, 60), (120, 255, 150)
                else:
                    fill_c, bord_c = (22, 26, 38), (90, 100, 120)
            elif selected:
                fill_c = _mix(accent, (24, 18, 12), 0.62)
                bord_c = accent
            else:
                fill_c = (24, 26, 38)
                bord_c = tuple(int(v * 0.55) for v in accent)

            pygame.draw.rect(surface, fill_c, rect, border_radius=8)
            pygame.draw.rect(surface, bord_c, rect, 2, border_radius=8)
            draw_text(surface, label, rect.centerx, rect.centery, self.font_body, WHITE, center=True)

        # Fraction / value input box underneath sample space tiles
        self._draw_inline_blanks(surface, px, sy + 64, pw, accent, accent2)

    # ══════════════════════════════════════════
    #  SHARED INLINE TEXT BOXES + VALIDATE BTN
    # ══════════════════════════════════════════
    def _draw_inline_blanks(
        self, surface, area_x, top_y, area_w, accent, accent2, center_x=None,
        workspace_padding=24,
    ):
        if center_x is None:
            center_x = SCREEN_W // 2
        template = _format_math_notation(self.question.get("template", "{0}"))
        placeholders = self.question.get("placeholders", [])
        tokens = re.split(r"(\{\d+\})", template)

        box_h = 44
        box_widths = []
        for idx, accepted in enumerate(self._blanks_accepted):
            choices = accepted if isinstance(accepted, (list, tuple)) else [accepted]
            placeholder = placeholders[idx] if idx < len(placeholders) else f"#{idx + 1}"
            typed = self._blank_inputs[idx] if idx < len(self._blank_inputs) else ""
            required_w = max(
                [self.font_body.size(str(answer))[0] + 24 for answer in choices]
                + [
                    self.font_sm.size(str(placeholder))[0] + 18,
                    self.font_body.size(typed)[0] + 24,
                ]
            )
            box_widths.append(max(108, required_w))

        parts_render = []
        total_w = 0
        for tok in tokens:
            m = re.fullmatch(r"\{(\d+)\}", tok)
            if m:
                blank_idx = int(m.group(1))
                box_w = box_widths[blank_idx] if blank_idx < len(box_widths) else 108
                parts_render.append(("blank", blank_idx))
                total_w += box_w + 10
            elif tok:
                txt_surf = _render_math_line(tok, self.font_body, WHITE)
                parts_render.append(("text", txt_surf))
                total_w += txt_surf.get_width() + 6

        cur_x = center_x - total_w // 2
        self._blank_rects = [pygame.Rect(0, 0, 0, 0) for _ in range(len(self._blank_inputs))]

        ws_w = max(total_w + workspace_padding * 2, min(area_w - 40, 520))
        ws_rect = pygame.Rect(center_x - ws_w // 2, top_y - 16, ws_w, 76)
        ws_surf = pygame.Surface((ws_rect.width, ws_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(ws_surf, (12, 15, 26, 160), (0, 0, ws_rect.width, ws_rect.height), border_radius=12)
        pygame.draw.rect(ws_surf, (*accent, 85), (0, 0, ws_rect.width, ws_rect.height), 1, border_radius=12)
        surface.blit(ws_surf, ws_rect.topleft)

        for kind, payload in parts_render:
            if kind == "text":
                surface.blit(payload, (cur_x, top_y + (box_h - payload.get_height()) // 2))
                cur_x += payload.get_width() + 6
            else:
                b_idx = payload
                box_w = box_widths[b_idx] if b_idx < len(box_widths) else 108
                rect = pygame.Rect(cur_x + 4, top_y, box_w, box_h)
                if b_idx < len(self._blank_rects):
                    self._blank_rects[b_idx] = rect
                ph = placeholders[b_idx] if b_idx < len(placeholders) else f"#{b_idx + 1}"
                self._draw_single_input_box(surface, rect, b_idx, ph, accent)
                cur_x += box_w + 10

        self._draw_validate_button(surface, top_y + 78, accent, accent2)

    def _draw_single_input_box(self, surface, rect, b_idx, placeholder, accent):
        is_active = (b_idx == self._active_blank) and not self.confirmed
        res_state = self._blank_results[b_idx] if b_idx < len(self._blank_results) else None

        if self.confirmed:
            fill_c   = (24, 110, 54) if res_state else (125, 32, 36)
            border_c = (115, 255, 150) if res_state else (255, 110, 100)
        elif is_active:
            fill_c   = _mix(accent, (18, 22, 34), 0.78)
            border_c = accent
        else:
            fill_c   = (22, 26, 38)
            border_c = tuple(int(c * 0.65) for c in accent)

        if is_active:
            glow = pygame.Surface((rect.width + 10, rect.height + 10), pygame.SRCALPHA)
            pygame.draw.rect(glow, (*accent, 55), (0, 0, rect.width + 10, rect.height + 10), border_radius=10)
            surface.blit(glow, (rect.x - 5, rect.y - 5))

        pygame.draw.rect(surface, fill_c, rect, border_radius=8)
        pygame.draw.rect(surface, border_c, rect, 2, border_radius=8)

        typed = self._blank_inputs[b_idx] if b_idx < len(self._blank_inputs) else ""
        cursor = min(self._blank_cursors[b_idx], len(typed))
        text_width = self.font_body.size(typed)[0] if typed else 0
        text_left = rect.centerx - text_width // 2
        if typed:
            val_surf = self.font_body.render(typed, True, WHITE)
            surface.blit(val_surf, (text_left,
                                    rect.centery - val_surf.get_height() // 2))
        else:
            ph_surf = self.font_sm.render(placeholder, True, (135, 145, 165))
            surface.blit(ph_surf, (rect.centerx - ph_surf.get_width() // 2,
                                   rect.centery - ph_surf.get_height() // 2))

        if is_active and (self._t // 400) % 2 == 0:
            cx_line = text_left + self.font_body.size(typed[:cursor])[0]
            pygame.draw.line(surface, accent, (cx_line, rect.y + 9), (cx_line, rect.bottom - 9), 2)

    def _draw_validate_button(self, surface, btn_y, accent, accent2):
        if self.confirmed:
            return
        sw, sh = 216, 42
        self._submit_rect = pygame.Rect(SCREEN_W // 2 - sw // 2, btn_y, sw, sh)
        hover = self._submit_rect.collidepoint(_logical_mouse_pos())
        pygame.draw.rect(surface, accent if hover else accent2, self._submit_rect, border_radius=10)
        pygame.draw.rect(surface, WHITE, self._submit_rect, 2, border_radius=10)
        draw_text(surface, "VALIDATE  [ENTER]", self._submit_rect.centerx, self._submit_rect.centery,
                  self.font_sm, (14, 16, 22), center=True)

    # ══════════════════════════════════════════
    #  INTERACTIVE COURSE LAB (Pure Theory != Hint)
    # ══════════════════════════════════════════
    def _course_demo_definition(self):
        subject_id = self.subject.get("id", "")
        if subject_id == "seq_patterns":
            return "sequence", [
                ("first", 2, 1, 9, 1), ("step", 3, 1, 9, 1), ("n", 4, 1, 9, 1),
            ]
        if subject_id == "math_functions":
            return "quadratic", [
                ("a", 1, -4, 4, 1), ("b", 1, -6, 6, 1),
                ("c", 2, -8, 8, 1), ("x", 2, -5, 5, 1),
            ]
        if subject_id == "function_graphs":
            return "quadratic", [
                ("a", 1, -4, 4, 1), ("b", 1, -6, 6, 1),
                ("c", 2, -8, 8, 1), ("x", 2, -5, 5, 1),
            ]
        if subject_id == "function_composition":
            return "composition", [("input", 2, -5, 5, 1)]
        if subject_id == "math_calculus":
            return "derivative", [
                ("power", 3, 1, 6, 1), ("coefficient", 2, -6, 6, 1),
                ("input", 2, -5, 5, 1),
            ]
        if subject_id == "calculus_derivatives":
            return "derivative", [
                ("power", 3, 1, 6, 1), ("coefficient", 2, -6, 6, 1),
                ("input", 2, -5, 5, 1),
            ]
        if subject_id == "calculus_integrals":
            return "integral", [
                ("power", 1, 1, 5, 1), ("coefficient", 2, -6, 6, 1),
                ("upper limit", 3, 0, 5, 1),
            ]
        if subject_id == "la_overview":
            return "determinant", [
                ("a", 1, -6, 6, 1), ("b", 2, -6, 6, 1),
                ("c", 3, -6, 6, 1), ("d", 4, -6, 6, 1),
            ]
        if subject_id == "geometry_vectors":
            return "dot_product", [
                ("u1", 2, -6, 6, 1), ("u2", 1, -6, 6, 1),
                ("v1", 3, -6, 6, 1), ("v2", 2, -6, 6, 1),
            ]
        if subject_id == "algebra_matrices":
            return "determinant", [
                ("a", 1, -6, 6, 1), ("b", 2, -6, 6, 1),
                ("c", 3, -6, 6, 1), ("d", 4, -6, 6, 1),
            ]
        if subject_id == "algebra_equations":
            return "linear_equation", [
                ("a", 2, 1, 9, 1), ("b", 3, -9, 9, 1), ("c", 11, -9, 18, 1),
            ]
        if subject_id == "algebra_polynomials":
            return "quadratic", [
                ("a", 1, -4, 4, 1), ("b", 1, -6, 6, 1),
                ("c", 2, -8, 8, 1), ("x", 2, -5, 5, 1),
            ]
        if subject_id.startswith("geometry_"):
            return "triangle_area", [
                ("base", 6, 1, 12, 1), ("height", 4, 1, 12, 1),
            ]
        if subject_id == "prob_expectation":
            return "expectation", [
                ("outcome A", 2, -8, 8, 1), ("outcome B", -1, -8, 8, 1),
                ("chance A", 0.6, 0.1, 0.9, 0.1),
            ]
        if subject_id.startswith("prob_"):
            return "binomial", [
                ("trials", 3, 1, 8, 1), ("chance", 0.5, 0.1, 0.9, 0.1),
            ]
        if subject_id.startswith("py_"):
            return "python_sum", [("list size", 4, 1, 9, 1)]
        return "addition", [("a", 3, -9, 9, 1), ("b", 5, -9, 9, 1)]

    def _adjust_lab_demo(self, value_index, direction):
        _, parameters = self._course_demo_definition()
        _, initial, minimum, maximum, step = parameters[value_index]
        value = self._lab_demo_values[value_index] + direction * step
        value = max(minimum, min(maximum, value))
        if isinstance(initial, float):
            value = round(value, 2)
        self._lab_demo_values[value_index] = value

    def _lab_demo_result(self):
        values = self._lab_demo_values
        if self._lab_demo_kind == "sequence":
            first, step, n = values
            return f"a_n = {first} + ({n} - 1) x {step} = {first + (n - 1) * step}"
        if self._lab_demo_kind == "dot_product":
            u1, u2, v1, v2 = values
            return f"u . v = {u1} x {v1} + {u2} x {v2} = {u1 * v1 + u2 * v2}"
        if self._lab_demo_kind == "determinant":
            a, b, c, d = values
            return f"det = {a} x {d} - {b} x {c} = {a * d - b * c}"
        if self._lab_demo_kind == "linear_equation":
            a, b, c = values
            return f"{a}x + {b} = {c}  ->  x = {(c - b) / a:g}"
        if self._lab_demo_kind == "quadratic":
            a, b, c, x = values
            result = a * x * x + b * x + c
            return f"f(x) = {a}x^2 + {b}x + {c};  f({x}) = {result}"
        if self._lab_demo_kind == "composition":
            x = values[0]
            return f"f(g({x})) = 3({x} + 2) - 1 = {3 * x + 5}"
        if self._lab_demo_kind == "derivative":
            power, coefficient, x = values
            result = coefficient * power * x ** (power - 1)
            return f"d/dx({coefficient}x^{power}) at x={x} = {result:g}"
        if self._lab_demo_kind == "integral":
            power, coefficient, upper_limit = values
            result = coefficient * upper_limit ** (power + 1) / (power + 1)
            return f"Integral 0..{upper_limit} {coefficient}x^{power} dx = {result:g}"
        if self._lab_demo_kind == "triangle_area":
            base, height = values
            return f"Triangle area = base x height / 2 = {base * height / 2:g}"
        if self._lab_demo_kind == "expectation":
            outcome_a, outcome_b, chance_a = values
            result = outcome_a * chance_a + outcome_b * (1 - chance_a)
            return f"E[X] = {chance_a:.1f} x {outcome_a} + {1 - chance_a:.1f} x {outcome_b} = {result:.2f}"
        if self._lab_demo_kind == "binomial":
            trials, chance = values
            result = 1 - (1 - chance) ** trials
            return f"P(at least 1 success) = {result:.3f}"
        if self._lab_demo_kind == "python_sum":
            size = values[0]
            return f"sum(range(1, {size + 1})) = {sum(range(1, size + 1))}"
        return f"a + b = {values[0] + values[1]}"

    def _draw_interactive_demo(self, surface, sx, sy, sw, accent, accent2):
        kind, parameters = self._course_demo_definition()
        if kind != self._lab_demo_kind:
            self._lab_demo_kind = kind
            self._lab_demo_values = [parameter[1] for parameter in parameters]
        self._lab_demo_buttons = []

        draw_text(surface, "Interactive explorer - change the values:",
                  sx + sw // 2, sy + 14, get_font(12, bold=True), accent, center=True)
        column_width = sw // len(parameters)
        for index, parameter in enumerate(parameters):
            label, initial = parameter[:2]
            center_x = sx + index * column_width + column_width // 2
            draw_text(surface, label, center_x, sy + 35,
                      get_font(11, bold=True), WHITE, center=True)
            minus_rect = pygame.Rect(center_x - 25, sy + 45, 18, 20)
            plus_rect = pygame.Rect(center_x + 7, sy + 45, 18, 20)
            for rect in (minus_rect, plus_rect):
                pygame.draw.rect(surface, (28, 38, 58), rect, border_radius=4)
                pygame.draw.rect(surface, accent2, rect, 1, border_radius=4)
            draw_text(surface, "-", minus_rect.centerx, minus_rect.centery,
                      get_font(12, bold=True), accent, center=True)
            draw_text(surface, "+", plus_rect.centerx, plus_rect.centery,
                      get_font(12, bold=True), accent, center=True)
            value = self._lab_demo_values[index]
            value_text = f"{value:.1f}" if isinstance(initial, float) else str(value)
            draw_text(surface, value_text, center_x, sy + 55,
                      get_font(12, bold=True), WHITE, center=True)
            self._lab_demo_buttons.extend(
                ((minus_rect, index, -1), (plus_rect, index, 1))
            )

        draw_text(surface, self._lab_demo_result(), sx + sw // 2, sy + 91,
                  get_font(11, bold=True), (150, 255, 180), center=True)

    def _draw_course_lab(self, surface, px, py, pw, ph, accent, accent2):
        course = self.question.get("course", {})
        c_title = course.get("title", "Concept Reference")
        theory = _format_math_notation(course.get("theory", ""))
        example = _format_math_notation(course.get("example", ""))
        widget = course.get("widget", "formula_card")
        if self.difficulty.lower() in ("intermediate", "advanced"):
            if widget in ("formula_card", "matrix_rule", "py_sandbox"):
                if self.theme["deco"] == "circuit":
                    widget = "gate_sim"
                elif self.theme["deco"] == "bitworld":
                    widget = "bit_weights"
                else:
                    widget = "interactive_demo"

        dw, dh = pw - 96, 152
        dx = px + 48
        dy = py + ph - dh - 44

        card = pygame.Surface((dw, dh), pygame.SRCALPHA)
        pygame.draw.rect(card, (12, 18, 34, 246), (0, 0, dw, dh), border_radius=14)
        pygame.draw.rect(card, (*accent, 230), (0, 0, dw, dh), 2, border_radius=14)
        surface.blit(card, (dx, dy))

        # Top badge + concept title
        badge = pygame.Rect(dx + 14, dy + 10, 118, 22)
        pygame.draw.rect(surface, accent, badge, border_radius=6)
        draw_text(surface, "COURSE LAB", badge.centerx, badge.centery,
                  get_font(13, bold=True), (14, 16, 24), center=True)
        title_x = dx + 16
        title_w = dw // 2 + 20
        title_font_size = 15
        while title_font_size > 11 and get_font(title_font_size, bold=True).size(c_title)[0] > title_w:
            title_font_size -= 1
        draw_text(surface, c_title, title_x + title_w // 2, dy + 44,
                  get_font(title_font_size, bold=True), accent, center=True)

        # Left column: Formal Theory Definition
        _draw_wrapped_text_with_overlines(
            surface, theory, dx + 16, dy + 64, self.font_sm, (235, 242, 255), dw // 2 + 20, line_gap=2
        )

        # Right column: Interactive Mini-Sandbox (completely independent of current question)
        sx = dx + dw // 2 + 48
        sy = dy + 14
        sw = dw // 2 - 64
        sh = dh - 28
        pygame.draw.rect(surface, (20, 28, 48), (sx, sy, sw, sh), border_radius=10)
        pygame.draw.rect(surface, (*accent2, 160), (sx, sy, sw, sh), 1, border_radius=10)

        self._lab_gate_a_rect = pygame.Rect(0, 0, 0, 0)
        self._lab_gate_b_rect = pygame.Rect(0, 0, 0, 0)
        self._lab_bit_rects = []
        self._lab_demo_buttons = []

        if widget == "gate_sim":
            draw_text(surface, "Interactive Gate Sandbox (click A/B):",
                      sx + sw // 2, sy + 16, get_font(13, bold=True), accent, center=True)
            gate_x = sx + (sw - 154) // 2
            self._lab_gate_a_rect = pygame.Rect(gate_x, sy + 34, 72, 30)
            self._lab_gate_b_rect = pygame.Rect(gate_x + 82, sy + 34, 72, 30)
            for rect, name, val in ((self._lab_gate_a_rect, "A", self._lab_gate_a), (self._lab_gate_b_rect, "B", self._lab_gate_b)):
                pygame.draw.rect(surface, accent if val else (34, 42, 64), rect, border_radius=6)
                draw_text(surface, f"{name} = {val}", rect.centerx, rect.centery, get_font(14, bold=True),
                          (14, 16, 24) if val else WHITE, center=True)
            a, b = self._lab_gate_a, self._lab_gate_b
            out_line = f"A∧B={a & b}   A∨B={a | b}   A⊕B={a ^ b}   A→B={(1 - a) | b}"
            draw_text(surface, out_line, sx + sw // 2, sy + 84,
                      get_font(14, bold=True), (150, 255, 180), center=True)

        elif widget == "bit_weights":
            draw_text(surface, "Interactive 8-Bit Weight Explorer:",
                      sx + sw // 2, sy + 14, get_font(13, bold=True), accent, center=True)
            weights = [128, 64, 32, 16, 8, 4, 2, 1]
            bw = 34
            bit_row_width = len(weights) * bw + (len(weights) - 1) * 4
            bit_x = sx + (sw - bit_row_width) // 2
            total_val = 0
            for i, w in enumerate(weights):
                bit = self._lab_bits[i]
                if bit:
                    total_val += w
                brect = pygame.Rect(bit_x + i * (bw + 4), sy + 32, bw, 38)
                self._lab_bit_rects.append(brect)
                pygame.draw.rect(surface, accent if bit else (32, 40, 58), brect, border_radius=5)
                draw_text(surface, str(bit), brect.centerx, brect.y + 11, get_font(14, bold=True),
                          (14, 16, 24) if bit else WHITE, center=True)
                draw_text(surface, str(w), brect.centerx, brect.y + 28, get_font(10),
                          (14, 16, 24) if bit else (170, 180, 200), center=True)
            draw_text(surface, f"Dec = {total_val}    |    Hex = 0x{total_val:02X}",
                      sx + sw // 2, sy + 88, get_font(14, bold=True),
                      (150, 255, 180), center=True)

        elif widget == "matrix_rule":
            draw_text(surface, "Generic 2x2 Reference:", sx + 12, sy + 14, get_font(13, bold=True), accent)
            ref_surf = _render_math_line("M = [[a, b; c, d]]", get_font(15, bold=True), WHITE, accent)
            surface.blit(ref_surf, (sx + 14, sy + 32))
            _draw_wrapped_text_with_overlines(
                surface, example, sx + 14, sy + 36 + ref_surf.get_height(),
                get_font(13), (170, 245, 200), sw - 24, accent_color=accent,
            )
        elif widget == "interactive_demo":
            self._draw_interactive_demo(surface, sx, sy, sw, accent, accent2)
        else:  # formula_card / py_sandbox
            lbl_top = "Python Core Rule:" if widget == "py_sandbox" else "General Identity:"
            draw_text(surface, lbl_top, sx + sw // 2, sy + 16,
                      get_font(13, bold=True), accent, center=True)
            _draw_wrapped_text_with_overlines(surface, example, sx + 14, sy + 42, get_font(14), (175, 245, 210), sw - 24)

    # ── Header & Feedback ────────────────────
    def _draw_header(self, surface, px, py, pw, t):
        theme = self.theme
        accent = theme["accent"]

        bw, bh = 420, 38
        bx = SCREEN_W // 2 - bw // 2
        by = py + 14
        pygame.draw.rect(surface, (12, 10, 24), (bx, by, bw, bh), border_radius=10)
        pygame.draw.rect(surface, theme["frame"], (bx, by, bw, bh), 2, border_radius=10)

        draw_text(surface, theme["title"], SCREEN_W // 2, by + bh // 2, self.font_md, accent, center=True)
        step_label = self.question.get("step", theme["callout"])
        draw_text(surface, step_label, SCREEN_W // 2, by + bh + 11, self.font_sm, (215, 225, 245), center=True)

        # Subject tag top-left
        tag = f"{self.subject.get('label', '')}"
        tag_img = self.font_sm.render(tag, True, (20, 20, 26))
        tag_rect = pygame.Rect(px + 20, by + 5, tag_img.get_width() + 20, 26)
        pygame.draw.rect(surface, accent, tag_rect, border_radius=13)
        surface.blit(tag_img, tag_img.get_rect(center=tag_rect.center))

        # Course Lab toggle button top-right
        if self.question.get("course"):
            cw, ch = 110, 28
            self._course_btn_rect = pygame.Rect(px + pw - 234, by + 5, cw, ch)
            c_hover = self._course_btn_rect.collidepoint(_logical_mouse_pos())
            c_fill = accent if (self.show_course or c_hover) else (28, 34, 52)
            c_txt = (14, 16, 24) if (self.show_course or c_hover) else accent
            pygame.draw.rect(surface, c_fill, self._course_btn_rect, border_radius=12)
            pygame.draw.rect(surface, accent, self._course_btn_rect, 2, border_radius=12)
            draw_text(surface, "Course Lab", self._course_btn_rect.centerx, self._course_btn_rect.centery,
                      get_font(14, bold=True), c_txt, center=True)

        if self.timer_remaining_ms is not None:
            remaining = max(0.0, self.timer_remaining_ms / 1000.0)
            ratio = remaining / self.timer_seconds
            timer_color = (
                (76, 201, 240) if self.timer_frozen
                else (116, 238, 166) if ratio > 0.5
                else (255, 190, 81) if ratio > 0.22
                else (255, 92, 102)
            )
            timer_rect = pygame.Rect(px + pw - 112, by + 4, 54, 27)
            pygame.draw.rect(surface, (13, 12, 27), timer_rect, border_radius=10)
            pygame.draw.rect(surface, timer_color, timer_rect, 2, border_radius=10)
            draw_text(
                surface, f"{int(math.ceil(remaining)):02d}s",
                timer_rect.centerx, timer_rect.centery,
                get_font(14, bold=True), timer_color, center=True,
            )
            track = pygame.Rect(timer_rect.x + 5, timer_rect.bottom - 4, timer_rect.width - 10, 2)
            pygame.draw.rect(surface, (46, 42, 59), track, border_radius=1)
            fill = track.copy()
            fill.width = int(track.width * max(0.0, min(1.0, ratio)))
            if fill.width:
                pygame.draw.rect(surface, timer_color, fill, border_radius=1)

    def _draw_feedback(self, surface, px, py, pw, ph):
        fb_text  = "TREAT!  Correct!" if self.result == "correct" else "NOOO!  Not quite -- try again!"
        fb_color = GREEN if self.result == "correct" else RED
        draw_text(surface, fb_text, SCREEN_W // 2, py + ph - 44, self.font_md, fb_color, center=True)