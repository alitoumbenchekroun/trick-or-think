# ─────────────────────────────────────────────
#  settings.py  –  all global constants
# ─────────────────────────────────────────────

# Window
SCREEN_W   = 1024
SCREEN_H   = 640
FPS        = 60
TITLE      = "Trick or Think - Halloween"

# Colours  (R, G, B)
BLACK       = (  0,   0,   0)
WHITE       = (255, 255, 255)
ORANGE      = (220, 100,   0)
DARK_ORANGE = (160,  60,   0)
PURPLE      = ( 80,   0, 120)
DARK_PURPLE = ( 40,   0,  60)
YELLOW      = (255, 210,   0)
GREEN       = ( 50, 200,  80)
RED         = (200,  40,  40)
GREY        = (160, 160, 160)
LIGHT_GREY  = (210, 210, 210)
NIGHT_SKY   = ( 15,  10,  30)
GHOST_WHITE = (220, 230, 255)

# Player
PLAYER_SPEED    = 4
PLAYER_SIZE     = 48          # sprite bounding box (px)

# Ghost AI companion
GHOST_SPEED          = 2
GHOST_FOLLOW_DIST    = 180    # px before ghost starts moving toward player
GHOST_SPEECH_TIMEOUT = 6000   # ms a ghost bubble stays on screen

# World / map
TILE_SIZE  = 64
MAP_COLS   = 16
MAP_ROWS   = 10

# Scoring
POINTS_CORRECT   =  10
POINTS_WRONG     =  -5
POINTS_HINT      =  -2       # deducted when player asks ghost for a hint

# ── Main subjects (the haunted houses on the street) ─────────────────
SUBJECTS = [
    {
        "id":    "algebra",
        "label": "Algebra",
        "color": (100, 30, 160),
        "emoji": "[A]",
        "world_theme": "matrix",
        "world_desc":  "The Matrix Dimension",
        "fun_fact": (
            "The name algebra comes from Arabic al-jabr, part of the title of a 9th-century book by al-Khwarizmi about solving equations."
        ),
        "fun_facts": [
            "The word algorithm comes from the Latinized form of al-Khwarizmi's name.",
        ],
        "sub_houses": [
            {"id": "algebra_equations",   "label": "Equations",   "emoji": "=",
             "color": (120, 40, 180), "topic": "equations"},
            {"id": "algebra_matrices",    "label": "Matrices",    "emoji": "[M]",
             "color": (80,  20, 140), "topic": "matrices"},
            {"id": "algebra_polynomials", "label": "Polynomials", "emoji": "xⁿ",
             "color": (140, 60, 190), "topic": "polynomials"},
        ],
    },
    {
        "id":    "logic",
        "label": "Logic & Proofs",
        "color": (20, 150, 60),
        "emoji": "?!",
        "world_theme": "circuit",
        "world_desc":  "The Circuit Board World",
        "fun_fact": (
            "Boolean algebra is named for George Boole, whose 1847 work gave symbolic form to logical statements."
        ),
        "fun_facts": [
            "Aristotle's 4th-century BCE syllogisms were an early formal system for testing whether conclusions follow from premises.",
        ],
        "sub_houses": [
            {"id": "logic_boolean",   "label": "Boolean",   "emoji": "T/F",
             "color": (20, 160, 70),  "topic": "boolean"},
            {"id": "logic_proofs",    "label": "Proofs",    "emoji": "|-",
             "color": (10, 120, 50),  "topic": "proofs"},
            {"id": "logic_fallacies", "label": "Fallacies", "emoji": "???",
             "color": (30, 180, 80),  "topic": "fallacies"},
            {"id": "logic_sets", "label": "Sets", "topic": "sets", "emoji": "∩", "color": (110, 255, 150)},
            {"id": "logic_relations", "label": "Relations", "topic": "relations", "emoji": "~", "color": (150, 255, 180)},
        ],
    },
    {
        "id":    "probability",
        "label": "Probability",
        "color": (200, 90, 0),
        "emoji": "%",
        "world_theme": "casino",
        "world_desc":  "The Ghost Casino",
        "fun_fact": (
            "Modern probability took a big step in 1654, when Pascal and Fermat exchanged letters about gambling problems."
        ),
        "fun_facts": [
            "Gerolamo Cardano wrote one of the earliest works on probability and games of chance in the 16th century; it was published after his death.",
        ],
        "sub_houses": [
            {"id": "prob_basic",       "label": "Basic Odds",    "emoji": "P(A)",
             "color": (210, 100, 10), "topic": "basic_prob"},
            {"id": "prob_conditional", "label": "Conditional",   "emoji": "P(B|A)",
             "color": (170,  70,  0), "topic": "conditional"},
            {"id": "prob_combos",      "label": "Combinations",  "emoji": "C(n,k)",
             "color": (230, 120, 20), "topic": "combinations"},
            {"id": "prob_expectation", "label": "Expectation", "topic": "expectation", "emoji": "E[X]", "color": (255, 205, 85)},
            {"id": "prob_distributions", "label": "Distributions", "topic": "distributions", "emoji": "σ", "color": (255, 170, 100)},
        
        ],
    },
    {
        "id":    "python",
        "label": "Python Coding",
        "color": (0, 100, 180),
        "emoji": ">>>",
        "world_theme": "terminal",
        "world_desc":  "The Dark Terminal",
        "fun_fact": (
            "Python was named after the comedy group Monty Python, not the snake; Guido van Rossum wanted a short, distinctive name."
        ),
        "fun_facts": [
            "Guido van Rossum began writing Python in 1989 and released its first public version in 1991 as a successor to ABC.",
        ],
        "sub_houses": [
            {"id": "py_basics",    "label": "Basics",       "emoji": "py",
             "color": (10, 110, 190), "topic": "py_basics"},
            {"id": "py_lists",     "label": "Lists & Loops","emoji": "[ ]",
             "color": (0,  80, 160),  "topic": "py_lists"},
            {"id": "py_functions", "label": "Functions",    "emoji": "f(x)",
             "color": (20, 130, 200), "topic": "py_functions"},
            {"id": "py_algorithms", "label": "Algorithms", "topic": "algorithms", "emoji": "O(n)", "color": (130, 250, 140)},
            {"id": "py_complexity",  "label": "Complexity", "topic": "complexity", "emoji": "θ", "color": (100, 220, 255)},
        ],
    },
    {
        "id":    "binary",
        "label": "Binary & Bits",
        "color": (10, 90, 20),
        "emoji": "01",
        "world_theme": "bitworld",
        "world_desc":  "The Bit Dimension",
        "fun_fact": (
            "Gottfried Wilhelm Leibniz published an account of binary arithmetic in 1703, showing numbers could be written using only 0 and 1."
        ),
        "fun_facts": [
            "Claude Shannon showed in a 1937 thesis how Boolean logic could describe electrical relay circuits, helping connect binary ideas to digital computing.",
        ],
        "sub_houses": [
            {"id": "bin_convert", "label": "Conversion",  "emoji": "0b",
             "color": (15, 100, 25), "topic": "conversion"},
            {"id": "bin_ops",     "label": "Bit Ops",     "emoji": "&|^",
             "color": (5,   70, 15), "topic": "bit_ops"},
            {"id": "bin_hex",     "label": "Hex & Bytes", "emoji": "0x",
             "color": (25, 120, 35), "topic": "hex"},
            {"id": "bin_bitmasks", "label": "Bitmasks", "topic": "bitmasks", "emoji": "0xFF", "color": (70, 250, 195)},
            {"id": "bin_floats", "label": "Floats IEEE", "topic": "floats", "emoji": "1.0", "color": (100, 255, 170)},
        ],
    },
    {
        "id":    "sequences",
        "label": "Sequences & Series",
        "color": (180, 60, 220),
        "emoji": "Σ∞",
        "world_theme": "sequences",
        "world_desc":  "The Infinite Series Hall",
        "fun_fact": (
            "Euler proved that 1 + 1/4 + 1/9 + 1/16 + ... = π²/6, a stunning link between integers and π."
        ),
        "fun_facts": [
            "Zeno's paradoxes challenged ancient Greeks with the idea that infinitely many steps could sum to a finite distance.",
        ],
        "sub_houses": [
            {"id": "seq_patterns", "label": "Patterns", "topic": "sequences", "emoji": "Σ", "color": (110, 255, 195)},
            {"id": "seq_arith",    "label": "Arithmetic",    "topic": "seq_arith",    "emoji": "d",  "color": (190, 70, 230)},
            {"id": "seq_geom",     "label": "Geometric",     "topic": "seq_geom",     "emoji": "q",  "color": (150, 50, 200)},
            {"id": "seq_recur",    "label": "Recurrences",   "topic": "seq_recur",    "emoji": "un", "color": (210, 90, 240)},
            {"id": "seq_series",   "label": "Series",        "topic": "seq_series",   "emoji": "Σ",  "color": (170, 120, 255)},
        ],
    },
    {
        "id":    "linear_algebra",
        "label": "Linear Algebra",
        "color": (0, 160, 200),
        "emoji": "⊗",
        "world_theme": "linear_algebra",
        "world_desc":  "The Vector Space Vault",
        "fun_fact": (
            "Linear algebra underlies everything from computer graphics and machine learning to quantum mechanics."
        ),
        "fun_facts": [
            "Gauss elimination, formalized around 1800, is still the backbone of numerical linear algebra software today.",
        ],
        "sub_houses": [
            {"id": "la_overview",   "label": "Overview",       "topic": "linear_algebra", "emoji": "⊗", "color": (90, 200, 255)},
            {"id": "la_vectors",     "label": "Vectors",        "topic": "la_vectors",     "emoji": "v",  "color": (10, 170, 210)},
            {"id": "la_matrices",    "label": "Matrices",       "topic": "la_matrices",    "emoji": "[M]","color": (0, 130, 180)},
            {"id": "la_systems",     "label": "Lin. Systems",   "topic": "la_systems",     "emoji": "Ax", "color": (20, 190, 220)},
            {"id": "la_eigenvalues", "label": "Eigenvalues",    "topic": "la_eigenvalues", "emoji": "λ",  "color": (60, 220, 255)},
        ],
    },
    {
        "id":    "functions",
        "label": "Functions",
        "color": (80, 140, 220),
        "emoji": "f(x)",
        "world_theme": "functions",
        "world_desc":  "The Function Observatory",
        "fun_fact": (
            "A function assigns exactly one output to each input in its domain."
        ),
        "fun_facts": [
            "The notation f(x) became widely used after Leonhard Euler introduced it in the 18th century.",
        ],
        "sub_houses": [
            {"id": "math_functions", "label": "Function Rules", "topic": "math_functions", "emoji": "f(x)", "color": (90, 155, 235)},
            {"id": "function_graphs", "label": "Graphs & Shifts", "topic": "function_graphs", "emoji": "↗", "color": (70, 130, 220)},
            {"id": "function_composition", "label": "Composition", "topic": "function_composition", "emoji": "f∘g", "color": (110, 175, 245)},
        ],
    },
    {
        "id":    "calculus",
        "label": "Calculus",
        "color": (190, 90, 210),
        "emoji": "∫",
        "world_theme": "calculus",
        "world_desc":  "The Infinite Calculus Hall",
        "fun_fact": (
            "Calculus was developed independently by Isaac Newton and Gottfried Wilhelm Leibniz in the 17th century."
        ),
        "fun_facts": [
            "The derivative describes instantaneous change, while the integral accumulates quantities over an interval.",
        ],
        "sub_houses": [
            {"id": "math_calculus", "label": "Calculus Basics", "topic": "math_calculus", "emoji": "Δ", "color": (210, 110, 225)},
            {"id": "calculus_derivatives", "label": "Derivatives", "topic": "calculus_derivatives", "emoji": "dy/dx", "color": (190, 85, 220)},
            {"id": "calculus_integrals", "label": "Integrals", "topic": "calculus_integrals", "emoji": "∫", "color": (230, 130, 240)},
        ],
    },
    {
        "id":    "arithmetic_z",
        "label": "Arithmetic in Z",
        "color": (220, 140, 0),
        "emoji": "ℤ",
        "world_theme": "arithmetic",
        "world_desc":  "The Number Tower",
        "fun_fact": (
            "Euclid's algorithm for the GCD, written around 300 BCE, is one of the oldest algorithms still in use."
        ),
        "fun_facts": [
            "Fermat's Last Theorem, that xⁿ + yⁿ = zⁿ has no positive integer solutions for n > 2, was proven by Andrew Wiles in 1995 after 358 years.",
        ],
        "sub_houses": [
            {"id": "arith_divisibility","label": "Divisibility","topic": "divisibility",    "emoji": "|", "color": (230, 150, 10)},
            {"id": "arith_primes",      "label": "Primes",       "topic": "primes",          "emoji": "p", "color": (200, 120, 0)},
            {"id": "arith_modular",     "label": "Modular",      "topic": "modular_arith",   "emoji": "≡", "color": (240, 165, 20)},
            {"id": "arith_pgcd",        "label": "GCD & LCM",    "topic": "gcd_lcm",         "emoji": "∧", "color": (255, 195, 60)},
        ],
    },
]

# Difficulty levels
DIFFICULTIES = ["Beginner", "Intermediate", "Advanced"]
