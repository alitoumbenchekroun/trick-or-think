# ─────────────────────────────────────────────
#  symbols.py
#  Replaces Unicode math/logic symbols that
#  most fonts cannot render (shows as squares)
#  with clean ASCII equivalents.
#
#  Call clean(text) on any string before
#  passing it to pygame font.render().
# ─────────────────────────────────────────────

_TABLE = {
    # Logic
    "¬":  "NOT ",
    "∨":  " OR ",
    "∧":  " AND ",
    "→":  " -> ",
    "↔":  " <-> ",
    "⊢":  " |- ",
    "⊨":  " |= ",
    "⊤":  "True",
    "⊥":  "False",
    "∀":  "forall ",
    "∃":  "exists ",

    # Set theory
    "∩":  " ∩ ",   # keep if font supports it, else fallback below
    "∪":  " ∪ ",
    "∅":  "{}",
    "∈":  " in ",
    "∉":  " not in ",
    "⊆":  " subset ",
    "⊂":  " subset ",
    "⊇":  " superset ",

    # Arithmetic / calculus
    "π":  "pi",
    "∞":  "inf",
    "√":  "sqrt",
    "²":  "^2",
    "³":  "^3",
    "×":  "x",
    "÷":  "/",
    "≠":  "!=",
    "≤":  "<=",
    "≥":  ">=",
    "≈":  "~=",
    "±":  "+/-",
    "·":  "*",

    # Fancy arrows / misc
    "→":  "->",
    "←":  "<-",
    "↑":  "^",
    "↓":  "v",
    "⇒":  "=>",
    "⇔":  "<=>",

    # Subscript / superscript digits (common in math notation)
    "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
    "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9",
    "⁰": "^0","¹": "^1","⁴": "^4","⁵": "^5","⁶": "^6",
    "⁷": "^7","⁸": "^8","⁹": "^9",

    "⁰": "^0", "¹": "^1", "⁴": "^4", "⁵": "^5", "⁶": "^6",
    "⁷": "^7", "⁸": "^8", "⁹": "^9", "ᵀ": "^T",
}

# Symbols that DejaVu Sans CAN render — keep them as-is
# when DejaVu is available; replace only when using lesser fonts.
_DEJAVU_OK = {
    "π", "√", "×", "÷", "≠", "≤", "≥", "≈", "±", "·",
    "∞", "∩", "∪", "∅", "∈", "∉", "⊆",
}


def clean(text: str, dejavu_available: bool = False) -> str:
    """
    Replace problematic Unicode symbols with ASCII equivalents.
    If dejavu_available=True, symbols that DejaVu can handle are kept.
    """
    for symbol, replacement in _TABLE.items():
        if dejavu_available and symbol in _DEJAVU_OK:
            continue
        text = text.replace(symbol, replacement)
    return text
