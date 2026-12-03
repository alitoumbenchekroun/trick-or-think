# ─────────────────────────────────────────────
#  font_manager.py
#  Finds the best available Unicode font and
#  exposes a single get_font(size, bold) call.
#
#  Priority order on Windows:
#    1. DejaVu Sans   – excellent Unicode math coverage
#    2. Segoe UI      – ships with Windows, good coverage
#    3. Arial Unicode MS – broad but no bold variant
#    4. Tahoma        – fallback, most Latin + Greek
#    5. pygame default – last resort (shows squares for
#                        symbols, but never crashes)
# ─────────────────────────────────────────────
import os
import pygame

# Candidate font family names (pygame SysFont names)
_CANDIDATES = [
    "dejavusanstruetype",         # C:\Windows\Fonts\DejaVuSans.ttf  (confirmed)
    "dejavusans",
    "segoeuisymbol",              # confirmed present
    "segoeui",
    "arialunicodems",
    "arial",
    "tahoma",
    "verdana",
    "freesans",
    "liberationsans",
]

_chosen_family: str | None = None
_cache: dict[tuple, pygame.font.Font] = {}
_font_specs: dict[int, tuple[int, bool]] = {}


def _pick_family() -> str | None:
    """Return the first family name that pygame can actually load."""
    available = set(pygame.font.get_fonts())
    for name in _CANDIDATES:
        if name in available:
            return name
    return None


def _find_dejavu_ttf() -> str | None:
    """
    Try to locate DejaVuSans.ttf on disk.
    pygame ships it bundled since 2.1 but doesn't always expose it via
    get_fonts().  We probe a few known locations.
    """
    import sys
    search = []

    # Next to the pygame package itself
    try:
        import pygame as _pg
        pkg_dir = os.path.dirname(_pg.__file__)
        search += [
            os.path.join(pkg_dir, "fonts", "DejaVuSans.ttf"),
            os.path.join(pkg_dir, "DejaVuSans.ttf"),
        ]
    except Exception:
        pass

    # Common Windows / Linux paths
    search += [
        r"C:\Windows\Fonts\DejaVuSans.ttf",
        r"C:\Windows\Fonts\dejavusans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
    ]

    # Alongside this file (if someone drops it in components/)
    here = os.path.dirname(__file__)
    search += [
        os.path.join(here, "DejaVuSans.ttf"),
        os.path.join(here, "..", "assets", "DejaVuSans.ttf"),
    ]

    for p in search:
        if os.path.isfile(p):
            return p
    return None


def _find_dejavu_bold_ttf() -> str | None:
    import pygame as _pg
    search = []
    try:
        pkg_dir = os.path.dirname(_pg.__file__)
        search += [
            os.path.join(pkg_dir, "fonts", "DejaVuSans-Bold.ttf"),
            os.path.join(pkg_dir, "DejaVuSans-Bold.ttf"),
        ]
    except Exception:
        pass
    search += [
        r"C:\Windows\Fonts\DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    here = os.path.dirname(__file__)
    search += [
        os.path.join(here, "DejaVuSans-Bold.ttf"),
        os.path.join(here, "..", "assets", "DejaVuSans-Bold.ttf"),
    ]
    for p in search:
        if os.path.isfile(p):
            return p
    return None


# Resolved TTF paths (None = not found, use SysFont fallback)
_DEJAVU_PATH      = None
_DEJAVU_BOLD_PATH = None
_TTF_RESOLVED     = False


def _resolve_ttf():
    global _DEJAVU_PATH, _DEJAVU_BOLD_PATH, _TTF_RESOLVED
    if _TTF_RESOLVED:
        return
    _DEJAVU_PATH      = _find_dejavu_ttf()
    _DEJAVU_BOLD_PATH = _find_dejavu_bold_ttf()
    _TTF_RESOLVED     = True


def get_font(size: int, bold: bool = False) -> pygame.font.Font:
    
    global _chosen_family
    key = (size, bold)
    if key in _cache:
        font = _cache[key]
        _font_specs[id(font)] = key
        return font

    pygame.font.init()
    _resolve_ttf()

    font = None

    # 1. Try DejaVu TTF from disk (best Unicode coverage)
    if bold and _DEJAVU_BOLD_PATH:
        try:
            font = pygame.font.Font(_DEJAVU_BOLD_PATH, size)
        except Exception:
            font = None
    if font is None and _DEJAVU_PATH:
        try:
            font = pygame.font.Font(_DEJAVU_PATH, size)
            if bold:
                font.set_bold(True)
        except Exception:
            font = None

    # 2. Try SysFont
    if font is None:
        if _chosen_family is None:
            _chosen_family = _pick_family()
        if _chosen_family:
            try:
                font = pygame.font.SysFont(_chosen_family, size, bold=bold)
            except Exception:
                font = None

    # 3. pygame built-in default (guaranteed, but limited glyphs)
    if font is None:
        font = pygame.font.Font(None, size)

    _cache[key] = font
    _font_specs[id(font)] = key
    return font


def get_scaled_font(font: pygame.font.Font, scale: int) -> pygame.font.Font | None:
    """Return the same managed font rendered at a larger point size."""
    spec = _font_specs.get(id(font))
    if spec is None:
        return None
    size, bold = spec
    return get_font(size * scale, bold)


def debug_info() -> str:
    """Return a one-line summary of what font will be used."""
    _resolve_ttf()
    if _DEJAVU_PATH:
        return f"DejaVu Sans TTF ({_DEJAVU_PATH})"
    fam = _pick_family()
    if fam:
        return f"SysFont: {fam}"
    return "pygame default (limited symbols)"
