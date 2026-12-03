# ─────────────────────────────────────────────────────────────────
#  questions.py  –  100% Interactive Multi-Widget Question Bank
#
#  Interactive types:
#    - "matrix_fill"   : 2x2 interactive matrix brackets with 4 cells
#    - "fill_blank"    : inline input boxes inside equations / code / bits
#    - "truth_table"   : clickable T/F or 0/1 switches in logic tables
#    - "geometry_fill" : live geometric diagram with clickable/fillable labels
#    - "prob_grid"     : interactive sample-space outcome picker + fraction
#
#  Each question includes:
#    - "course": {
#          "title"  : concept title,
#          "theory" : pure general rule / theorem (never question-specific),
#          "widget" : "gate_sim" | "matrix_rule" | "py_sandbox" | "bit_weights" | "formula_card",
#          "example": generic unrelated worked example
#      }
#    - "explanation": targeted hint used ONLY when pressing [H] (-2 pts)
# ─────────────────────────────────────────────────────────────────

QUESTIONS = {

    # ══════════════════════════════════════════════════════════════
    #  1. ALGEBRA
    # ══════════════════════════════════════════════════════════════

    "equations": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Linear Isolation",
                "course": {
                    "title": "Linear Equation Balance",
                    "theory": "For ax + b = c (a != 0): apply the inverse operation to isolate ax first, then divide both sides by a.",
                    "widget": "formula_card",
                    "example": "Generic rule:  ax + b = c   =>   x = (c - b) / a"
                },
                "text": "Isolate x step-by-step for:   2x + 4 = 10",
                "template": "2x = {0}    =>    x = {1}",
                "blanks": [["6"], ["3"]],
                "placeholders": ["2x", "x"],
                "explanation": "Subtract 4 from 10 to get 2x, then divide by 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Two-Step Balance",
                "course": {
                    "title": "Undoing Subtraction & Multiplication",
                    "theory": "Addition undoes subtraction (+b cancels -b); division undoes multiplication (/a cancels *a).",
                    "widget": "formula_card",
                    "example": "Generic rule:  ax - b = c   =>   ax = c + b"
                },
                "text": "Complete both steps to solve:   5x - 15 = 10",
                "template": "5x = {0}    =>    x = {1}",
                "blanks": [["25"], ["5"]],
                "placeholders": ["5x", "x"],
                "explanation": "Add 15 to 10 first, then divide the result by 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Distributing & Combining",
                "course": {
                    "title": "Distributive Law",
                    "theory": "Distributivity: k(u + v) = ku + kv. Combine terms carrying the same power of x.",
                    "widget": "formula_card",
                    "example": "Generic rule:  k(x + m) - nx = (k - n)x + km"
                },
                "text": "Expand and simplify:   3(x + 2) - x",
                "template": "{0}x + {1}",
                "blanks": [["2"], ["6"]],
                "placeholders": ["coeff", "const"],
                "explanation": "3*x - x gives 2x, and 3*2 gives 6."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Variables on Both Sides",
                "course": {
                    "title": "Collecting Variables",
                    "theory": "To solve ax + b = cx + d, gather all x-terms on one side and constants on the other.",
                    "widget": "formula_card",
                    "example": "Generic rule:  (a - c)x = d - b"
                },
                "text": "Solve for x:   2x + 3 = 3x - 5",
                "template": "3 + 5 = 3x - 2x    =>    x = {0}",
                "blanks": [["8"]],
                "placeholders": ["x"],
                "explanation": "Move 2x to the right and -5 to the left."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Quadratic Factoring",
                "course": {
                    "title": "Monic Quadratic Trinomials",
                    "theory": "x^2 - Sx + P = (x - r1)(x - r2) where r1 + r2 = S (sum of roots) and r1 * r2 = P (product of roots).",
                    "widget": "formula_card",
                    "example": "Generic rule:  (x - r1)(x - r2) = 0  <=>  x = r1 or x = r2"
                },
                "text": "Factor the quadratic:   x^2 - 5x + 6 = 0",
                "template": "(x - {0})(x - {1}) = 0",
                "blanks": [["2", "3"], ["3", "2"]],
                "placeholders": ["r1", "r2"],
                "explanation": "Find two integers that multiply to 6 and add up to 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Absolute Value Distance",
                "course": {
                    "title": "Absolute Value as Distance",
                    "theory": "|x - c| = d (with d > 0) means the distance between x and c on the number line equals d.",
                    "widget": "formula_card",
                    "example": "Generic rule:  |x - c| = d  <=>  x = c + d  or  x = c - d"
                },
                "text": "Find both solutions of:   |x - 2| = 5",
                "template": "x = {0}   or   x = {1}",
                "blanks": [["7", "-3"], ["-3", "7"]],
                "placeholders": ["sol1", "sol2"],
                "explanation": "Compute 2 + 5 and 2 - 5."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Discriminant & Double Root",
                "course": {
                    "title": "Quadratic Discriminant",
                    "theory": "For ax^2 + bx + c = 0, Delta = b^2 - 4ac determines the number of real roots: >0 (two), =0 (one double), <0 (none).",
                    "widget": "formula_card",
                    "example": "Generic rule:  Delta = 0  <=>  b^2 = 4ac"
                },
                "text": "Find both values of k so  x^2 + kx + 9 = 0  has a single double root:",
                "template": "Delta = k^2 - 36 = 0   =>   k = {0}  or  {1}",
                "blanks": [["6", "-6"], ["-6", "6"]],
                "placeholders": ["k1", "k2"],
                "explanation": "Set k^2 - 4(1)(9) = 0 and take +/- square root."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Vieta's Sum & Product",
                "course": {
                    "title": "Vieta's Formulas",
                    "theory": "If r1, r2 are roots of ax^2 + bx + c = 0, then r1 + r2 = -b/a and r1 * r2 = c/a without solving for roots.",
                    "widget": "formula_card",
                    "example": "Generic rule:  Sum = -b / a   |   Product = c / a"
                },
                "text": "Give the root sum and product for:   2x^2 - 7x + 3 = 0",
                "template": "Sum = {0}    |    Product = {1}",
                "blanks": [["7/2", "3.5"], ["3/2", "1.5"]],
                "placeholders": ["sum", "prod"],
                "explanation": "Here a = 2, b = -7, c = 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Logarithm & Exponent",
                "course": {
                    "title": "Logarithm-Exponential Duality",
                    "theory": "For base b > 0 (b != 1) and x > 0: log_b(x) = y is by definition equivalent to b^y = x.",
                    "widget": "formula_card",
                    "example": "Generic rule:  log_b(x) = y  <=>  x = b^y"
                },
                "text": "Solve  log2(x) = 5  and  2^(y + 1) = 64:",
                "template": "x = {0}    |    y = {1}",
                "blanks": [["32"], ["5"]],
                "placeholders": ["x", "y"],
                "explanation": "x = 2^5, and 64 = 2^6 so y + 1 = 6."
            },
        ],
    },

    "matrices": {
        "Beginner": [
            {
                "type": "matrix_fill",
                "step": "Step 1/3 - Entry-Wise Matrix Addition",
                "course": {
                    "title": "Matrix Addition",
                    "theory": "Two matrices of identical dimensions m x n are added entry-by-entry: (A + B)_{i,j} = A_{i,j} + B_{i,j}.",
                    "widget": "matrix_rule",
                    "example": "[[a, b], [c, d]] + [[e, f], [g, h]] = [[a+e, b+f], [c+g, d+h]]"
                },
                "text": "Fill the resulting 2x2 matrix:   [[1, 2], [3, 4]] + [[0, 1], [1, 0]]",
                "cells": [["1"], ["3"], ["4"], ["4"]],
                "placeholders": ["a11", "a12", "a21", "a22"],
                "explanation": "Add each entry at position (i, j) with its counterpart."
            },
            {
                "type": "matrix_fill",
                "step": "Step 2/3 - Identity Matrix Structure",
                "course": {
                    "title": "The Identity Matrix I_n",
                    "theory": "The n x n identity matrix I_n has 1s along the main diagonal (i = j) and 0s everywhere else (i != j).",
                    "widget": "matrix_rule",
                    "example": "I_n * A = A * I_n = A"
                },
                "text": "Construct the 2x2 Identity Matrix  I_2:",
                "cells": [["1"], ["0"], ["0"], ["1"]],
                "placeholders": ["d11", "d12", "d21", "d22"],
                "explanation": "Place 1 on top-left and bottom-right, 0 off-diagonal."
            },
            {
                "type": "matrix_fill",
                "step": "Step 3/3 - Scalar Multiplication",
                "course": {
                    "title": "Scalar-Matrix Product",
                    "theory": "Multiplying a matrix A by a scalar k multiplies every single entry by k: (kA)_{i,j} = k * A_{i,j}.",
                    "widget": "matrix_rule",
                    "example": "k * [[a, b], [c, d]] = [[ka, kb], [kc, kd]]"
                },
                "text": "Compute the 2x2 matrix:   3 * [[1, -2], [0, 4]]",
                "cells": [["3"], ["-6"], ["0"], ["12"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "Multiply each of the four entries by 3."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - 2x2 Determinant",
                "course": {
                    "title": "Determinant of a 2x2 Matrix",
                    "theory": "For A = [[a, b], [c, d]], det(A) = ad - bc. A square matrix is invertible if and only if det(A) != 0.",
                    "widget": "matrix_rule",
                    "example": "det([[a, b], [c, d]]) = a*d - b*c"
                },
                "text": "Compute the determinant of  A = [[3, 1], [2, 4]]:",
                "template": "det(A) = (3 * 4) - (1 * 2) = {0}",
                "blanks": [["10"]],
                "placeholders": ["det"],
                "explanation": "Subtract the anti-diagonal product (2) from the main diagonal (12)."
            },
            {
                "type": "matrix_fill",
                "step": "Step 2/3 - Matrix Transpose",
                "course": {
                    "title": "Matrix Transposition",
                    "theory": "The transpose A^T reflects entries across the main diagonal: rows become columns, (A^T)_{i,j} = A_{j,i}.",
                    "widget": "matrix_rule",
                    "example": "[[a, b], [c, d]]^T = [[a, c], [b, d]]"
                },
                "text": "Fill the transpose  A^T  for  A = [[1, 2], [3, 4]]:",
                "cells": [["1"], ["3"], ["2"], ["4"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "Swap the off-diagonal entries (2 and 3)."
            },
            {
                "type": "matrix_fill",
                "step": "Step 3/3 - 2x2 Matrix Product",
                "course": {
                    "title": "Matrix Multiplication",
                    "theory": "Entry (i, j) of AB is the dot product of row i of A with column j of B.",
                    "widget": "matrix_rule",
                    "example": "(AB)_{i,j} = sum_k A_{i,k} * B_{k,j}"
                },
                "text": "Compute the product:   [[2, 0], [1, 3]] * [[1, 2], [0, 1]]",
                "cells": [["2"], ["4"], ["1"], ["5"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "Row 1 dot Col 1 = 2; Row 1 dot Col 2 = 4; Row 2 dot Col 1 = 1; Row 2 dot Col 2 = 2 + 3."
            },
        ],
        "Advanced": [
            {
                "type": "matrix_fill",
                "step": "Step 1/3 - Computing A^(-1) (Unit Det)",
                "course": {
                    "title": "2x2 Matrix Inverse Formula",
                    "theory": "When det(A) = ad - bc != 0, A^(-1) = (1 / det(A)) * [[d, -b], [-c, a]]: swap main diagonal, negate off-diagonal.",
                    "widget": "matrix_rule",
                    "example": "[[a, b], [c, d]]^(-1) = (1/(ad-bc)) * [[d, -b], [-c, a]]"
                },
                "text": "Compute  A^(-1)  for  A = [[2, 1], [5, 3]]   (note: det(A) = 1):",
                "cells": [["3"], ["-1"], ["-5"], ["2"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "Swap 2 and 3 on the main diagonal, and negate 1 and 5."
            },
            {
                "type": "matrix_fill",
                "step": "Step 2/3 - Computing A^(-1) (Scaled Det)",
                "course": {
                    "title": "Scaling by 1 / det(A)",
                    "theory": "After forming the adjugate [[d, -b], [-c, a]], divide every entry by det(A) = ad - bc.",
                    "widget": "matrix_rule",
                    "example": "Verify: A * A^(-1) = I_2"
                },
                "text": "Compute  B^(-1)  for  B = [[4, 2], [1, 1]]   (det(B) = 2):",
                "cells": [["0.5", "1/2"], ["-1"], ["-0.5", "-1/2"], ["2"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "Adjugate is [[1, -2], [-1, 4]]; divide every entry by det(B) = 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Trace & Determinant Invariants",
                "course": {
                    "title": "Trace & Eigenvalue Sum/Product",
                    "theory": "For any square matrix A, Tr(A) = sum of diagonal entries = sum of eigenvalues, and det(A) = product of eigenvalues.",
                    "widget": "matrix_rule",
                    "example": "Tr([[a, b], [c, d]]) = a + d"
                },
                "text": "For  M = [[5, -2], [1, 3]], find Tr(M) and det(M):",
                "template": "Tr(M) = {0}    |    det(M) = {1}",
                "blanks": [["8"], ["17"]],
                "placeholders": ["Tr", "det"],
                "explanation": "Tr(M) = 5 + 3; det(M) = 5*3 - (-2)*1."
            },
        ],
    },

    "polynomials": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Degree & Leading Coefficient",
                "course": {
                    "title": "Polynomial Anatomy",
                    "theory": "In P(x) = a_n x^n + ... + a_0 (a_n != 0), n is the degree and a_n is the leading coefficient.",
                    "widget": "formula_card",
                    "example": "Leading term determines end-behavior as |x| -> infinity."
                },
                "text": "For  P(x) = 4x^3 - 2x + 7, identify its degree and leading coefficient:",
                "template": "Degree = {0}    |    Leading coeff = {1}",
                "blanks": [["3"], ["4"]],
                "placeholders": ["deg", "lead"],
                "explanation": "Highest power of x is 3, and its multiplier is 4."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Binomial Expansion",
                "course": {
                    "title": "Product of Two Monic Binomials",
                    "theory": "(x + a)(x + b) = x^2 + (a + b)x + ab.",
                    "widget": "formula_card",
                    "example": "Middle term adds constants; last term multiplies them."
                },
                "text": "Expand  (x + 2)(x + 3):",
                "template": "x^2 + {0}x + {1}",
                "blanks": [["5"], ["6"]],
                "placeholders": ["b", "c"],
                "explanation": "Sum = 2 + 3; Product = 2 * 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Polynomial Evaluation",
                "course": {
                    "title": "Evaluating P(a)",
                    "theory": "P(0) always equals the constant term a_0; P(1) equals the sum of all coefficients.",
                    "widget": "formula_card",
                    "example": "P(1) = a_n + a_{n-1} + ... + a_0"
                },
                "text": "For  P(x) = x^2 - 3x + 5, evaluate P(0) and P(1):",
                "template": "P(0) = {0}    |    P(1) = {1}",
                "blanks": [["5"], ["3"]],
                "placeholders": ["P(0)", "P(1)"],
                "explanation": "P(0) = 5; P(1) = 1 - 3 + 5."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Difference of Squares",
                "course": {
                    "title": "Difference of Squares Identity",
                    "theory": "For any expressions u and v: u^2 - v^2 = (u + v)(u - v).",
                    "widget": "formula_card",
                    "example": "Notice the middle cross-terms +uv and -uv cancel out."
                },
                "text": "Factor  x^2 - 9:",
                "template": "(x + {0})(x - {1})",
                "blanks": [["3"], ["3"]],
                "placeholders": ["a", "b"],
                "explanation": "Since 9 = 3^2, use +3 and -3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Square of a Binomial",
                "course": {
                    "title": "Perfect Square Trinomials",
                    "theory": "(u - v)^2 = u^2 - 2uv + v^2. Never omit the double-product term -2uv.",
                    "widget": "formula_card",
                    "example": "(u +/- v)^2 = u^2 +/- 2uv + v^2"
                },
                "text": "Expand  (x - 2)^2:",
                "template": "x^2 - {0}x + {1}",
                "blanks": [["4"], ["4"]],
                "placeholders": ["b", "c"],
                "explanation": "2 * x * 2 = 4x, and (-2)^2 = 4."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Quadratic Factorization",
                "course": {
                    "title": "Factoring x^2 + sx + p",
                    "theory": "Find integers u, v such that u + v = s and u * v = p to write (x + u)(x + v).",
                    "widget": "formula_card",
                    "example": "Check signs: p > 0 means u and v share the same sign."
                },
                "text": "Factor  x^2 + 7x + 12:",
                "template": "(x + {0})(x + {1})",
                "blanks": [["3", "4"], ["4", "3"]],
                "placeholders": ["u", "v"],
                "explanation": "3 + 4 = 7 and 3 * 4 = 12."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Remainder Theorem",
                "course": {
                    "title": "Polynomial Remainder Theorem",
                    "theory": "Dividing P(x) by (x - a) yields P(x) = (x - a)Q(x) + R, so the constant remainder is R = P(a).",
                    "widget": "formula_card",
                    "example": "P(a) = 0  <=>  (x - a) divides P(x) evenly"
                },
                "text": "Find the remainder when  P(x) = x^3 - 2x + 4  is divided by (x - 1):",
                "template": "Remainder = P(1) = {0}",
                "blanks": [["3"]],
                "placeholders": ["R"],
                "explanation": "Compute 1^3 - 2(1) + 4."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Factor Theorem",
                "course": {
                    "title": "Factor Theorem",
                    "theory": "(x + a) = (x - (-a)) is a factor of P(x) if and only if P(-a) = 0.",
                    "widget": "formula_card",
                    "example": "Root x = -a  <=>  Factor (x + a)"
                },
                "text": "Find k so (x + 1) divides  P(x) = x^3 + kx + 2:",
                "template": "P(-1) = 0   =>   k = {0}",
                "blanks": [["1"]],
                "placeholders": ["k"],
                "explanation": "(-1)^3 + k(-1) + 2 = 0  =>  1 - k = 0."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Cubic Root Relations",
                "course": {
                    "title": "Vieta's Formulas for Cubics",
                    "theory": "For x^3 + bx^2 + cx + d = 0 with roots r1, r2, r3: r1+r2+r3 = -b and r1*r2*r3 = -d.",
                    "widget": "formula_card",
                    "example": "Alternating signs: -b, +c, -d"
                },
                "text": "For  x^3 - 6x^2 + 11x - 6 = 0, give the sum and product of its 3 roots:",
                "template": "Sum = {0}    |    Product = {1}",
                "blanks": [["6"], ["6"]],
                "placeholders": ["sum", "prod"],
                "explanation": "Sum = -(-6) = 6; Product = -(-6) = 6."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  2. GEOMETRY
    # ══════════════════════════════════════════════════════════════

    "shapes": {
        "Beginner": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Square Metrics",
                "course": {
                    "title": "Square Perimeter & Area",
                    "theory": "A square of side s has 4 equal sides: Perimeter P = 4s and Area A = s^2.",
                    "widget": "formula_card",
                    "example": "Doubling side s doubles P, but quadruples A."
                },
                "shape": "square",
                "labels": ["s = 9", "P = ?", "A = ?"],
                "text": "A square has side s = 9. Fill its perimeter and area:",
                "template": "Perimeter = {0}    |    Area = {1}",
                "blanks": [["36"], ["81"]],
                "placeholders": ["P", "A"],
                "explanation": "P = 4 * 9 = 36; A = 9^2 = 81."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Rectangle Dimensions",
                "course": {
                    "title": "Rectangle Perimeter & Area",
                    "theory": "For width w and height h: Perimeter P = 2(w + h) and Area A = w * h.",
                    "widget": "formula_card",
                    "example": "Opposite sides of a rectangle are parallel and equal."
                },
                "shape": "rectangle",
                "labels": ["w = 8", "h = 5", "A = ?"],
                "text": "Rectangle with width 8 and height 5. Compute perimeter and area:",
                "template": "Perimeter = {0}    |    Area = {1}",
                "blanks": [["26"], ["40"]],
                "placeholders": ["P", "A"],
                "explanation": "P = 2*(8 + 5) = 26; A = 8 * 5 = 40."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Regular Hexagon Sides",
                "course": {
                    "title": "Regular Polygons",
                    "theory": "A regular n-gon has n equal sides of length s and perimeter P = n * s (hexa = 6).",
                    "widget": "formula_card",
                    "example": "Regular = equilateral (equal sides) + equiangular (equal angles)."
                },
                "shape": "hexagon",
                "labels": ["n = ?", "s = 4", "P = ?"],
                "text": "A regular hexagon has side length 4. State its side count and perimeter:",
                "template": "Sides = {0}    |    Perimeter = {1}",
                "blanks": [["6"], ["24"]],
                "placeholders": ["n", "P"],
                "explanation": "Hexagon has 6 sides; 6 * 4 = 24."
            },
        ],
        "Intermediate": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Polygon Interior Angles",
                "course": {
                    "title": "Interior Angle Sum Theorem",
                    "theory": "Triangulating an n-gon from one vertex yields (n - 2) triangles, so interior angles sum to (n - 2) * 180 deg.",
                    "widget": "formula_card",
                    "example": "Each angle of a regular n-gon = (n - 2) * 180 / n"
                },
                "shape": "hexagon",
                "labels": ["n = 6", "Sum = ?", "Each = ?"],
                "text": "For a regular hexagon (n = 6), find the interior angle sum and each angle:",
                "template": "Sum = {0} deg    |    Each = {1} deg",
                "blanks": [["720"], ["120"]],
                "placeholders": ["sum", "each"],
                "explanation": "(6 - 2) * 180 = 720 deg; divide by 6 for 120 deg."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Trapezoid Area",
                "course": {
                    "title": "Trapezoid Area Formula",
                    "theory": "A trapezoid with parallel bases b1, b2 and height h has Area = ((b1 + b2) / 2) * h.",
                    "widget": "formula_card",
                    "example": "Midsegment length m = (b1 + b2) / 2, so Area = m * h."
                },
                "shape": "trapezoid",
                "labels": ["b1 = 6", "b2 = 10", "h = 5"],
                "text": "Trapezoid with parallel sides 6 and 10, height 5. Find midsegment and area:",
                "template": "Midsegment = {0}    |    Area = {1}",
                "blanks": [["8"], ["40"]],
                "placeholders": ["mid", "area"],
                "explanation": "Average base = (6 + 10)/2 = 8; Area = 8 * 5 = 40."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Exterior Angle Invariant",
                "course": {
                    "title": "Exterior Angle Sum",
                    "theory": "For ANY convex n-gon, the sum of exterior angles (one per vertex) is always 360 deg.",
                    "widget": "formula_card",
                    "example": "Regular n-gon exterior angle = 360 / n"
                },
                "shape": "hexagon",
                "labels": ["Ext Sum = ?", "Regular Ext = ?"],
                "text": "For a regular hexagon, give the total exterior angle sum and one exterior angle:",
                "template": "Total = {0} deg    |    One ext = {1} deg",
                "blanks": [["360"], ["60"]],
                "placeholders": ["360", "ext"],
                "explanation": "Total is always 360 deg; 360 / 6 = 60 deg."
            },
        ],
        "Advanced": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Cube Volume & Surface",
                "course": {
                    "title": "3D Cube Scaling",
                    "theory": "A cube of edge s has Volume V = s^3 and 6 square faces, giving Surface Area SA = 6 * s^2.",
                    "widget": "formula_card",
                    "example": "Extract s = cbrt(V) before computing SA."
                },
                "shape": "cube",
                "labels": ["V = 64", "s = ?", "SA = ?"],
                "text": "A cube has volume V = 64. Find its edge length s and total surface area:",
                "template": "Edge s = {0}    |    Surface Area = {1}",
                "blanks": [["4"], ["96"]],
                "placeholders": ["s", "SA"],
                "explanation": "4^3 = 64, and 6 * 4^2 = 96."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Sphere Radius from Area",
                "course": {
                    "title": "Sphere Surface & Volume",
                    "theory": "Sphere of radius r: Surface Area = 4 * pi * r^2, Volume = (4/3) * pi * r^3.",
                    "widget": "formula_card",
                    "example": "Notice dV/dr = 4 * pi * r^2 = Surface Area."
                },
                "shape": "circle",
                "labels": ["SA = 100*pi", "r = ?", "V = ?"],
                "text": "A sphere has surface area 100*pi. Find r and the numerator of V = (___)*pi / 3:",
                "template": "r = {0}    |    V = {1}*pi / 3",
                "blanks": [["5"], ["500"]],
                "placeholders": ["r", "num"],
                "explanation": "4*r^2 = 100 => r = 5; 4 * 5^3 = 500."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Regular Hexagon Area",
                "course": {
                    "title": "Decomposing a Regular Hexagon",
                    "theory": "A regular hexagon of side s splits into 6 congruent equilateral triangles, each of area (sqrt(3)/4) * s^2.",
                    "widget": "formula_card",
                    "example": "Area_hex = (3 * sqrt(3) / 2) * s^2"
                },
                "shape": "hexagon",
                "labels": ["s = 6", "Area = ? * sqrt(3)"],
                "text": "A regular hexagon has side s = 6. Complete its exact area:",
                "template": "Area = {0} * sqrt(3)",
                "blanks": [["54"]],
                "placeholders": ["coeff"],
                "explanation": "6 * (36 / 4) = 54."
            },
        ],
    },

    "triangles": {
        "Beginner": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Right Triangle (3-4-5)",
                "course": {
                    "title": "Pythagorean Theorem",
                    "theory": "In any right triangle with legs a, b and hypotenuse c opposite the 90 deg angle: a^2 + b^2 = c^2.",
                    "widget": "formula_card",
                    "example": "Hypotenuse c is always the longest side."
                },
                "shape": "right_triangle",
                "labels": ["a = 3", "b = 4", "c = ?"],
                "text": "Right triangle with legs a = 3 and b = 4. Compute c^2 and hypotenuse c:",
                "template": "c^2 = {0}    =>    c = {1}",
                "blanks": [["25"], ["5"]],
                "placeholders": ["c^2", "c"],
                "explanation": "3^2 + 4^2 = 9 + 16 = 25, so c = 5."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Right Triangle (5-12-13)",
                "course": {
                    "title": "Primitive Pythagorean Triples",
                    "theory": "Integer solutions to a^2 + b^2 = c^2 include (3, 4, 5), (5, 12, 13), (8, 15, 17), and (7, 24, 25).",
                    "widget": "formula_card",
                    "example": "Any positive multiple (ka, kb, kc) is also a right triangle."
                },
                "shape": "right_triangle",
                "labels": ["a = 5", "b = 12", "c = ?"],
                "text": "Right triangle with legs 5 and 12. Find the hypotenuse c:",
                "template": "c = sqrt(25 + 144) = {0}",
                "blanks": [["13"]],
                "placeholders": ["c"],
                "explanation": "sqrt(169) = 13."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Triangle Angle Sum",
                "course": {
                    "title": "Triangle Angle Sum",
                    "theory": "In Euclidean geometry, the three interior angles alpha + beta + gamma = 180 deg.",
                    "widget": "formula_card",
                    "example": "In a right triangle, the two acute angles sum to 90 deg."
                },
                "shape": "triangle",
                "labels": ["50 deg", "60 deg", "x = ?"],
                "text": "Two angles of a triangle are 50 deg and 60 deg. Find the third angle:",
                "template": "x = 180 - (50 + 60) = {0} deg",
                "blanks": [["70"]],
                "placeholders": ["x"],
                "explanation": "180 - 110 = 70 deg."
            },
        ],
        "Intermediate": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Base-Height Area",
                "course": {
                    "title": "Triangle Area Formula",
                    "theory": "Area = (1/2) * base * height, where height h is measured perpendicular to the chosen base.",
                    "widget": "formula_card",
                    "example": "A triangle is half of a parallelogram with the same base and height."
                },
                "shape": "triangle",
                "labels": ["b = 10", "h = 6", "Area = ?"],
                "text": "Triangle with base 10 and perpendicular height 6. Compute its area:",
                "template": "Area = 0.5 * 10 * 6 = {0}",
                "blanks": [["30"]],
                "placeholders": ["Area"],
                "explanation": "Half of 60 is 30."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - 30-60-90 Triangle Ratios",
                "course": {
                    "title": "Special 30-60-90 Right Triangle",
                    "theory": "Splitting an equilateral triangle in half produces angles 30-60-90 with side ratios 1 : sqrt(3) : 2.",
                    "widget": "formula_card",
                    "example": "Hypotenuse = 2 * (short leg); Long leg = sqrt(3) * (short leg)."
                },
                "shape": "right_triangle",
                "labels": ["short = 5", "long = 5*sqrt(3)", "hyp = ?"],
                "text": "In a 30-60-90 triangle with short leg 5, find the hypotenuse:",
                "template": "Hypotenuse = {0}",
                "blanks": [["10"]],
                "placeholders": ["hyp"],
                "explanation": "Hypotenuse is double the leg opposite 30 deg."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Equilateral Triangle Area",
                "course": {
                    "title": "Equilateral Triangle Area",
                    "theory": "For an equilateral triangle of side s: altitude h = (sqrt(3)/2)*s and Area = (sqrt(3)/4)*s^2.",
                    "widget": "formula_card",
                    "example": "All three interior angles equal 60 deg."
                },
                "shape": "triangle",
                "labels": ["s = 6", "s = 6", "s = 6"],
                "text": "Equilateral triangle with side s = 6. Complete its exact area:",
                "template": "Area = {0} * sqrt(3)",
                "blanks": [["9"]],
                "placeholders": ["coeff"],
                "explanation": "6^2 / 4 = 36 / 4 = 9."
            },
        ],
        "Advanced": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Law of Cosines",
                "course": {
                    "title": "Law of Cosines",
                    "theory": "Generalizing Pythagoras to any triangle: c^2 = a^2 + b^2 - 2ab * cos(C).",
                    "widget": "formula_card",
                    "example": "When C = 90 deg, cos(90) = 0 and the formula reduces to a^2 + b^2 = c^2."
                },
                "shape": "triangle",
                "labels": ["a = 3", "b = 4", "C = 60 deg"],
                "text": "Sides a = 3, b = 4 include angle C = 60 deg (cos 60 = 0.5). Compute c^2:",
                "template": "c^2 = 9 + 16 - 2(3)(4)(0.5) = {0}",
                "blanks": [["13"]],
                "placeholders": ["c^2"],
                "explanation": "25 - 12 = 13."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Heron's Formula",
                "course": {
                    "title": "Heron's Semiperimeter Formula",
                    "theory": "Let s = (a + b + c) / 2. Then Area = sqrt(s * (s - a) * (s - b) * (s - c)).",
                    "widget": "formula_card",
                    "example": "Computes area purely from the three side lengths."
                },
                "shape": "triangle",
                "labels": ["a = 5", "b = 7", "c = 8"],
                "text": "Triangle with sides 5, 7, 8. Find semiperimeter s and Area = ___ * sqrt(3):",
                "template": "s = {0}    |    Area = {1} * sqrt(3)",
                "blanks": [["10"], ["10"]],
                "placeholders": ["s", "coeff"],
                "explanation": "s = (5+7+8)/2 = 10; sqrt(10*5*3*2) = sqrt(300) = 10*sqrt(3)."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Finding a Leg from Hypotenuse",
                "course": {
                    "title": "Inverse Pythagorean Step",
                    "theory": "When hypotenuse c and one leg a are known: b = sqrt(c^2 - a^2) = sqrt((c - a)(c + a)).",
                    "widget": "formula_card",
                    "example": "Difference of squares speeds up c^2 - a^2."
                },
                "shape": "right_triangle",
                "labels": ["a = 8", "b = ?", "c = 17"],
                "text": "Right triangle with leg a = 8 and hypotenuse c = 17. Find leg b:",
                "template": "b = sqrt(17^2 - 8^2) = {0}",
                "blanks": [["15"]],
                "placeholders": ["b"],
                "explanation": "(17 - 8)(17 + 8) = 9 * 25 = 225 => sqrt(225) = 15."
            },
        ],
    },

    "circles": {
        "Beginner": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Radius, Diameter & Exact C",
                "course": {
                    "title": "Circle Core Definitions",
                    "theory": "Diameter d = 2r passes through the center; Circumference C = pi * d = 2 * pi * r.",
                    "widget": "formula_card",
                    "example": "pi is the universal ratio C / d for every circle."
                },
                "shape": "circle",
                "labels": ["d = 18", "r = ?", "C = ?*pi"],
                "text": "A circle has diameter d = 18. Fill its radius r and exact circumference:",
                "template": "r = {0}    |    C = {1} * pi",
                "blanks": [["9"], ["18"]],
                "placeholders": ["r", "coeff"],
                "explanation": "r = 18 / 2 = 9; C = 18 * pi."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Exact Circle Area",
                "course": {
                    "title": "Circle Area Formula",
                    "theory": "The area enclosed by a circle of radius r is A = pi * r^2.",
                    "widget": "formula_card",
                    "example": "Always square the radius r before multiplying by pi."
                },
                "shape": "circle",
                "labels": ["r = 7", "A = ?*pi"],
                "text": "Circle with radius r = 7. Give its exact circumference and area:",
                "template": "C = {0}*pi    |    A = {1}*pi",
                "blanks": [["14"], ["49"]],
                "placeholders": ["2r", "r^2"],
                "explanation": "2*r = 14, and r^2 = 49."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Sector Fraction",
                "course": {
                    "title": "Central Angles & Fractions",
                    "theory": "A full circle measures 360 deg. A central angle theta represents fraction theta / 360 of the circle.",
                    "widget": "formula_card",
                    "example": "Sector Area = (theta / 360) * pi * r^2"
                },
                "shape": "circle",
                "labels": ["90 deg", "180 deg"],
                "text": "Express 90 deg and 180 deg as unit fractions of a full 360 deg circle:",
                "template": "90 deg = 1/{0}    |    180 deg = 1/{1}",
                "blanks": [["4"], ["2"]],
                "placeholders": ["d1", "d2"],
                "explanation": "360 / 90 = 4; 360 / 180 = 2."
            },
        ],
        "Intermediate": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Inscribed Angle Theorem",
                "course": {
                    "title": "Inscribed Angle & Thales' Theorem",
                    "theory": "An inscribed angle equals HALF of its intercepted central angle. When subtending a diameter (180 deg), it is 90 deg.",
                    "widget": "formula_card",
                    "example": "Inscribed angle = (1/2) * Central angle"
                },
                "shape": "circle",
                "labels": ["Central = 180 deg", "Inscribed = ?"],
                "text": "If a central angle intercepts an arc of 110 deg, find the inscribed angle (and for 180 deg):",
                "template": "For 110 deg -> {0} deg    |    For 180 deg -> {1} deg",
                "blanks": [["55"], ["90"]],
                "placeholders": ["a1", "a2"],
                "explanation": "Take half of 110 deg and half of 180 deg."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Working Backwards from Area",
                "course": {
                    "title": "Inverting Area to Radius",
                    "theory": "Given Area A = k * pi, solve r^2 = k => r = sqrt(k), then compute C = 2 * pi * r.",
                    "widget": "formula_card",
                    "example": "A -> r -> C connects quadratic and linear circle measures."
                },
                "shape": "circle",
                "labels": ["A = 16*pi", "r = ?", "C = ?*pi"],
                "text": "A circle has area 16*pi. Find its radius r and circumference C:",
                "template": "r = {0}    |    C = {1}*pi",
                "blanks": [["4"], ["8"]],
                "placeholders": ["r", "coeff"],
                "explanation": "r^2 = 16 => r = 4; C = 2 * 4 * pi."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Sector Area",
                "course": {
                    "title": "Sector Area Calculation",
                    "theory": "Multiply the fraction (theta / 360) by the full circle area pi * r^2.",
                    "widget": "formula_card",
                    "example": "A quarter-circle (90 deg) has area (1/4) * pi * r^2."
                },
                "shape": "circle",
                "labels": ["r = 6", "theta = 90 deg"],
                "text": "Find the area of a 90 deg sector in a circle of radius r = 6:",
                "template": "Sector Area = {0} * pi",
                "blanks": [["9"]],
                "placeholders": ["coeff"],
                "explanation": "(1/4) * pi * 6^2 = 36/4 * pi = 9*pi."
            },
        ],
        "Advanced": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Tangent-Radius Right Triangle",
                "course": {
                    "title": "Tangent Perpendicularity",
                    "theory": "A tangent line to a circle is perpendicular (90 deg) to the radius drawn to the point of tangency.",
                    "widget": "formula_card",
                    "example": "Center O, tangency point A, external point P form right triangle OAP."
                },
                "shape": "right_triangle",
                "labels": ["OA = 6", "PA = 8", "PO = ?"],
                "text": "Tangent PA = 8 touches a circle of radius OA = 6 at A. Find distance PO:",
                "template": "PO = sqrt(6^2 + 8^2) = {0}",
                "blanks": [["10"]],
                "placeholders": ["PO"],
                "explanation": "Right angle at A gives 6^2 + 8^2 = 100 => PO = 10."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Arc Length in Radians",
                "course": {
                    "title": "Radian Arc Length",
                    "theory": "With central angle theta measured in radians (180 deg = pi rad), arc length L = r * theta.",
                    "widget": "formula_card",
                    "example": "60 deg = pi / 3 rad; 45 deg = pi / 4 rad."
                },
                "shape": "circle",
                "labels": ["r = 6", "theta = 60 deg = pi/3"],
                "text": "Arc length for central angle 60 deg (pi/3 rad) in a circle of radius 6:",
                "template": "L = 6 * (pi / 3) = {0} * pi",
                "blanks": [["2"]],
                "placeholders": ["coeff"],
                "explanation": "6 / 3 = 2."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Annulus (Ring) Area",
                "course": {
                    "title": "Concentric Ring Area",
                    "theory": "The area between two concentric circles of radii R > r is pi * (R^2 - r^2).",
                    "widget": "formula_card",
                    "example": "Factor R^2 - r^2 = (R - r)(R + r) for fast arithmetic."
                },
                "shape": "circle",
                "labels": ["R = 5", "r = 3", "Ring = ?*pi"],
                "text": "Find the area of the ring between circles of radii R = 5 and r = 3:",
                "template": "Area = pi * (5^2 - 3^2) = {0} * pi",
                "blanks": [["16"]],
                "placeholders": ["coeff"],
                "explanation": "25 - 9 = 16."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  3. LOGIC
    # ══════════════════════════════════════════════════════════════

    "boolean": {
        "Beginner": [
            {
                "type": "truth_table",
                "step": "Step 1/3 - Conjunction (AND) Truth Table",
                "course": {
                    "title": "Logical Conjunction (AND / ∧)",
                    "theory": "P AND Q outputs 1 (True) if and only if BOTH P = 1 and Q = 1.",
                    "widget": "gate_sim",
                    "example": "Toggle inputs in Course Note to inspect gate behavior."
                },
                "headers": ["P", "Q", "P AND Q"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["0", "0", "0", "1"],
                "text": "Click the output column (0/1) to complete the AND truth table:",
                "explanation": "Only the bottom row (1, 1) outputs 1."
            },
            {
                "type": "truth_table",
                "step": "Step 2/3 - Disjunction (OR) Truth Table",
                "course": {
                    "title": "Inclusive Disjunction (OR / ∨)",
                    "theory": "P OR Q outputs 1 (True) whenever AT LEAST ONE of P or Q is 1.",
                    "widget": "gate_sim",
                    "example": "Inclusive OR is also 1 when both inputs are 1."
                },
                "headers": ["P", "Q", "P OR Q"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["0", "1", "1", "1"],
                "text": "Click the output column (0/1) to complete the OR truth table:",
                "explanation": "Only (0, 0) outputs 0; all other rows have at least one 1."
            },
            {
                "type": "truth_table",
                "step": "Step 3/3 - Exclusive OR (XOR) Truth Table",
                "course": {
                    "title": "Exclusive OR (XOR / ⊕)",
                    "theory": "P XOR Q outputs 1 when P and Q are DIFFERENT, and 0 when they are IDENTICAL.",
                    "widget": "gate_sim",
                    "example": "XOR acts as modulo-2 addition: (P + Q) mod 2."
                },
                "headers": ["P", "Q", "P XOR Q"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["0", "1", "1", "0"],
                "text": "Click the output column (0/1) to complete the XOR truth table:",
                "explanation": "Rows with mismatched inputs (0,1) and (1,0) output 1."
            },
        ],
        "Intermediate": [
            {
                "type": "truth_table",
                "step": "Step 1/3 - Material Implication (P -> Q)",
                "course": {
                    "title": "Material Implication (P -> Q)",
                    "theory": "P -> Q is equivalent to (NOT P) OR Q: it is 0 ONLY when premise P = 1 and conclusion Q = 0.",
                    "widget": "gate_sim",
                    "example": "A false premise (P = 0) vacuously satisfies P -> Q."
                },
                "headers": ["P", "Q", "P -> Q"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["1", "1", "0", "1"],
                "text": "Complete the truth table for Material Implication  P -> Q:",
                "explanation": "Only row (1, 0) breaks the promise and yields 0."
            },
            {
                "type": "truth_table",
                "step": "Step 2/3 - Universal NAND Gate",
                "course": {
                    "title": "NAND Gate (NOT-AND)",
                    "theory": "NAND(P, Q) = NOT(P AND Q): it outputs 0 only when both inputs are 1.",
                    "widget": "gate_sim",
                    "example": "Every Boolean circuit can be built purely from NAND gates."
                },
                "headers": ["P", "Q", "NAND(P,Q)"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["1", "1", "1", "0"],
                "text": "Flip the outputs of AND to complete the NAND truth table:",
                "explanation": "Invert each output of P AND Q."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - De Morgan's Laws",
                "course": {
                    "title": "De Morgan's Duality",
                    "theory": "Negating a conjunction turns it into a disjunction of negations, and vice versa.",
                    "widget": "gate_sim",
                    "example": "NOT(P AND Q) = (NOT P) OR (NOT Q)"
                },
                "text": "Complete De Morgan's operator flips (write AND or OR):",
                "template": "NOT(P AND Q) = NOT P {0} NOT Q   |   NOT(P OR Q) = NOT P {1} NOT Q",
                "blanks": [["OR", "or"], ["AND", "and"]],
                "placeholders": ["op1", "op2"],
                "explanation": "Distributing NOT flips AND into OR, and OR into AND."
            },
        ],
        "Advanced": [
            {
                "type": "truth_table",
                "step": "Step 1/3 - Biconditional (P <-> Q)",
                "course": {
                    "title": "Logical Equivalence (P <-> Q)",
                    "theory": "P <-> Q (if and only if) outputs 1 when P and Q share the EXACT same truth value (NOT(P XOR Q)).",
                    "widget": "gate_sim",
                    "example": "P <-> Q  <=>  (P -> Q) AND (Q -> P)"
                },
                "headers": ["P", "Q", "P <-> Q"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["1", "0", "0", "1"],
                "text": "Complete the Biconditional (XNOR) truth table  P <-> Q:",
                "explanation": "True (1) when both inputs match: (0,0) and (1,1)."
            },
            {
                "type": "truth_table",
                "step": "Step 2/3 - Compound Formula (P AND Q) OR (NOT P)",
                "course": {
                    "title": "Boolean Absorption & Simplification",
                    "theory": "By distributivity: (P AND Q) OR (NOT P) = (P OR NOT P) AND (Q OR NOT P) = 1 AND (NOT P OR Q) = P -> Q.",
                    "widget": "gate_sim",
                    "example": "Compare the resulting column with P -> Q."
                },
                "headers": ["P", "Q", "(P∧Q) ∨ ¬P"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["1", "1", "0", "1"],
                "text": "Evaluate  (P AND Q) OR (NOT P)  for all 4 input combinations:",
                "explanation": "When P = 0, NOT P = 1 makes the OR true; when P = 1, Q must be 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Truth Table Counting",
                "course": {
                    "title": "Boolean Function Cardinality",
                    "theory": "With n Boolean variables there are 2^n input rows, and 2^(2^n) distinct truth tables.",
                    "widget": "gate_sim",
                    "example": "Each row independently chooses 0 or 1."
                },
                "text": "For 3 Boolean variables (P, Q, R), how many rows exist and how many have all 1s?",
                "template": "Total rows = {0}    |    Rows with P∧Q∧R = 1: {1}",
                "blanks": [["8"], ["1"]],
                "placeholders": ["2^3", "rows"],
                "explanation": "2^3 = 8 rows; only (1, 1, 1) makes P AND Q AND R true."
            },
        ],
    },

    "proofs": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Contrapositive vs Converse",
                "course": {
                    "title": "Related Conditionals",
                    "theory": "For P -> Q: Converse is Q -> P; Inverse is ~P -> ~Q; Contrapositive is ~Q -> ~P (logically equivalent to P -> Q).",
                    "widget": "formula_card",
                    "example": "(P -> Q)  <=>  (NOT Q -> NOT P)"
                },
                "text": "Complete the Contrapositive and Converse of  P -> Q:",
                "template": "Contrapositive: NOT {0} -> NOT {1}",
                "blanks": [["Q", "q"], ["P", "p"]],
                "placeholders": ["1st", "2nd"],
                "explanation": "Swap P and Q AND negate both: NOT Q -> NOT P."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Quantifier Negation",
                "course": {
                    "title": "Negating Universal & Existential Quantifiers",
                    "theory": "NOT(forall x, P(x)) <=> exists x, NOT P(x). A single counterexample refutes a universal claim.",
                    "widget": "formula_card",
                    "example": "Negation swaps 'All' <-> 'Some ... not'."
                },
                "text": "Complete the logical negation of 'For all x, P(x) holds':",
                "template": "There exists x such that {0} P(x)",
                "blanks": [["NOT", "not", "~"]],
                "placeholders": ["op"],
                "explanation": "Use NOT to negate the predicate P(x)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Direct Parity Proof",
                "course": {
                    "title": "Direct Proof with Definitions",
                    "theory": "An integer n is even iff n = 2k for some integer k; odd iff n = 2k + 1.",
                    "widget": "formula_card",
                    "example": "Sum of two odd numbers: (2a+1) + (2b+1) = 2(a+b+1) (even)."
                },
                "text": "If n = 2k + 1 (odd), expand n^2 - 1 to prove it is divisible by 4:",
                "template": "(2k + 1)^2 - 1 = {0}k^2 + {1}k",
                "blanks": [["4"], ["4"]],
                "placeholders": ["a", "b"],
                "explanation": "(4k^2 + 4k + 1) - 1 = 4k^2 + 4k = 4k(k + 1)."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Mathematical Induction Structure",
                "course": {
                    "title": "Principle of Mathematical Induction",
                    "theory": "To prove P(n) for all n >= 1: (1) Base case P(1) holds; (2) Inductive step: assuming P(k), prove P(k + 1).",
                    "widget": "formula_card",
                    "example": "Like falling dominoes: first tile falls, and tile k knocks down k+1."
                },
                "text": "Complete the two required steps of induction starting at n = 1:",
                "template": "Base case: n = {0}    |    Inductive step: P(k) => P(k + {1})",
                "blanks": [["1"], ["1"]],
                "placeholders": ["base", "step"],
                "explanation": "Verify n = 1, then advance from k to k + 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Gauss Sum Formula",
                "course": {
                    "title": "Closed-Form Arithmetic Series",
                    "theory": "1 + 2 + ... + n = n(n + 1) / 2, provable directly by pairing (1 + n) + (2 + n - 1) + ... or by induction.",
                    "widget": "formula_card",
                    "example": "Sum of first n integers grows quadratically: ~ n^2 / 2."
                },
                "text": "Evaluate the sum 1 + 2 + ... + n for n = 10 and n = 100:",
                "template": "n = 10 -> {0}    |    n = 100 -> {1}",
                "blanks": [["55"], ["5050"]],
                "placeholders": ["S10", "S100"],
                "explanation": "10*11/2 = 55; 100*101/2 = 5050."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Proof by Contradiction",
                "course": {
                    "title": "Reductio ad Absurdum",
                    "theory": "To prove P -> Q by contradiction, assume P AND (NOT Q) are both true, then derive a logical impossibility (R AND NOT R).",
                    "widget": "formula_card",
                    "example": "Because P -> Q is false only when P is true and Q is false."
                },
                "text": "To prove 'If x^2 is even, then x is even' by contradiction, assume x^2 is even and x is ___:",
                "template": "Assume x is {0}   =>   x = 2k + 1",
                "blanks": [["odd", "not even"]],
                "placeholders": ["parity"],
                "explanation": "Negating 'x is even' assumes x is odd."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Pigeonhole Principle",
                "course": {
                    "title": "Generalized Pigeonhole Principle",
                    "theory": "If N objects are placed into k boxes, at least one box contains at least ceil(N / k) objects.",
                    "widget": "formula_card",
                    "example": "Worst-case uniform distribution puts floor((N-1)/k) in every box."
                },
                "text": "13 socks in 3 colours guarantees at least ___ matching socks (and for 25 socks in 4 colours):",
                "template": "13 in 3 -> {0}    |    25 in 4 -> {1}",
                "blanks": [["5"], ["7"]],
                "placeholders": ["min1", "min2"],
                "explanation": "ceil(13/3) = 5; ceil(25/4) = 7."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Irrationality of sqrt(2)",
                "course": {
                    "title": "Infinite Descent / Parity Contradiction",
                    "theory": "Assuming sqrt(2) = p/q in lowest terms gives p^2 = 2q^2, forcing 2 | p and subsequently 2 | q.",
                    "widget": "formula_card",
                    "example": "Both p and q even contradicts gcd(p, q) = 1."
                },
                "text": "In sqrt(2) = p/q, substituting p = 2k into p^2 = 2q^2 gives q^2 = ___ * k^2:",
                "template": "4k^2 = 2q^2   =>   q^2 = {0} * k^2",
                "blanks": [["2"]],
                "placeholders": ["coeff"],
                "explanation": "Divide both sides of 4k^2 = 2q^2 by 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Divisibility by 3 Invariant",
                "course": {
                    "title": "Product of Consecutive Integers",
                    "theory": "Among any k consecutive integers, exactly one is divisible by k.",
                    "widget": "formula_card",
                    "example": "n(n+1) is always divisible by 2; n(n+1)(n+2) by 6."
                },
                "text": "For any integer n >= 1, n(n + 1)(n + 2) is always divisible by ___ (largest guaranteed divisor):",
                "template": "Always divisible by {0}",
                "blanks": [["6"]],
                "placeholders": ["div"],
                "explanation": "Divisible by both 2 and 3, hence by 6."
            },
        ],
    },

    "fallacies": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Modus Ponens (Valid)",
                "course": {
                    "title": "Modus Ponens (Law of Detachment)",
                    "theory": "Valid deductive rule: from P -> Q and P, we necessarily conclude Q.",
                    "widget": "gate_sim",
                    "example": "Premise 1: P -> Q   |   Premise 2: P   =>   Conclusion: Q"
                },
                "text": "Apply Modus Ponens: given 'If P then Q' and 'P is True', deduce Q:",
                "template": "P -> Q,  P   |-   {0}",
                "blanks": [["Q", "q"]],
                "placeholders": ["conc"],
                "explanation": "Affirming the antecedent P validly yields Q."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Modus Tollens (Valid)",
                "course": {
                    "title": "Modus Tollens (Denying the Consequent)",
                    "theory": "Valid deductive rule: from P -> Q and NOT Q, we necessarily conclude NOT P.",
                    "widget": "gate_sim",
                    "example": "Equivalent to Modus Ponens on the contrapositive ~Q -> ~P."
                },
                "text": "Apply Modus Tollens: given 'P -> Q' and 'NOT Q', deduce the conclusion:",
                "template": "P -> Q,  NOT Q   |-   NOT {0}",
                "blanks": [["P", "p"]],
                "placeholders": ["var"],
                "explanation": "If P were true, Q would follow; since Q is false, P is false."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Disjunctive Syllogism",
                "course": {
                    "title": "Disjunctive Syllogism",
                    "theory": "Valid deductive rule: from (P OR Q) and (NOT P), at least one disjunct must hold, so Q follows.",
                    "widget": "gate_sim",
                    "example": "Eliminating one option in an OR forces the other."
                },
                "text": "Given 'P OR Q' is True and 'P is False', deduce the remaining variable:",
                "template": "P OR Q,  NOT P   |-   {0}",
                "blanks": [["Q", "q"]],
                "placeholders": ["conc"],
                "explanation": "Since P is ruled out, Q must be True."
            },
        ],
        "Intermediate": [
            {
                "type": "truth_table",
                "step": "Step 1/3 - Spotting Affirming the Consequent",
                "course": {
                    "title": "Fallacy of Affirming the Consequent",
                    "theory": "Knowing P -> Q and Q does NOT guarantee P, because P = 0 and Q = 1 still makes P -> Q true.",
                    "widget": "gate_sim",
                    "example": "Counterexample row: P = 0, Q = 1."
                },
                "headers": ["P", "Q", "P->Q valid?"],
                "rows": [
                    ["0", "1", None],
                    ["1", "1", None],
                ],
                "answers": ["1", "1"],
                "text": "Show why 'P -> Q and Q' fails to prove P: set P -> Q truth value (0/1) in both rows:",
                "explanation": "Both (0, 1) and (1, 1) satisfy P -> Q, so P is undetermined."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Hypothetical Syllogism",
                "course": {
                    "title": "Chain Rule (Transitivity of ->)",
                    "theory": "From P -> Q and Q -> R, we validly chain the implications to conclude P -> R.",
                    "widget": "gate_sim",
                    "example": "Transitivity links intermediate steps in multi-step proofs."
                },
                "text": "Chain the two implications:   P -> Q   and   Q -> R",
                "template": "Conclusion:  {0} -> {1}",
                "blanks": [["P", "p"], ["R", "r"]],
                "placeholders": ["1st", "2nd"],
                "explanation": "P leads to Q, which leads to R, so P -> R."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - False Dilemma Counter",
                "course": {
                    "title": "False Dilemma (Bifurcation)",
                    "theory": "A false dilemma presents 'P OR Q' as exhaustive when a third alternative R exists (e.g., x > 0 vs x < 0 omits x = 0).",
                    "widget": "gate_sim",
                    "example": "Trichotomy of real numbers: x < 0, x = 0, or x > 0."
                },
                "text": "Claim: 'Every real number x is either positive (x > 0) or negative (x < 0).' Give the omitted counterexample:",
                "template": "Counterexample:  x = {0}",
                "blanks": [["0"]],
                "placeholders": ["x"],
                "explanation": "Zero is neither positive nor negative."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Categorical Syllogism",
                "course": {
                    "title": "Set Inclusion Syllogisms",
                    "theory": "If A is a subset of B (All A are B) and B is disjoint from C (No B are C), then A and C are disjoint.",
                    "widget": "formula_card",
                    "example": "A ⊆ B  and  B ∩ C = ∅   =>   A ∩ C = ∅"
                },
                "text": "All A are B, and No B are C. How many elements belong to both A and C?",
                "template": "|A intersect C| = {0}",
                "blanks": [["0"]],
                "placeholders": ["cnt"],
                "explanation": "A sits entirely inside B, which has 0 overlap with C."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Minimal Counterexample",
                "course": {
                    "title": "Disproving Generalizations",
                    "theory": "Euler's prime-generating polynomial n^2 + n + 41 produces primes for n = 0..39, but fails at n = 40 and n = 41.",
                    "widget": "formula_card",
                    "example": "40 examples never prove 'forall n', 1 counterexample disproves it."
                },
                "text": "For P(n) = n^2 + n + 41, plug in n = 41 to see its obvious composite factor:",
                "template": "P(41) = 41 * {0}",
                "blanks": [["43"]],
                "placeholders": ["fac"],
                "explanation": "41^2 + 41 + 41 = 41 * (41 + 1 + 1) = 41 * 43."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Knight & Knave Deduction",
                "course": {
                    "title": "Self-Referential Consistency",
                    "theory": "Knights always tell the truth (statement = 1); Knaves always lie (statement = 0). No inhabitant can say 'I am a Knave'.",
                    "widget": "gate_sim",
                    "example": "If A says 'We are both Knaves', A cannot be a Knight."
                },
                "text": "A says: 'Both B and I are Knaves.' Is A a Knight (1) or Knave (0), and what is B (1 or 0)?",
                "template": "A = {0} (Knave)    |    B = {1} (Knight)",
                "blanks": [["0"], ["1"]],
                "placeholders": ["A", "B"],
                "explanation": "A must be lying (0), so 'both are Knaves' is false, forcing B to be a Knight (1)."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  4. PROBABILITY
    # ══════════════════════════════════════════════════════════════

    "basic_prob": {
        "Beginner": [
            {
                "type": "prob_grid",
                "step": "Step 1/3 - Die Roll Sample Space",
                "course": {
                    "title": "Laplace's Equiprobable Formula",
                    "theory": "When all N outcomes are equally likely, P(E) = |E| / N (favorable outcomes divided by total outcomes).",
                    "widget": "formula_card",
                    "example": "Always simplify fractions to lowest terms."
                },
                "outcomes": ["1", "2", "3", "4", "5", "6"],
                "favorable": [4, 5],
                "text": "Click all die outcomes > 4, then write the reduced probability P(die > 4):",
                "template": "P(die > 4) = {0}",
                "blanks": [["1/3", "2/6"]],
                "placeholders": ["prob"],
                "explanation": "Select 5 and 6 (2 out of 6 outcomes = 1/3)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Complement Rule",
                "course": {
                    "title": "Probability of a Complement",
                    "theory": "Since an event E either occurs or does not occur: P(E) + P(not E) = 1, so P(not E) = 1 - P(E).",
                    "widget": "formula_card",
                    "example": "Often faster to compute 1 - P(none) than summing cases."
                },
                "text": "If P(rain) = 0.35, compute P(no rain):",
                "template": "P(no rain) = 1 - 0.35 = {0}",
                "blanks": [["0.65", ".65"]],
                "placeholders": ["prob"],
                "explanation": "Subtract 0.35 from 1.00."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Prize Wheel Ratio",
                "course": {
                    "title": "Part-to-Whole Ratio",
                    "theory": "Never divide favorable outcomes by unfavorable outcomes; the denominator is ALWAYS favorable + unfavorable.",
                    "widget": "formula_card",
                    "example": "P(A) = n_A / (n_A + n_B)"
                },
                "text": "A wheel has 5 green and 15 yellow sections. Find total sections and P(green):",
                "template": "Total = {0}    |    P(green) = {1}",
                "blanks": [["20"], ["1/4", "0.25", "5/20"]],
                "placeholders": ["tot", "prob"],
                "explanation": "5 + 15 = 20 total; 5 / 20 = 1/4."
            },
        ],
        "Intermediate": [
            {
                "type": "prob_grid",
                "step": "Step 1/3 - Two Fair Coins Sample Space",
                "course": {
                    "title": "Product Sample Spaces",
                    "theory": "Flipping two fair coins yields 2 * 2 = 4 equally likely ordered pairs: {HH, HT, TH, TT}.",
                    "widget": "formula_card",
                    "example": "HT and TH are distinct ordered outcomes."
                },
                "outcomes": ["HH", "HT", "TH", "TT"],
                "favorable": [0, 1, 2],
                "text": "Select all outcomes with AT LEAST ONE Head, then give P(>= 1 Head):",
                "template": "P(>= 1 Head) = {0}",
                "blanks": [["3/4", "0.75"]],
                "placeholders": ["prob"],
                "explanation": "HH, HT, and TH all have at least one Head -> 3/4."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Mutually Exclusive Union",
                "course": {
                    "title": "Disjoint Events Addition Rule",
                    "theory": "If events A and B cannot occur simultaneously (A ∩ B = ∅), then P(A or B) = P(A) + P(B).",
                    "widget": "formula_card",
                    "example": "Add favorable counts and divide by total."
                },
                "text": "Jar has 4 choco, 6 vanilla, 2 oatmeal cookies. Find P(vanilla or oatmeal):",
                "template": "P(V or O) = (6 + 2) / {0} = {1}",
                "blanks": [["12"], ["2/3", "8/12"]],
                "placeholders": ["tot", "prob"],
                "explanation": "Total = 12 cookies; 8 / 12 simplifies to 2/3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Two Dice Sum = 7",
                "course": {
                    "title": "Two-Dice Outcome Grid",
                    "theory": "Rolling two 6-sided dice produces 36 equally likely pairs (d1, d2). Sum = 7 is the most frequent sum.",
                    "widget": "formula_card",
                    "example": "(1,6), (2,5), (3,4), (4,3), (5,2), (6,1) -> 6 pairs."
                },
                "text": "Two fair dice are rolled. State total pairs and reduced P(sum = 7):",
                "template": "Total pairs = {0}    |    P(sum = 7) = {1}",
                "blanks": [["36"], ["1/6", "6/36"]],
                "placeholders": ["36", "prob"],
                "explanation": "6 pairs sum to 7 out of 36 = 1/6."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Three-Event Inclusion-Exclusion",
                "course": {
                    "title": "Three-Event Inclusion-Exclusion",
                    "theory": "For three events, add individual probabilities, subtract pairwise intersections, then add the triple intersection back.",
                    "widget": "formula_card",
                    "example": "P(A or B or C) = P(A) + P(B) + P(C) - P(AB) - P(AC) - P(BC) + P(ABC)"
                },
                "text": "Given P(A)=0.6, P(B)=0.5, P(C)=0.4, P(AB)=0.3, P(AC)=0.2, P(BC)=0.25, and P(ABC)=0.1, find P(A or B or C):",
                "template": "P(A or B or C) = {0}",
                "blanks": [["0.85", ".85", "17/20"]],
                "placeholders": ["prob"],
                "explanation": "Add the three single-event probabilities, subtract the three pairwise overlaps, then add the triple overlap: 1.5 - 0.75 + 0.1 = 0.85."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Independent Failure Events",
                "course": {
                    "title": "Independent Event Products",
                    "theory": "For independent events, multiply the relevant probabilities along each outcome path, then add the probabilities of disjoint paths.",
                    "widget": "formula_card",
                    "example": "Exactly one event occurs: sum each event's probability times the probabilities that all others do not occur."
                },
                "text": "Three independent alarms fail with probabilities 0.2, 0.1, and 0.3. Find the probability that exactly one alarm fails:",
                "template": "0.2(0.9)(0.7) + 0.8(0.1)(0.7) + 0.8(0.9)(0.3) = {0}",
                "blanks": [["0.398", ".398", "199/500"]],
                "placeholders": ["prob"],
                "explanation": "Add the three disjoint cases: 0.126 + 0.056 + 0.216 = 0.398."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Hypergeometric Probability",
                "course": {
                    "title": "Sampling Without Replacement",
                    "theory": "When order does not matter and sampling is without replacement, use combinations: favorable selections divided by all possible selections.",
                    "widget": "formula_card",
                    "example": "For exactly r successes in n draws: C(successes, r) * C( failures, n-r) / C(total, n)."
                },
                "text": "A bag has 5 red and 4 blue marbles. Three are drawn without replacement. Find the probability of exactly 2 red:",
                "template": "C(5,2) * C(4,1) / C(9,3) = {0}",
                "blanks": [["10/21", "40/84"]],
                "placeholders": ["prob"],
                "explanation": "There are 40 favorable selections and 84 total selections, so the probability is 40/84 = 10/21."
            },
            {
                "type": "fill_blank",
                "step": "Bonus - Binomial Complement",
                "course": {
                    "title": "Binomial Complement",
                    "theory": "For independent trials with success probability p, P(X >= r) can be found by subtracting the probabilities for fewer than r successes from 1.",
                    "widget": "formula_card",
                    "example": "P(X >= 2) = 1 - P(X = 0) - P(X = 1)."
                },
                "text": "A player has 5 independent attempts, each succeeding with probability 0.2. Find the probability of at least 2 successes:",
                "template": "1 - (0.8)^5 - 5(0.2)(0.8)^4 = {0}",
                "blanks": [["0.26272", "821/3125"]],
                "placeholders": ["prob"],
                "explanation": "Subtract the zero-success and one-success probabilities from 1: 1 - 0.32768 - 0.4096 = 0.26272."
            },
        ],
    },

    "conditional": {
        "Beginner": [
            {
                "type": "prob_grid",
                "step": "Step 1/3 - Conditioning Shrinks Sample Space",
                "course": {
                    "title": "Conditional Probability P(A | B)",
                    "theory": "Knowing event B occurred restricts the universe to B: P(A | B) = |A ∩ B| / |B|.",
                    "widget": "formula_card",
                    "example": "The denominator changes from |Omega| to |B|."
                },
                "outcomes": ["1", "2", "3", "4", "5", "6"],
                "favorable": [3, 5],
                "text": "Given a fair die rolled > 2, select the outcomes that are EVEN, then enter P(even | > 2):",
                "template": "P(even | die > 2) = {0}",
                "blanks": [["1/2", "0.5", "2/4"]],
                "placeholders": ["prob"],
                "explanation": "Universe > 2 is {3, 4, 5, 6} (4 items); {4, 6} are even -> 2/4 = 1/2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Independent Events Product",
                "course": {
                    "title": "Statistical Independence",
                    "theory": "Events A and B are independent iff P(A and B) = P(A) * P(B), equivalently P(A | B) = P(A).",
                    "widget": "formula_card",
                    "example": "Separate dice or coin flips are independent."
                },
                "text": "A and B are independent with P(A) = 0.4 and P(B) = 0.5. Find P(A and B) and P(A | B):",
                "template": "P(A and B) = {0}    |    P(A | B) = {1}",
                "blanks": [["0.2", ".2", "1/5"], ["0.4", ".4", "2/5"]],
                "placeholders": ["joint", "cond"],
                "explanation": "0.4 * 0.5 = 0.2; independence leaves P(A | B) = P(A) = 0.4."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Subgroup Ratio",
                "course": {
                    "title": "Conditioning on a Subgroup",
                    "theory": "To find P(Club | Passed), divide the count in BOTH Club and Passed by the count in Passed.",
                    "widget": "formula_card",
                    "example": "Ignore students who did not pass once conditioned on 'Passed'."
                },
                "text": "12 of 20 students passed; 8 of those 12 were in the study club. Compute P(club | passed):",
                "template": "P(club | passed) = 8 / 12 = {0}",
                "blanks": [["2/3", "8/12"]],
                "placeholders": ["prob"],
                "explanation": "Simplify 8 / 12 by dividing numerator and denominator by 4."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Conditional Formula",
                "course": {
                    "title": "Definition of P(A | B)",
                    "theory": "For P(B) > 0: P(A | B) = P(A and B) / P(B). Cross-multiplying gives the Multiplication Rule.",
                    "widget": "formula_card",
                    "example": "P(A and B) = P(B) * P(A | B)"
                },
                "text": "If P(A and B) = 0.24 and P(B) = 0.6, compute P(A | B):",
                "template": "P(A | B) = 0.24 / 0.6 = {0}",
                "blanks": [["0.4", ".4", "2/5"]],
                "placeholders": ["prob"],
                "explanation": "24 / 60 = 4 / 10 = 0.4."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Drawing Without Replacement",
                "course": {
                    "title": "Dependent Sequential Draws",
                    "theory": "Without replacement, the first draw changes both numerator and denominator for the second draw.",
                    "widget": "formula_card",
                    "example": "P(R1 and R2) = P(R1) * P(R2 | R1)"
                },
                "text": "Bag has 3 Red and 2 Blue marbles. Draw 2 without replacement: find P(R1) and P(R2 | R1):",
                "template": "P(R1) = {0}    |    P(R2 | R1) = {1}",
                "blanks": [["3/5", "0.6"], ["2/4", "1/2", "0.5"]],
                "placeholders": ["1st", "2nd"],
                "explanation": "Initially 3/5 Red; after 1 Red removed, 2/4 = 1/2 remain Red."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Monty Hall Switching Advantage",
                "course": {
                    "title": "Information Update (Monty Hall)",
                    "theory": "With 3 doors (1 car, 2 goats), your initial pick has 1/3 chance of winning. Host reveals a goat, leaving 2/3 on the other closed door.",
                    "widget": "formula_card",
                    "example": "P(stay wins) + P(switch wins) = 1/3 + 2/3 = 1."
                },
                "text": "In Monty Hall (3 doors), give P(win if stay) and P(win if switch):",
                "template": "P(stay) = {0}    |    P(switch) = {1}",
                "blanks": [["1/3"], ["2/3"]],
                "placeholders": ["stay", "switch"],
                "explanation": "Switching wins whenever your initial pick was one of the 2 goats."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Bayes' Theorem Calculation",
                "course": {
                    "title": "Bayes' Theorem",
                    "theory": "P(A | B) = P(B | A) * P(A) / [P(B | A)P(A) + P(B | ~A)P(~A)].",
                    "widget": "formula_card",
                    "example": "Inverts conditioning from P(Symptom | Disease) to P(Disease | Symptom)."
                },
                "text": "1% have a condition; test has 99% sensitivity and 1% false-positive rate. Find P(condition | +):",
                "template": "P(cond | +) = 0.0099 / (0.0099 + 0.0099) = {0}",
                "blanks": [["0.5", ".5", "1/2", "50%"]],
                "placeholders": ["prob"],
                "explanation": "True positives (0.01*0.99) equal false positives (0.99*0.01) -> 1/2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Law of Total Probability",
                "course": {
                    "title": "Law of Total Probability",
                    "theory": "If B and ~B partition the sample space: P(A) = P(A | B)P(B) + P(A | ~B)P(~B).",
                    "widget": "formula_card",
                    "example": "Weighted average across mutually exclusive scenarios."
                },
                "text": "Factory M1 (60% output) has 5% defect rate; M2 (40% output) has 10% defect rate. Find overall P(defect):",
                "template": "P(defect) = 0.6(0.05) + 0.4(0.10) = {0}",
                "blanks": [["0.07", ".07", "7%"]],
                "placeholders": ["prob"],
                "explanation": "0.03 + 0.04 = 0.07."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Symmetric Conditioning Check",
                "course": {
                    "title": "When Does P(A | B) = P(B | A)?",
                    "theory": "Since P(A|B) = P(A∩B)/P(B) and P(B|A) = P(A∩B)/P(A), they are equal iff P(A) = P(B) (or P(A∩B) = 0).",
                    "widget": "formula_card",
                    "example": "In general, P(A | B) != P(B | A) (prosecutor's fallacy)."
                },
                "text": "If P(A and B) = 0.12, P(A) = 0.3, and P(B) = 0.4, compute P(A | B) and P(B | A):",
                "template": "P(A | B) = {0}    |    P(B | A) = {1}",
                "blanks": [["0.3", ".3", "3/10"], ["0.4", ".4", "2/5"]],
                "placeholders": ["A|B", "B|A"],
                "explanation": "0.12 / 0.4 = 0.3; 0.12 / 0.3 = 0.4."
            },
        ],
    },

    "combinations": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Factorials (Permutations of n)",
                "course": {
                    "title": "Factorial Growth n!",
                    "theory": "n! = n * (n - 1) * ... * 2 * 1 counts all linear orderings of n distinct objects (with 0! = 1).",
                    "widget": "formula_card",
                    "example": "n choices for slot 1, n-1 for slot 2, down to 1."
                },
                "text": "Compute 3! and 4! (arrangements of 3 or 4 distinct books):",
                "template": "3! = {0}    |    4! = {1}",
                "blanks": [["6"], ["24"]],
                "placeholders": ["3!", "4!"],
                "explanation": "3*2*1 = 6; 6 * 4 = 24."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Combinations C(n, k)",
                "course": {
                    "title": "Binomial Coefficients C(n, k)",
                    "theory": "When order does NOT matter, divide ordered arrangements by k!: C(n, k) = n! / (k! * (n - k)!).",
                    "widget": "formula_card",
                    "example": "C(n, 0) = C(n, n) = 1; C(n, 1) = n."
                },
                "text": "Compute C(4, 2) and C(5, 5):",
                "template": "C(4, 2) = {0}    |    C(5, 5) = {1}",
                "blanks": [["6"], ["1"]],
                "placeholders": ["C42", "C55"],
                "explanation": "(4*3)/2 = 6; there is 1 way to choose all 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Fundamental Counting Principle",
                "course": {
                    "title": "Multiplication Rule of Counting",
                    "theory": "If task 1 has m outcomes and task 2 has n outcomes independently, together there are m * n outcomes.",
                    "widget": "formula_card",
                    "example": "Branching tree with m branches splitting into n sub-branches."
                },
                "text": "A menu offers 4 starters, 3 mains, and 2 desserts. How many 3-course meals exist?",
                "template": "Meals = 4 * 3 * 2 = {0}",
                "blanks": [["24"]],
                "placeholders": ["tot"],
                "explanation": "Multiply 4 * 3 * 2 = 24."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Permutations P(n, k)",
                "course": {
                    "title": "Ordered k-Permutations P(n, k)",
                    "theory": "When order DOES matter (e.g., gold/silver medals), P(n, k) = n! / (n - k)! = n(n - 1)...(n - k + 1).",
                    "widget": "formula_card",
                    "example": "P(n, k) = k! * C(n, k)"
                },
                "text": "Compute ordered permutations P(5, 2) and P(5, 3):",
                "template": "P(5, 2) = {0}    |    P(5, 3) = {1}",
                "blanks": [["20"], ["60"]],
                "placeholders": ["P52", "P53"],
                "explanation": "5 * 4 = 20; 5 * 4 * 3 = 60."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Handshake & Graph Edges",
                "course": {
                    "title": "Complete Graph Edges C(n, 2)",
                    "theory": "Every pair of n vertices defines one edge/handshake: C(n, 2) = n(n - 1) / 2.",
                    "widget": "formula_card",
                    "example": "Also equals the sum 1 + 2 + ... + (n - 1)."
                },
                "text": "Find total handshakes among 5 people and among 6 people:",
                "template": "C(5, 2) = {0}    |    C(6, 2) = {1}",
                "blanks": [["10"], ["15"]],
                "placeholders": ["n=5", "n=6"],
                "explanation": "5*4/2 = 10; 6*5/2 = 15."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Anagrams with Repeated Letters",
                "course": {
                    "title": "Multinomial Permutations",
                    "theory": "Divide n! by the factorial of each repeated letter's multiplicity: n! / (n1! * n2! * ...).",
                    "widget": "formula_card",
                    "example": "Swapping identical letters produces the same word."
                },
                "text": "How many distinct arrangements exist of 'BOOK' (4 letters, two O's) and 'BEE' (3 letters, two E's)?",
                "template": "BOOK -> {0}    |    BEE -> {1}",
                "blanks": [["12"], ["3"]],
                "placeholders": ["BOOK", "BEE"],
                "explanation": "BOOK: 4! / 2! = 24 / 2 = 12; BEE: 3! / 2! = 3."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Combination Symmetry",
                "course": {
                    "title": "Pascal's Symmetry Identity",
                    "theory": "C(n, k) = C(n, n - k): choosing k items to include is bijective to choosing n - k items to leave out.",
                    "widget": "formula_card",
                    "example": "Row n of Pascal's triangle is symmetric and sums to 2^n."
                },
                "text": "Evaluate C(10, 8) and the sum C(10, 2) + C(10, 8):",
                "template": "C(10, 8) = {0}    |    Sum = {1}",
                "blanks": [["45"], ["90"]],
                "placeholders": ["C10_8", "sum"],
                "explanation": "C(10, 8) = C(10, 2) = (10*9)/2 = 45; 45 + 45 = 90."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Binary Strings & Subsets",
                "course": {
                    "title": "Power Set Cardinality",
                    "theory": "A set of n elements has 2^n subsets, corresponding 1-to-1 with binary bitmasks of length n.",
                    "widget": "bit_weights",
                    "example": "Each element is either IN (1) or OUT (0)."
                },
                "text": "Count binary strings of length 4 and non-empty subsets of a 5-element set:",
                "template": "4-bit strings = {0}    |    Non-empty subsets (n=5) = {1}",
                "blanks": [["16"], ["31"]],
                "placeholders": ["2^4", "2^5-1"],
                "explanation": "2^4 = 16; 2^5 - 1 = 32 - 1 = 31."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Stars and Bars",
                "course": {
                    "title": "Stars and Bars (Identical Items)",
                    "theory": "Ways to distribute n identical candies among k kids is C(n + k - 1, k - 1).",
                    "widget": "formula_card",
                    "example": "Place (k - 1) dividers among n stars."
                },
                "text": "How many ways to distribute 4 identical candies among 3 children (0 allowed)?",
                "template": "C(4 + 3 - 1, 2) = C(6, 2) = {0}",
                "blanks": [["15"]],
                "placeholders": ["ways"],
                "explanation": "C(6, 2) = (6 * 5) / 2 = 15."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  5. PYTHON CODING
    # ══════════════════════════════════════════════════════════════

    "py_basics": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Arithmetic Operators",
                "course": {
                    "title": "Python Power & Floor Division",
                    "theory": "'**' raises to a power (right-associative); '//' divides and floors toward -infinity.",
                    "widget": "py_sandbox",
                    "example": "Toggle expression in Course Note to see live Python types."
                },
                "text": "Complete the Python console outputs:",
                "template": ">>> 2 ** 3  =>  {0}    |    >>> 7 // 2  =>  {1}",
                "blanks": [["8"], ["3"]],
                "placeholders": ["pow", "div"],
                "explanation": "2^3 = 8, and integer floor of 7/2 is 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Modulo & Parity",
                "course": {
                    "title": "Modulo Operator (%)",
                    "theory": "a % b returns the remainder of Euclidean division a = q*b + r (0 <= r < b).",
                    "widget": "py_sandbox",
                    "example": "n % 2 == 0 tests if n is even."
                },
                "text": "Evaluate these Python modulo expressions:",
                "template": ">>> 17 % 5  =>  {0}    |    >>> 24 % 6  =>  {1}",
                "blanks": [["2"], ["0"]],
                "placeholders": ["r1", "r2"],
                "explanation": "17 = 3*5 + 2; 24 is a multiple of 6."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Type Names",
                "course": {
                    "title": "Built-in Core Types",
                    "theory": "int (integers), float (IEEE-754 decimals; '/' always returns float), str (immutable text), bool (True/False).",
                    "widget": "py_sandbox",
                    "example": "type(a / b).__name__ == 'float'"
                },
                "text": "Write the Python type name (int, float, or str) returned by each expression:",
                "template": "type(4 / 2) -> {0}    |    type('42') -> {1}",
                "blanks": [["float"], ["str"]],
                "placeholders": ["t1", "t2"],
                "explanation": "Single slash '/' always returns float; quotes create a str."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - String Slicing & Length",
                "course": {
                    "title": "Zero-Indexed String Slicing",
                    "theory": "s[a:b] extracts characters from index a up to b - 1. len(s) returns total character count.",
                    "widget": "py_sandbox",
                    "example": "len(s[a:b]) == b - a (for 0 <= a <= b <= len(s))."
                },
                "text": "Given  s = 'SPOOKY', evaluate len(s) and s[1:4]:",
                "template": "len(s) = {0}    |    s[1:4] = '{1}'",
                "blanks": [["6"], ["POO", "'POO'", '"POO"']],
                "placeholders": ["len", "sub"],
                "explanation": "'SPOOKY' has 6 letters; indices 1, 2, 3 are 'P', 'O', 'O'."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Boolean Short-Circuiting",
                "course": {
                    "title": "Truthiness in Python",
                    "theory": "0, '', [], {}, and None are falsy; all non-zero numbers and non-empty containers are truthy.",
                    "widget": "py_sandbox",
                    "example": "bool('') == False  |  bool([0]) == True"
                },
                "text": "Write True or False for each Python bool() conversion:",
                "template": "bool(0) -> {0}    |    bool([0]) -> {1}",
                "blanks": [["False", "false"], ["True", "true"]],
                "placeholders": ["b1", "b2"],
                "explanation": "0 is falsy, whereas [0] is a non-empty list of length 1 (truthy)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Dictionary Lookup & .get()",
                "course": {
                    "title": "Hash Map Access",
                    "theory": "d[key] raises KeyError if missing, whereas d.get(key, default) safely returns default.",
                    "widget": "py_sandbox",
                    "example": "Average lookup complexity in dict is O(1)."
                },
                "text": "Given  d = {'a': 10, 'b': 20}, evaluate d['b'] and d.get('c', 99):",
                "template": "d['b'] = {0}    |    d.get('c', 99) = {1}",
                "blanks": [["20"], ["99"]],
                "placeholders": ["v1", "v2"],
                "explanation": "'b' maps to 20; 'c' is absent so .get() returns fallback 99."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Reference Aliasing",
                "course": {
                    "title": "Object Identity vs Copy",
                    "theory": "Assignment b = a binds a second name to the SAME mutable object in memory; b = a.copy() allocates a new list.",
                    "widget": "py_sandbox",
                    "example": "a is b  <=>  id(a) == id(b)"
                },
                "text": "a = [1, 2]; b = a; b.append(3). Give len(a) and (a is b):",
                "template": "len(a) = {0}    |    (a is b) = {1}",
                "blanks": [["3"], ["True", "true"]],
                "placeholders": ["len", "is"],
                "explanation": "Both names reference the identical list object."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Tuple Unpacking",
                "course": {
                    "title": "Simultaneous Assignment",
                    "theory": "Python evaluates the entire right-hand tuple BEFORE binding left-hand names: a, b = b, a swaps cleanly.",
                    "widget": "py_sandbox",
                    "example": "No temporary variable needed for parallel updates."
                },
                "text": "x, y = 2, 5;  x, y = y, x + y.  Find final x and y:",
                "template": "x = {0}    |    y = {1}",
                "blanks": [["5"], ["7"]],
                "placeholders": ["x", "y"],
                "explanation": "RHS evaluates to (5, 2 + 5) = (5, 7) before assigning."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Set Deduplication",
                "course": {
                    "title": "Mathematical Sets in Python",
                    "theory": "set(iterable) removes duplicates in O(n) time; '&' computes intersection and '|' computes union.",
                    "widget": "py_sandbox",
                    "example": "len(set(items)) counts unique elements."
                },
                "text": "Evaluate len(set([1, 2, 2, 3, 3, 3])) and len({1, 2} & {2, 3}):",
                "template": "Unique count = {0}    |    Intersection size = {1}",
                "blanks": [["3"], ["1"]],
                "placeholders": ["uniq", "inter"],
                "explanation": "{1, 2, 3} has 3 elements; {1, 2} & {2, 3} = {2} has 1 element."
            },
        ],
    },

    "py_lists": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Indexing & Negative Indices",
                "course": {
                    "title": "Forward & Reverse Indexing",
                    "theory": "Positive indices start at 0 from the left; negative indices start at -1 from the right.",
                    "widget": "py_sandbox",
                    "example": "L[-k] == L[len(L) - k]"
                },
                "text": "Given  L = [10, 20, 30, 40], evaluate L[1] and L[-1]:",
                "template": "L[1] = {0}    |    L[-1] = {1}",
                "blanks": [["20"], ["40"]],
                "placeholders": ["L[1]", "L[-1]"],
                "explanation": "Index 1 is second element (20); index -1 is last element (40)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - List Repetition & Concatenation",
                "course": {
                    "title": "Sequence Operators + and *",
                    "theory": "L * k repeats elements k times; L1 + L2 creates a combined list.",
                    "widget": "py_sandbox",
                    "example": "len(L * k) == len(L) * k"
                },
                "text": "Write the resulting lists (including square brackets):",
                "template": "[0] * 3 => {0}    |    [1, 2] + [3] => {1}",
                "blanks": [["[0, 0, 0]", "[0,0,0]"], ["[1, 2, 3]", "[1,2,3]"]],
                "placeholders": ["rep", "cat"],
                "explanation": "[0, 0, 0] and [1, 2, 3]."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Mutation with .append() & .pop()",
                "course": {
                    "title": "Stack Operations on Lists",
                    "theory": "L.append(x) adds x at the end in O(1); L.pop() removes and returns the last element in O(1).",
                    "widget": "py_sandbox",
                    "example": "Lists act as efficient LIFO stacks via append/pop."
                },
                "text": "nums = [4, 7]; nums.append(9); last = nums.pop(). Give last and len(nums):",
                "template": "last = {0}    |    len(nums) = {1}",
                "blanks": [["9"], ["2"]],
                "placeholders": ["last", "len"],
                "explanation": "append(9) puts 9 at the end, and pop() immediately removes and returns 9."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - List Comprehension",
                "course": {
                    "title": "List Comprehension Syntax",
                    "theory": "[expr for x in iterable] maps expr over every element of iterable in a single readable expression.",
                    "widget": "py_sandbox",
                    "example": "range(n) yields 0, 1, ..., n - 1."
                },
                "text": "Evaluate  res = [x**2 for x in range(4)]:",
                "template": "res[2] = {0}    |    res[-1] = {1}",
                "blanks": [["4"], ["9"]],
                "placeholders": ["idx2", "last"],
                "explanation": "res is [0, 1, 4, 9]: index 2 is 4 and last is 9."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Step Slicing [::k]",
                "course": {
                    "title": "Extended Slice Stride",
                    "theory": "L[start:stop:step] advances by step; L[::-1] reverses a sequence cleanly.",
                    "widget": "py_sandbox",
                    "example": "L[::2] selects elements at even indices 0, 2, 4..."
                },
                "text": "Given  a = [10, 20, 30, 40, 50], evaluate a[::2] and a[::-1][0]:",
                "template": "a[::2] = {0}    |    a[::-1][0] = {1}",
                "blanks": [["[10, 30, 50]", "[10,30,50]"], ["50"]],
                "placeholders": ["stride", "rev0"],
                "explanation": "Indices 0, 2, 4 give [10, 30, 50]; reversed first item is 50."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Aggregations sum / min / max",
                "course": {
                    "title": "Built-in Reduction Functions",
                    "theory": "sum(L), min(L), and max(L) scan an iterable in O(n) time.",
                    "widget": "py_sandbox",
                    "example": "Average = sum(L) / len(L)"
                },
                "text": "Given  scores = [8, 12, 10, 14], compute sum(scores) and max(scores) - min(scores):",
                "template": "sum = {0}    |    range = {1}",
                "blanks": [["44"], ["6"]],
                "placeholders": ["sum", "rng"],
                "explanation": "8 + 12 + 10 + 14 = 44; 14 - 8 = 6."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Filtered Comprehension",
                "course": {
                    "title": "Conditional List Comprehension",
                    "theory": "[x for x in seq if cond] includes x only when bool(cond) is True (non-zero remainder is truthy).",
                    "widget": "py_sandbox",
                    "example": "i % 2 evaluates to 1 (True) for odd integers."
                },
                "text": "For  odds = [i for i in range(10) if i % 2], give len(odds) and sum(odds):",
                "template": "len(odds) = {0}    |    sum(odds) = {1}",
                "blanks": [["5"], ["25"]],
                "placeholders": ["len", "sum"],
                "explanation": "odds = [1, 3, 5, 7, 9]: 5 elements summing to 25."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - zip() Pairing",
                "course": {
                    "title": "Parallel Iteration with zip()",
                    "theory": "zip(A, B) pairs elements (A[i], B[i]) and stops when the shortest iterable ends.",
                    "widget": "py_sandbox",
                    "example": "len(list(zip(A, B))) == min(len(A), len(B))"
                },
                "text": "pairs = list(zip([1, 2, 3], [10, 20])). Give len(pairs) and pairs[1][1]:",
                "template": "len(pairs) = {0}    |    pairs[1][1] = {1}",
                "blanks": [["2"], ["20"]],
                "placeholders": ["len", "val"],
                "explanation": "pairs is [(1, 10), (2, 20)] of length 2; second item of pair 1 is 20."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Nested Matrix Comprehension",
                "course": {
                    "title": "2D Grid Construction",
                    "theory": "[[0]*cols for _ in range(rows)] builds independent row lists (unlike [[0]*cols]*rows which aliases rows!).",
                    "widget": "py_sandbox",
                    "example": "Always use a comprehension to create independent 2D rows."
                },
                "text": "M = [[r + c for c in range(3)] for r in range(2)]. Give M[1][2] and len(M):",
                "template": "M[1][2] = {0}    |    len(M) = {1}",
                "blanks": [["3"], ["2"]],
                "placeholders": ["val", "rows"],
                "explanation": "At r = 1, c = 2: 1 + 2 = 3; M has 2 rows."
            },
        ],
    },

    "py_functions": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Defining & Calling Functions",
                "course": {
                    "title": "def & return Statements",
                    "theory": "'def name(params):' defines a function; 'return expr' exits immediately and passes expr back to caller.",
                    "widget": "py_sandbox",
                    "example": "Without 'return', a Python function returns None."
                },
                "text": "Complete the function definition and its return value:",
                "template": "{0} square(n): {1} n * n   =>   square(5) = 25",
                "blanks": [["def"], ["return"]],
                "placeholders": ["kw1", "kw2"],
                "explanation": "Use 'def' to declare and 'return' to output n * n."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Default Arguments",
                "course": {
                    "title": "Optional Parameters",
                    "theory": "Parameters with default values (def f(x, p=2):) use the default when omitted by the caller.",
                    "widget": "py_sandbox",
                    "example": "Default parameters must follow non-default parameters."
                },
                "text": "def power(base, exp=2): return base ** exp. Evaluate both calls:",
                "template": "power(4) = {0}    |    power(2, 3) = {1}",
                "blanks": [["16"], ["8"]],
                "placeholders": ["c1", "c2"],
                "explanation": "power(4) uses exp=2 -> 16; power(2, 3) -> 2^3 = 8."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Tuple Return Unpacking",
                "course": {
                    "title": "Returning Multiple Values",
                    "theory": "'return a, b' packs a and b into a single tuple (a, b), which callers can unpack directly.",
                    "widget": "py_sandbox",
                    "example": "divmod(a, b) returns (a // b, a % b)."
                },
                "text": "def stats(a, b): return a + b, a * b.  s, p = stats(3, 5). Give s and p:",
                "template": "s = {0}    |    p = {1}",
                "blanks": [["8"], ["15"]],
                "placeholders": ["s", "p"],
                "explanation": "3 + 5 = 8 and 3 * 5 = 15."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Lambda Expressions",
                "course": {
                    "title": "Anonymous Lambda Functions",
                    "theory": "lambda x, y: expr creates a compact inline function returning expr without a 'def' block.",
                    "widget": "py_sandbox",
                    "example": "Frequently passed as key= to sorted(), min(), max()."
                },
                "text": "f = lambda x: 2 * x + 1. Evaluate f(3) and f(f(1)):",
                "template": "f(3) = {0}    |    f(f(1)) = {1}",
                "blanks": [["7"], ["7"]],
                "placeholders": ["f3", "ff1"],
                "explanation": "f(3) = 7; f(1) = 3, then f(3) = 7."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Custom Sorting Key",
                "course": {
                    "title": "Higher-Order sorted(..., key=...)",
                    "theory": "sorted(seq, key=fn) orders items by comparing fn(item) without mutating seq.",
                    "widget": "py_sandbox",
                    "example": "key=abs sorts numbers by magnitude."
                },
                "text": "res = sorted([-10, 3, -2, 7], key=abs). Give res[0] and res[-1]:",
                "template": "res[0] = {0}    |    res[-1] = {1}",
                "blanks": [["-2"], ["-10"]],
                "placeholders": ["first", "last"],
                "explanation": "Sorted by |x|: [-2, 3, 7, -10]."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - *args Variadic Packing",
                "course": {
                    "title": "Variadic Positional Arguments (*args)",
                    "theory": "*args collects any number of positional arguments into a tuple inside the function.",
                    "widget": "py_sandbox",
                    "example": "def total(*nums): return sum(nums)"
                },
                "text": "def count_sum(*args): return len(args), sum(args). Call count_sum(2, 4, 6):",
                "template": "len = {0}    |    sum = {1}",
                "blanks": [["3"], ["12"]],
                "placeholders": ["len", "sum"],
                "explanation": "3 arguments passed, summing to 2 + 4 + 6 = 12."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Lexical Closures",
                "course": {
                    "title": "Closures & Enclosing Scope",
                    "theory": "An inner function captures variables from its enclosing function scope even after the outer call finishes.",
                    "widget": "py_sandbox",
                    "example": "Factory functions use closures to configure behavior."
                },
                "text": "def make_mul(k): return lambda x: x * k.  double = make_mul(2); triple = make_mul(3):",
                "template": "double(6) = {0}    |    triple(4) = {1}",
                "blanks": [["12"], ["12"]],
                "placeholders": ["d6", "t4"],
                "explanation": "6 * 2 = 12 and 4 * 3 = 12."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Recursive Trace",
                "course": {
                    "title": "Recursion & Base Case",
                    "theory": "Every recursive call reduces the problem toward a base case that terminates without recursing.",
                    "widget": "py_sandbox",
                    "example": "Call stack depth equals number of active frames."
                },
                "text": "def f(n): return 1 if n <= 1 else n + f(n - 1). Evaluate f(4):",
                "template": "f(4) = 4 + 3 + 2 + 1 = {0}",
                "blanks": [["10"]],
                "placeholders": ["f4"],
                "explanation": "4 + 3 + 2 + 1 = 10."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Memoized Fibonacci",
                "course": {
                    "title": "Dynamic Programming / Memoization",
                    "theory": "Caching subproblem results reduces naive exponential Fibonacci O(2^n) down to linear O(n).",
                    "widget": "py_sandbox",
                    "example": "F(0)=0, F(1)=1, F(n) = F(n-1) + F(n-2)."
                },
                "text": "Given F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2), compute F(5) and F(6):",
                "template": "F(5) = {0}    |    F(6) = {1}",
                "blanks": [["5"], ["8"]],
                "placeholders": ["F5", "F6"],
                "explanation": "Sequence: 0, 1, 1, 2, 3, 5, 8."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  6. BINARY & BITS
    # ══════════════════════════════════════════════════════════════

    "conversion": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Decimal to Binary",
                "course": {
                    "title": "Base-2 Positional Weights",
                    "theory": "From right to left, bit positions carry weights 1, 2, 4, 8, 16, 32, 64, 128 (2^k).",
                    "widget": "bit_weights",
                    "example": "Toggle bits in Course Note to see weights sum live."
                },
                "text": "Convert decimal 3 and decimal 5 into binary:",
                "template": "3 = {0} (bin)    |    5 = {1} (bin)",
                "blanks": [["11", "011", "0b11"], ["101", "0101", "0b101"]],
                "placeholders": ["bin3", "bin5"],
                "explanation": "3 = 2 + 1 (11); 5 = 4 + 1 (101)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - 4-Bit Binary to Decimal",
                "course": {
                    "title": "Summing Active Bit Weights",
                    "theory": "Multiply each bit (b3 b2 b1 b0) by (8, 4, 2, 1) and add where bit == 1.",
                    "widget": "bit_weights",
                    "example": "Rightmost bit (b0) determines odd (1) vs even (0)."
                },
                "text": "Convert 4-bit binary 1010 and 1101 into decimal:",
                "template": "0b1010 = {0}    |    0b1101 = {1}",
                "blanks": [["10"], ["13"]],
                "placeholders": ["d1", "d2"],
                "explanation": "1010 = 8 + 2 = 10; 1101 = 8 + 4 + 1 = 13."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Powers of 2",
                "course": {
                    "title": "Single-Bit Powers of 2",
                    "theory": "A binary number with a single '1' at 0-indexed position k equals 2^k.",
                    "widget": "bit_weights",
                    "example": "2^4 = 16, 2^5 = 32, 2^6 = 64, 2^7 = 128."
                },
                "text": "Evaluate 2^4 and 2^6 in decimal:",
                "template": "0b10000 = {0}    |    0b1000000 = {1}",
                "blanks": [["16"], ["64"]],
                "placeholders": ["2^4", "2^6"],
                "explanation": "16 and 64."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Max Unsigned Capacity",
                "course": {
                    "title": "Unsigned n-Bit Range",
                    "theory": "An n-bit unsigned integer encodes 2^n distinct values, from 0 up to 2^n - 1 (all 1s).",
                    "widget": "bit_weights",
                    "example": "4-bit max = 15; 8-bit (1 byte) max = 255."
                },
                "text": "Find the maximum unsigned integer for 5 bits and for 8 bits:",
                "template": "5-bit max = {0}    |    8-bit max = {1}",
                "blanks": [["31"], ["255"]],
                "placeholders": ["5-bit", "8-bit"],
                "explanation": "2^5 - 1 = 31; 2^8 - 1 = 255."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Decomposing 100",
                "course": {
                    "title": "Greedy Power-of-2 Subtraction",
                    "theory": "Subtract the largest power of 2 <= N repeatedly to read off bits from MSB to LSB.",
                    "widget": "bit_weights",
                    "example": "Weights: 64, 32, 16, 8, 4, 2, 1."
                },
                "text": "Write decimal 100 in 7-bit binary (64 + 32 + 4):",
                "template": "100 = 0b{0}",
                "blanks": [["1100100", "01100100"]],
                "placeholders": ["7 bits"],
                "explanation": "64(1) + 32(1) + 16(0) + 8(0) + 4(1) + 2(0) + 1(0) = 1100100."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Octal (Base 8) Grouping",
                "course": {
                    "title": "Base-8 Octal Notation",
                    "theory": "Each octal digit represents 3 bits (0..7): 0o(d1)(d0) = d1 * 8 + d0.",
                    "widget": "bit_weights",
                    "example": "Prefix 0o denotes octal literals in Python."
                },
                "text": "Convert octal 0o17 and 0o25 into decimal:",
                "template": "0o17 = {0}    |    0o25 = {1}",
                "blanks": [["15"], ["21"]],
                "placeholders": ["d1", "d2"],
                "explanation": "1*8 + 7 = 15; 2*8 + 5 = 21."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Two's Complement Negation",
                "course": {
                    "title": "Signed Two's Complement Representation",
                    "theory": "In n-bit two's complement, MSB has weight -2^(n-1). To negate x: flip all bits (~x) and add 1.",
                    "widget": "bit_weights",
                    "example": "x + (~x + 1) = 2^n == 0 (mod 2^n)."
                },
                "text": "Represent -7 in 4-bit two's complement (given +7 = 0111):",
                "template": "Flip bits -> {0}    |    Add 1 (-7) -> {1}",
                "blanks": [["1000"], ["1001"]],
                "placeholders": ["flip", "+1"],
                "explanation": "Flip 0111 -> 1000; add 1 -> 1001 (-8 + 1 = -7)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Signed 8-Bit Bounds",
                "course": {
                    "title": "Signed n-Bit Range",
                    "theory": "An n-bit signed two's complement integer spans [-2^(n-1), 2^(n-1) - 1].",
                    "widget": "bit_weights",
                    "example": "11111111 in two's complement always equals -1."
                },
                "text": "State the minimum and maximum signed values in 8-bit two's complement:",
                "template": "Min = {0}    |    Max = {1}",
                "blanks": [["-128"], ["127"]],
                "placeholders": ["min", "max"],
                "explanation": "-2^7 = -128 up to 2^7 - 1 = 127."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Arithmetic Right Shift",
                "course": {
                    "title": "Sign Extension on Right Shift",
                    "theory": "Arithmetic right shift preserves the sign bit (MSB), performing floor division by 2^k even for negative numbers.",
                    "widget": "bit_weights",
                    "example": "-6 >> 1 == -3  |  -7 >> 1 == -4"
                },
                "text": "Evaluate floor division via right shift:  -8 >> 1  and  -7 >> 1:",
                "template": "-8 >> 1 = {0}    |    -7 >> 1 = {1}",
                "blanks": [["-4"], ["-4"]],
                "placeholders": ["s1", "s2"],
                "explanation": "floor(-8/2) = -4; floor(-7/2) = floor(-3.5) = -4."
            },
        ],
    },

    "bit_ops": {
        "Beginner": [
            {
                "type": "truth_table",
                "step": "Step 1/3 - Bitwise AND (&) Gate",
                "course": {
                    "title": "Bitwise AND (&)",
                    "theory": "Bitwise '&' compares corresponding bits: outputs 1 only when BOTH bits are 1 (used for bit masking).",
                    "widget": "gate_sim",
                    "example": "x & 0 == 0 (clears bits); x & 1 == x (preserves bits)."
                },
                "headers": ["A", "B", "A & B"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["0", "0", "0", "1"],
                "text": "Complete the 1-bit Bitwise AND (&) table:",
                "explanation": "Only 1 & 1 yields 1."
            },
            {
                "type": "truth_table",
                "step": "Step 2/3 - Bitwise OR (|) Gate",
                "course": {
                    "title": "Bitwise OR (|)",
                    "theory": "Bitwise '|' outputs 1 when AT LEAST ONE bit is 1 (used for setting flag bits).",
                    "widget": "gate_sim",
                    "example": "x | 0 == x; x | 1 == 1."
                },
                "headers": ["A", "B", "A | B"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["0", "1", "1", "1"],
                "text": "Complete the 1-bit Bitwise OR (|) table:",
                "explanation": "Only 0 | 0 yields 0."
            },
            {
                "type": "truth_table",
                "step": "Step 3/3 - Bitwise XOR (^) Gate",
                "course": {
                    "title": "Bitwise XOR (^)",
                    "theory": "Bitwise '^' outputs 1 when bits DIFFER (used for toggling bits without branching).",
                    "widget": "gate_sim",
                    "example": "x ^ 0 == x (no change); x ^ 1 == ~x (flips bit)."
                },
                "headers": ["A", "B", "A ^ B"],
                "rows": [
                    ["0", "0", None],
                    ["0", "1", None],
                    ["1", "0", None],
                    ["1", "1", None],
                ],
                "answers": ["0", "1", "1", "0"],
                "text": "Complete the 1-bit Bitwise XOR (^) table:",
                "explanation": "Different inputs (0^1, 1^0) give 1; matching inputs give 0."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - 4-Bit Masking (& and |)",
                "course": {
                    "title": "Column-by-Column Bitwise Operations",
                    "theory": "Apply '&' or '|' independently to each bit column of two binary words.",
                    "widget": "bit_weights",
                    "example": "1100 = 12, 1010 = 10."
                },
                "text": "Compute  0b1100 & 0b1010  and  0b1100 | 0b1010  in decimal:",
                "template": "AND = {0}    |    OR = {1}",
                "blanks": [["8"], ["14"]],
                "placeholders": ["AND", "OR"],
                "explanation": "1100 & 1010 = 1000 (8); 1100 | 1010 = 1110 (14)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Left & Right Bit Shifts",
                "course": {
                    "title": "Bit Shifts as Power-of-2 Scaling",
                    "theory": "x << k shifts bits left (multiplies by 2^k); x >> k shifts bits right (floor divides by 2^k).",
                    "widget": "bit_weights",
                    "example": "1 << k == 2^k"
                },
                "text": "Evaluate left shift and right shift on x = 5:",
                "template": "5 << 1 = {0}    |    5 >> 1 = {1}",
                "blanks": [["10"], ["2"]],
                "placeholders": ["left", "right"],
                "explanation": "5 * 2 = 10; floor(5 / 2) = 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Setting & Clearing a Bit",
                "course": {
                    "title": "Single-Bit Manipulation Idioms",
                    "theory": "Set bit k: x | (1 << k). Clear bit k: x & ~(1 << k). Toggle bit k: x ^ (1 << k).",
                    "widget": "bit_weights",
                    "example": "1 << 2 == 0b0100 == 4."
                },
                "text": "Start with x = 0b1001 (9). Set bit 2 (x | (1 << 2)) and clear bit 0 (x & ~1):",
                "template": "Set bit 2 -> {0}    |    Clear bit 0 -> {1}",
                "blanks": [["13"], ["8"]],
                "placeholders": ["set2", "clr0"],
                "explanation": "1001 | 0100 = 1101 (13); 1001 & 1110 = 1000 (8)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - XOR Cancellation Laws",
                "course": {
                    "title": "Algebraic Properties of XOR",
                    "theory": "XOR is associative and commutative, with x ^ x = 0 and x ^ 0 = x.",
                    "widget": "gate_sim",
                    "example": "(a ^ b) ^ a == b (basis of XOR swap and parity checks)."
                },
                "text": "For any integer x = 42, evaluate  x ^ x  and  (x ^ 99) ^ x:",
                "template": "42 ^ 42 = {0}    |    (42 ^ 99) ^ 42 = {1}",
                "blanks": [["0"], ["99"]],
                "placeholders": ["id1", "id2"],
                "explanation": "x ^ x cancels to 0, leaving 0 ^ 99 = 99."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Brian Kernighan's Trick",
                "course": {
                    "title": "Power-of-2 Test: x & (x - 1)",
                    "theory": "Subtracting 1 flips the lowest set bit and all trailing 0s, so x & (x - 1) clears the lowest set bit.",
                    "widget": "bit_weights",
                    "example": "For x > 0: (x & (x - 1)) == 0  <=>  x is a power of 2."
                },
                "text": "Evaluate  16 & 15  and  12 & 11:",
                "template": "16 & 15 = {0}    |    12 & 11 = {1}",
                "blanks": [["0"], ["8"]],
                "placeholders": ["p1", "p2"],
                "explanation": "16 = 10000 & 01111 = 0; 12 = 1100 & 1011 = 1000 (8)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Extracting Bit k",
                "course": {
                    "title": "Bit Extraction Formula",
                    "theory": "(x >> k) & 1 moves bit k into bit position 0 and masks out all higher bits.",
                    "widget": "bit_weights",
                    "example": "Always returns either 0 or 1."
                },
                "text": "For x = 0b10110 (22), extract bit 2 ((x >> 2) & 1) and bit 3 ((x >> 3) & 1):",
                "template": "Bit 2 = {0}    |    Bit 3 = {1}",
                "blanks": [["1"], ["0"]],
                "placeholders": ["b2", "b3"],
                "explanation": "Bits from right (0..4): 0, 1, 1, 0, 1 -> bit 2 is 1, bit 3 is 0."
            },
        ],
    },

    "hex": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Hex Digits A through F",
                "course": {
                    "title": "Base-16 Hexadecimal Alphabet",
                    "theory": "Hexadecimal uses 16 symbols: 0-9 for values 0..9, and A=10, B=11, C=12, D=13, E=14, F=15.",
                    "widget": "bit_weights",
                    "example": "One hex digit encodes exactly 4 bits (1 nibble)."
                },
                "text": "Give the decimal values of hex digits 0xC and 0xF:",
                "template": "0xC = {0}    |    0xF = {1}",
                "blanks": [["12"], ["15"]],
                "placeholders": ["C", "F"],
                "explanation": "A=10, B=11, C=12, D=13, E=14, F=15."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Positional Base-16 Value",
                "course": {
                    "title": "Two-Digit Hex Expansion",
                    "theory": "0x(d1)(d0) = d1 * 16 + d0.",
                    "widget": "bit_weights",
                    "example": "0x10 == 16 (not 10!)."
                },
                "text": "Convert 0x10 and 0xFF into decimal:",
                "template": "0x10 = {0}    |    0xFF = {1}",
                "blanks": [["16"], ["255"]],
                "placeholders": ["10", "FF"],
                "explanation": "1*16 + 0 = 16; 15*16 + 15 = 255."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Nibble to Hex",
                "course": {
                    "title": "4-Bit Binary to Hex Mapping",
                    "theory": "Group binary digits in chunks of 4 from right to left; convert each 4-bit nibble (0..15) to 0..F.",
                    "widget": "bit_weights",
                    "example": "0b1010 = 10 = 0xA; 0b1111 = 15 = 0xF."
                },
                "text": "Convert 4-bit nibbles 0b1010 and 0b1111 into single hex digits (0-F):",
                "template": "0b1010 = 0x{0}    |    0b1111 = 0x{1}",
                "blanks": [["A", "a"], ["F", "f"]],
                "placeholders": ["hex1", "hex2"],
                "explanation": "10 is A and 15 is F."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Mixed Hex to Decimal",
                "course": {
                    "title": "Evaluating 0xXY",
                    "theory": "Multiply high nibble X by 16 and add low nibble Y.",
                    "widget": "bit_weights",
                    "example": "0x2A = 2 * 16 + 10 = 42."
                },
                "text": "Convert 0x1A and 0x20 into decimal:",
                "template": "0x1A = {0}    |    0x20 = {1}",
                "blanks": [["26"], ["32"]],
                "placeholders": ["1A", "20"],
                "explanation": "1*16 + 10 = 26; 2*16 + 0 = 32."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Byte Split into Two Nibbles",
                "course": {
                    "title": "8-Bit Byte to 2 Hex Digits",
                    "theory": "1 byte = 8 bits = 2 hex digits (high nibble = byte >> 4, low nibble = byte & 0xF).",
                    "widget": "bit_weights",
                    "example": "0b1100_0101 -> 12 (C) and 5 -> 0xC5."
                },
                "text": "Convert binary byte 0b1010_0011 into 2 hex digits:",
                "template": "0b10100011 = 0x{0}{1}",
                "blanks": [["A", "a"], ["3"]],
                "placeholders": ["hi", "lo"],
                "explanation": "1010 = 10 (A), 0011 = 3 -> 0xA3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - RGB Color Channels",
                "course": {
                    "title": "24-Bit Hex Color Codes (#RRGGBB)",
                    "theory": "Each color channel (Red, Green, Blue) uses 1 byte (0x00 = 0 to 0xFF = 255).",
                    "widget": "bit_weights",
                    "example": "#FF8000 -> R=255, G=128, B=0."
                },
                "text": "In hex color #80FF00, give the decimal Red and Green channel values:",
                "template": "Red (0x80) = {0}    |    Green (0xFF) = {1}",
                "blanks": [["128"], ["255"]],
                "placeholders": ["R", "G"],
                "explanation": "8 * 16 = 128; 15*16 + 15 = 255."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Decimal to Hexadecimal",
                "course": {
                    "title": "Division by 16",
                    "theory": "Divide N by 16: quotient q gives the 16s digit, remainder r gives the 1s digit.",
                    "widget": "bit_weights",
                    "example": "N = 16 * q + r"
                },
                "text": "Convert decimal 200 into hexadecimal (200 = 12 * 16 + 8):",
                "template": "200 = 0x{0}",
                "blanks": [["C8", "c8"]],
                "placeholders": ["hex"],
                "explanation": "Quotient 12 is C, remainder 8 is 8 -> 0xC8."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Hex Overflow & Carry",
                "course": {
                    "title": "Base-16 Place Values",
                    "theory": "0x100 = 1 * 16^2 = 256; 0x1000 = 16^3 = 4096 (4 KB).",
                    "widget": "bit_weights",
                    "example": "Each additional hex digit multiplies capacity by 16."
                },
                "text": "Evaluate 0xFF + 1 in hex (after 0x) and in decimal:",
                "template": "0xFF + 1 = 0x{0}  =  {1} (dec)",
                "blanks": [["100"], ["256"]],
                "placeholders": ["hex", "dec"],
                "explanation": "255 + 1 = 256 = 0x100."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Hardware Addressing Widths",
                "course": {
                    "title": "Bits per Hex Character",
                    "theory": "Since 16 = 2^4, each hex character encodes 4 bits; a B-bit address requires B / 4 hex characters.",
                    "widget": "bit_weights",
                    "example": "32-bit IPv4 = 8 hex digits; 48-bit MAC = 12 hex digits."
                },
                "text": "How many hex digits represent a 48-bit MAC address and a 64-bit pointer?",
                "template": "48-bit MAC -> {0} hex    |    64-bit ptr -> {1} hex",
                "blanks": [["12"], ["16"]],
                "placeholders": ["MAC", "64b"],
                "explanation": "48 / 4 = 12 hex digits; 64 / 4 = 16 hex digits."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  NEW 4TH SUB-TOPICS (PROGRESSIVE & CHALLENGING)
    # ══════════════════════════════════════════════════════════════

    "sequences": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Arithmetic Progression",
                "course": {
                    "title": "Arithmetic Sequences",
                    "theory": "An arithmetic sequence adds a constant common difference d at each step: u_n = u_0 + n * d.",
                    "widget": "formula_card",
                    "example": "u_{n+1} - u_n = d (constant)"
                },
                "text": "Arithmetic sequence starts at u_0 = 4 with step d = 3. Find u_1 and u_5:",
                "template": "u_1 = {0}    |    u_5 = {1}",
                "blanks": [["7"], ["19"]],
                "placeholders": ["u1", "u5"],
                "explanation": "u_1 = 4 + 3 = 7; u_5 = 4 + 5 * 3 = 19."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Geometric Progression",
                "course": {
                    "title": "Geometric Sequences",
                    "theory": "A geometric sequence multiplies by a constant ratio q at each step: v_n = v_0 * q^n.",
                    "widget": "formula_card",
                    "example": "v_{n+1} / v_n = q (for v_n != 0)"
                },
                "text": "Geometric sequence starts at v_0 = 3 with ratio q = 2. Find v_3 and v_5:",
                "template": "v_3 = {0}    |    v_5 = {1}",
                "blanks": [["24"], ["96"]],
                "placeholders": ["v3", "v5"],
                "explanation": "v_3 = 3 * 2^3 = 24; v_5 = 3 * 2^5 = 96."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Finding the Step / Ratio",
                "course": {
                    "title": "Identifying Sequence Parameters",
                    "theory": "Between indices a and b: arithmetic d = (u_b - u_a) / (b - a); geometric q^(b - a) = v_b / v_a.",
                    "widget": "formula_card",
                    "example": "Check differences first, then ratios."
                },
                "text": "In an arithmetic sequence, u_2 = 11 and u_6 = 27. Find common difference d and u_0:",
                "template": "d = {0}    |    u_0 = {1}",
                "blanks": [["4"], ["3"]],
                "placeholders": ["d", "u0"],
                "explanation": "d = (27 - 11) / (6 - 2) = 16 / 4 = 4; u_0 = 11 - 2*4 = 3."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Arithmetic Partial Sum",
                "course": {
                    "title": "Sum of Arithmetic Terms",
                    "theory": "Sum of N terms = N * (first_term + last_term) / 2.",
                    "widget": "formula_card",
                    "example": "Average of first and last terms multiplied by term count."
                },
                "text": "Compute the sum of the first 10 odd positive integers (1 + 3 + ... + 19):",
                "template": "Sum = 10 * (1 + 19) / 2 = {0}",
                "blanks": [["100"]],
                "placeholders": ["Sum"],
                "explanation": "10 * 20 / 2 = 100 (the sum of the first n odd numbers is always n^2)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Finite Geometric Series",
                "course": {
                    "title": "Finite Geometric Sum",
                    "theory": "For q != 1: 1 + q + q^2 + ... + q^n = (q^(n+1) - 1) / (q - 1).",
                    "widget": "formula_card",
                    "example": "Binary all-ones: 1 + 2 + 4 + ... + 2^n = 2^(n+1) - 1."
                },
                "text": "Evaluate  1 + 3 + 9 + 27 + 81  using (3^5 - 1) / (3 - 1):",
                "template": "Sum = (243 - 1) / 2 = {0}",
                "blanks": [["121"]],
                "placeholders": ["Sum"],
                "explanation": "242 / 2 = 121."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Linear Recurrence u_{n+1} = a*u_n + b",
                "course": {
                    "title": "First-Order Affine Recurrence",
                    "theory": "Iterate step-by-step from u_0, or shift by the fixed point L = b / (1 - a).",
                    "widget": "formula_card",
                    "example": "Fixed point satisfies L = a*L + b."
                },
                "text": "Given  u_0 = 1  and  u_{n+1} = 2*u_n + 3, compute u_2 and u_3:",
                "template": "u_2 = {0}    |    u_3 = {1}",
                "blanks": [["13"], ["29"]],
                "placeholders": ["u2", "u3"],
                "explanation": "u_1 = 5, u_2 = 2(5) + 3 = 13, u_3 = 2(13) + 3 = 29."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Infinite Convergent Geometric Series",
                "course": {
                    "title": "Infinite Geometric Series (|q| < 1)",
                    "theory": "When |q| < 1, sum_{k=0}^{inf} a * q^k = a / (1 - q).",
                    "widget": "formula_card",
                    "example": "1 + 1/2 + 1/4 + 1/8 + ... = 2."
                },
                "text": "Compute the infinite sum  6 + 2 + 2/3 + 2/9 + ...  (a = 6, q = 1/3):",
                "template": "S_inf = 6 / (1 - 1/3) = {0}",
                "blanks": [["9"]],
                "placeholders": ["S"],
                "explanation": "6 / (2/3) = 6 * 3 / 2 = 9."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Telescoping Series",
                "course": {
                    "title": "Telescoping Partial Fractions",
                    "theory": "1 / (k(k + 1)) = 1/k - 1/(k + 1), causing intermediate terms to cancel in pairs.",
                    "widget": "formula_card",
                    "example": "sum_{k=1}^{n} 1/(k(k+1)) = 1 - 1/(n + 1) = n / (n + 1)."
                },
                "text": "Evaluate  1/(1*2) + 1/(2*3) + ... + 1/(9*10)  as a fraction:",
                "template": "Sum = 1 - 1/10 = {0}",
                "blanks": [["9/10", "0.9"]],
                "placeholders": ["frac"],
                "explanation": "All middle terms cancel, leaving 1 - 1/10 = 9/10."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Second-Order Characteristic Roots",
                "course": {
                    "title": "Linear Homogeneous Recurrence",
                    "theory": "For u_{n+2} - S*u_{n+1} + P*u_n = 0, solve characteristic equation r^2 - S*r + P = 0.",
                    "widget": "formula_card",
                    "example": "Distinct roots r1, r2 give u_n = A*r1^n + B*r2^n."
                },
                "text": "Find both characteristic roots of  u_{n+2} - 5*u_{n+1} + 6*u_n = 0:",
                "template": "r_1 = {0}    |    r_2 = {1}",
                "blanks": [["2", "3"], ["3", "2"]],
                "placeholders": ["r1", "r2"],
                "explanation": "r^2 - 5r + 6 = (r - 2)(r - 3) = 0 -> roots 2 and 3."
            },
        ],
    },

    "vectors": {
        "Beginner": [
            {
                "type": "geometry_fill",
                "step": "Step 1/3 - Vector Components & Addition",
                "course": {
                    "title": "2D Vector Addition",
                    "theory": "Add vectors component-wise: (x1, y1) + (x2, y2) = (x1 + x2, y1 + y2).",
                    "widget": "formula_card",
                    "example": "Tip-to-tail geometric translation in the plane."
                },
                "shape": "right_triangle",
                "labels": ["u = (2, -1)", "v = (3, 5)"],
                "text": "Given  u = (2, -1)  and  v = (3, 5), find u + v:",
                "template": "u + v = ({0}, {1})",
                "blanks": [["5"], ["4"]],
                "placeholders": ["x", "y"],
                "explanation": "(2 + 3, -1 + 5) = (5, 4)."
            },
            {
                "type": "geometry_fill",
                "step": "Step 2/3 - Euclidean Norm (Magnitude)",
                "course": {
                    "title": "Vector Magnitude ||v||",
                    "theory": "By Pythagoras, the length of v = (x, y) is ||v|| = sqrt(x^2 + y^2).",
                    "widget": "formula_card",
                    "example": "A unit vector has ||v|| = 1."
                },
                "shape": "right_triangle",
                "labels": ["x = 6", "y = 8", "||v|| = ?"],
                "text": "Compute ||v||^2 and the magnitude ||v|| for  v = (6, -8):",
                "template": "||v||^2 = {0}    =>    ||v|| = {1}",
                "blanks": [["100"], ["10"]],
                "placeholders": ["norm2", "norm"],
                "explanation": "6^2 + (-8)^2 = 36 + 64 = 100 => ||v|| = 10."
            },
            {
                "type": "geometry_fill",
                "step": "Step 3/3 - Displacement Vector AB",
                "course": {
                    "title": "Vector Between Two Points",
                    "theory": "From A(x_A, y_A) to B(x_B, y_B): vector AB = (x_B - x_A, y_B - y_A) ('Head minus Tail').",
                    "widget": "formula_card",
                    "example": "BA = -AB."
                },
                "shape": "triangle",
                "labels": ["A(1, 4)", "B(6, 1)"],
                "text": "Find the components of vector AB from A(1, 4) to B(6, 1):",
                "template": "AB = ({0}, {1})",
                "blanks": [["5"], ["-3"]],
                "placeholders": ["dx", "dy"],
                "explanation": "(6 - 1, 1 - 4) = (5, -3)."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Dot Product (Scalar Product)",
                "course": {
                    "title": "2D Dot Product",
                    "theory": "u . v = x1*x2 + y1*y2 = ||u|| * ||v|| * cos(theta).",
                    "widget": "formula_card",
                    "example": "Measures alignment between two vectors."
                },
                "text": "Compute the dot product  u . v  for  u = (4, -2)  and  v = (3, 5):",
                "template": "u . v = 4(3) + (-2)(5) = {0}",
                "blanks": [["2"]],
                "placeholders": ["dot"],
                "explanation": "12 - 10 = 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Orthogonality Condition",
                "course": {
                    "title": "Perpendicular Vectors (u ⊥ v)",
                    "theory": "Two non-zero vectors are perpendicular (90 deg) if and only if u . v = 0.",
                    "widget": "formula_card",
                    "example": "Rotating (a, b) by 90 deg gives (-b, a), since a(-b) + ba = 0."
                },
                "text": "Find k so that  u = (3, 4)  and  v = (8, k)  are orthogonal (u . v = 0):",
                "template": "24 + 4k = 0    =>    k = {0}",
                "blanks": [["-6"]],
                "placeholders": ["k"],
                "explanation": "3*8 + 4*k = 0  =>  4k = -24  =>  k = -6."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - 2D Determinant & Collinearity",
                "course": {
                    "title": "2D Cross-Product / Collinearity",
                    "theory": "det(u, v) = x1*y2 - y1*x2. Vectors u and v are collinear (parallel) iff det(u, v) = 0.",
                    "widget": "matrix_rule",
                    "example": "|det(u, v)| equals the area of the spanned parallelogram."
                },
                "text": "Find m so that  u = (2, 5)  and  v = (6, m)  are collinear:",
                "template": "2*m - 5*6 = 0    =>    m = {0}",
                "blanks": [["15"]],
                "placeholders": ["m"],
                "explanation": "2m = 30 => m = 15 (v = 3u)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Orthogonal Projection Scalar",
                "course": {
                    "title": "Scalar Projection onto a Unit Vector",
                    "theory": "The signed length of u projected onto unit vector e (||e|| = 1) is simply u . e.",
                    "widget": "formula_card",
                    "example": "General projection onto v: (u . v) / ||v||."
                },
                "text": "Project  u = (7, 4)  onto  v = (3, 4)  (||v|| = 5): compute u . v and (u . v) / ||v||:",
                "template": "u . v = {0}    |    proj = {1}",
                "blanks": [["37"], ["37/5", "7.4"]],
                "placeholders": ["dot", "proj"],
                "explanation": "u . v = 21 + 16 = 37; divide by ||v|| = 5 -> 37/5."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Triangle Area via Determinant",
                "course": {
                    "title": "Determinant Area Formula",
                    "theory": "Area of triangle OAB = (1/2) * |x_A * y_B - y_A * x_B|.",
                    "widget": "matrix_rule",
                    "example": "Half of the parallelogram area |det(OA, OB)|."
                },
                "text": "Find the area of triangle OAB with O(0,0), A(4, 1), and B(2, 7):",
                "template": "Area = 0.5 * |4*7 - 1*2| = {0}",
                "blanks": [["13"]],
                "placeholders": ["Area"],
                "explanation": "0.5 * |28 - 2| = 26 / 2 = 13."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Polarization Identity",
                "course": {
                    "title": "Expanding ||u + v||^2",
                    "theory": "||u + v||^2 = ||u||^2 + 2(u . v) + ||v||^2.",
                    "widget": "formula_card",
                    "example": "Reduces to Pythagoras when u . v = 0."
                },
                "text": "If ||u|| = 3, ||v|| = 4, and u . v = -2, compute ||u + v||^2:",
                "template": "||u + v||^2 = 9 + 2(-2) + 16 = {0}",
                "blanks": [["21"]],
                "placeholders": ["norm2"],
                "explanation": "9 - 4 + 16 = 21."
            },
        ],
    },

    "sets": {
        "Beginner": [
            {
                "type": "prob_grid",
                "step": "Step 1/3 - Set Intersection (A ∩ B)",
                "course": {
                    "title": "Set Intersection (A ∩ B)",
                    "theory": "x in (A ∩ B) iff x belongs to BOTH A and B simultaneously.",
                    "widget": "formula_card",
                    "example": "Disjoint sets have A ∩ B = ∅."
                },
                "outcomes": ["1", "2", "3", "4", "5", "6"],
                "favorable": [1, 3],
                "text": "Let A = {1, 2, 3, 4} and B = {2, 4, 6}. Select A ∩ B, then give |A ∩ B|:",
                "template": "|A intersect B| = {0}",
                "blanks": [["2"]],
                "placeholders": ["size"],
                "explanation": "Common elements are {2, 4}, so cardinality is 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Union Cardinality",
                "course": {
                    "title": "Inclusion-Exclusion for Two Sets",
                    "theory": "|A ∪ B| = |A| + |B| - |A ∩ B|.",
                    "widget": "formula_card",
                    "example": "Subtract |A ∩ B| so shared elements are counted once."
                },
                "text": "Given |A| = 12, |B| = 9, and |A intersect B| = 4, find |A union B|:",
                "template": "|A union B| = 12 + 9 - 4 = {0}",
                "blanks": [["17"]],
                "placeholders": ["size"],
                "explanation": "21 - 4 = 17."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Set Difference (A \\ B)",
                "course": {
                    "title": "Relative Complement A \\ B",
                    "theory": "A \\ B contains elements in A that are NOT in B: |A \\ B| = |A| - |A ∩ B|.",
                    "widget": "formula_card",
                    "example": "In general A \\ B != B \\ A."
                },
                "text": "If |A| = 15, |B| = 10, and |A intersect B| = 6, find |A \\ B| and |B \\ A|:",
                "template": "|A \\ B| = {0}    |    |B \\ A| = {1}",
                "blanks": [["9"], ["4"]],
                "placeholders": ["A-B", "B-A"],
                "explanation": "15 - 6 = 9; 10 - 6 = 4."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Power Set Size |P(A)|",
                "course": {
                    "title": "Power Set P(A)",
                    "theory": "The power set P(A) is the set of all subsets of A (including ∅ and A), with |P(A)| = 2^|A|.",
                    "widget": "bit_weights",
                    "example": "Adding 1 element doubles the number of subsets."
                },
                "text": "If |A| = 4, find |P(A)| and the number of PROPER subsets (excluding A itself):",
                "template": "|P(A)| = {0}    |    Proper subsets = {1}",
                "blanks": [["16"], ["15"]],
                "placeholders": ["2^4", "2^4-1"],
                "explanation": "2^4 = 16 subsets total; 16 - 1 = 15 proper subsets."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Cartesian Product |A x B|",
                "course": {
                    "title": "Cartesian Product A x B",
                    "theory": "A x B = {(a, b) : a in A, b in B} has cardinality |A x B| = |A| * |B|.",
                    "widget": "formula_card",
                    "example": "Models 2D coordinate grids and relational database joins."
                },
                "text": "If |A| = 5 and |B| = 7, find |A x B| and |A x A|:",
                "template": "|A x B| = {0}    |    |A x A| = {1}",
                "blanks": [["35"], ["25"]],
                "placeholders": ["AxB", "AxA"],
                "explanation": "5 * 7 = 35; 5 * 5 = 25."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Symmetric Difference (A Δ B)",
                "course": {
                    "title": "Symmetric Difference A Δ B",
                    "theory": "A Δ B = (A \\ B) ∪ (B \\ A) = (A ∪ B) \\ (A ∩ B): elements in A or B, but NOT both.",
                    "widget": "gate_sim",
                    "example": "Set-theoretic analogue of Boolean XOR."
                },
                "text": "Given |A| = 10, |B| = 8, and |A intersect B| = 3, compute |A Δ B|:",
                "template": "|A Δ B| = |A| + |B| - 2|A intersect B| = {0}",
                "blanks": [["12"]],
                "placeholders": ["sym"],
                "explanation": "10 + 8 - 2(3) = 12."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Three-Set Inclusion-Exclusion",
                "course": {
                    "title": "3-Set Inclusion-Exclusion",
                    "theory": "|A ∪ B ∪ C| = |A| + |B| + |C| - |A∩B| - |A∩C| - |B∩C| + |A∩B∩C|.",
                    "widget": "formula_card",
                    "example": "Alternating signs: +singles - pairs + triple."
                },
                "text": "Multiples of 2, 3, or 5 in {1..30}: |A|=15, |B|=10, |C|=6, pairs=5, 3, 2, triple=1. Find |A union B union C|:",
                "template": "15 + 10 + 6 - (5 + 3 + 2) + 1 = {0}",
                "blanks": [["22"]],
                "placeholders": ["tot"],
                "explanation": "31 - 10 + 1 = 22 integers in 1..30 are divisible by 2, 3, or 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Counting Functions & Bijections",
                "course": {
                    "title": "Functions Between Finite Sets",
                    "theory": "From |A| = m to |B| = n: total functions = n^m; bijections (when m = n) = n!.",
                    "widget": "formula_card",
                    "example": "Each of the m inputs independently picks among n outputs."
                },
                "text": "For |A| = 3 and |B| = 3, count all functions A -> B and all bijections A -> B:",
                "template": "All functions = {0}    |    Bijections = {1}",
                "blanks": [["27"], ["6"]],
                "placeholders": ["3^3", "3!"],
                "explanation": "3^3 = 27 total functions; 3! = 6 one-to-one correspondences."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Equivalence Classes",
                "course": {
                    "title": "Partitions & Modular Equivalence",
                    "theory": "Equivalence relation 'a ≡ b (mod m)' partitions integers into m disjoint residue classes {0, 1, ..., m-1}.",
                    "widget": "formula_card",
                    "example": "Every integer belongs to exactly one equivalence class."
                },
                "text": "How many equivalence classes exist modulo 7, and which class (0..6) contains 50?",
                "template": "Classes = {0}    |    50 mod 7 = {1}",
                "blanks": [["7"], ["1"]],
                "placeholders": ["cnt", "cls"],
                "explanation": "7 residue classes (0..6); 50 = 7*7 + 1 -> class 1."
            },
        ],
    },

    "expectation": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Expected Value E[X]",
                "course": {
                    "title": "Discrete Expected Value E[X]",
                    "theory": "E[X] = sum_i x_i * P(X = x_i): the probability-weighted average outcome.",
                    "widget": "formula_card",
                    "example": "Long-run mean over infinitely many independent trials."
                },
                "text": "Game pays $10 with prob 0.3 and $0 with prob 0.7. Compute E[X]:",
                "template": "E[X] = 10(0.3) + 0(0.7) = {0}",
                "blanks": [["3", "3.0"]],
                "placeholders": ["E[X]"],
                "explanation": "10 * 0.3 = 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Fair Die Expected Value",
                "course": {
                    "title": "Uniform Discrete Mean",
                    "theory": "For uniform integers {a, a+1, ..., b}, E[X] = (a + b) / 2 by symmetry.",
                    "widget": "formula_card",
                    "example": "E[X] need not be one of the possible roll outcomes."
                },
                "text": "Compute E[X] for one fair 6-sided die, and E[X + Y] for two fair dice:",
                "template": "1 die: E[X] = {0}    |    2 dice: E[X + Y] = {1}",
                "blanks": [["3.5", "7/2"], ["7"]],
                "placeholders": ["E1", "E2"],
                "explanation": "(1 + 6)/2 = 3.5; by linearity, 3.5 + 3.5 = 7."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Bernoulli Trial Mean",
                "course": {
                    "title": "Bernoulli(p) Distribution",
                    "theory": "If X = 1 with probability p and X = 0 with probability 1 - p, then E[X] = p.",
                    "widget": "formula_card",
                    "example": "Indicator random variables bridge counting and expectation."
                },
                "text": "A biased coin lands Heads (X = 1) with p = 0.65. Find E[X] and E[4X]:",
                "template": "E[X] = {0}    |    E[4X] = {1}",
                "blanks": [["0.65", ".65"], ["2.6", "2.60"]],
                "placeholders": ["EX", "E4X"],
                "explanation": "E[X] = 0.65; E[4X] = 4 * 0.65 = 2.6."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Linearity of Expectation",
                "course": {
                    "title": "Linearity: E[aX + bY + c]",
                    "theory": "E[aX + bY + c] = a*E[X] + b*E[Y] + c ALWAYS holds, even when X and Y are dependent!",
                    "widget": "formula_card",
                    "example": "No independence assumption is needed for E[X + Y]."
                },
                "text": "Given E[X] = 4 and E[Y] = -1, compute E[3X - 2Y + 5]:",
                "template": "E[3X - 2Y + 5] = 3(4) - 2(-1) + 5 = {0}",
                "blanks": [["19"]],
                "placeholders": ["val"],
                "explanation": "12 + 2 + 5 = 19."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Binomial Mean E[Bin(n, p)]",
                "course": {
                    "title": "Binomial Expected Value",
                    "theory": "For X ~ Binomial(n, p) (sum of n Bernoulli(p) trials), E[X] = n * p.",
                    "widget": "formula_card",
                    "example": "Linearity sums p across all n trials."
                },
                "text": "Roll a fair die 30 times; let X = number of 6s rolled. Find E[X]:",
                "template": "E[X] = 30 * (1/6) = {0}",
                "blanks": [["5"]],
                "placeholders": ["EX"],
                "explanation": "30 / 6 = 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Fair Game Break-Even",
                "course": {
                    "title": "Zero-Sum / Fair Game Condition",
                    "theory": "A game with entry fee c is fair iff E[Net Gain] = E[Payout] - c = 0.",
                    "widget": "formula_card",
                    "example": "Positive E[Net] favors player; negative favors house."
                },
                "text": "A raffle pays $20 with prob 1/4 and $4 with prob 3/4. What ticket price c makes the game fair?",
                "template": "Fair price c = {0}",
                "blanks": [["8"]],
                "placeholders": ["c"],
                "explanation": "20*(1/4) + 4*(3/4) = 5 + 3 = 8."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Variance via Koenig-Huygens",
                "course": {
                    "title": "Variance Formula Var(X)",
                    "theory": "Var(X) = E[(X - mu)^2] = E[X^2] - (E[X])^2, and standard deviation sigma = sqrt(Var(X)).",
                    "widget": "formula_card",
                    "example": "Always non-negative: Var(X) >= 0."
                },
                "text": "X takes values -1 and +3 with prob 0.5 each (so E[X] = 1). Find E[X^2] and Var(X):",
                "template": "E[X^2] = {0}    |    Var(X) = {1}",
                "blanks": [["5"], ["4"]],
                "placeholders": ["EX2", "Var"],
                "explanation": "E[X^2] = 0.5(1) + 0.5(9) = 5; Var(X) = 5 - 1^2 = 4."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Variance Scaling Var(aX + b)",
                "course": {
                    "title": "Affine Transformation of Variance",
                    "theory": "Shifting by +b does not change spread, while scaling by a multiplies variance by a^2: Var(aX + b) = a^2 * Var(X).",
                    "widget": "formula_card",
                    "example": "sigma(aX + b) = |a| * sigma(X)."
                },
                "text": "If Var(X) = 3, compute Var(2X + 10) and Var(-3X):",
                "template": "Var(2X + 10) = {0}    |    Var(-3X) = {1}",
                "blanks": [["12"], ["27"]],
                "placeholders": ["v1", "v2"],
                "explanation": "2^2 * 3 = 12; (-3)^2 * 3 = 9 * 3 = 27."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Geometric Waiting Time",
                "course": {
                    "title": "Geometric Distribution Mean",
                    "theory": "If each independent trial succeeds with probability p, the expected trials until the first success is E[T] = 1 / p.",
                    "widget": "formula_card",
                    "example": "Memoryless property of discrete waiting times."
                },
                "text": "Expected coin flips until first Heads (p = 0.5), and expected die rolls until first 6 (p = 1/6):",
                "template": "Coin flips = {0}    |    Die rolls = {1}",
                "blanks": [["2"], ["6"]],
                "placeholders": ["coin", "die"],
                "explanation": "1 / 0.5 = 2 flips; 1 / (1/6) = 6 rolls."
            },
        ],
    },

    "algorithms": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Linear Search Operations",
                "course": {
                    "title": "Linear Scan O(n)",
                    "theory": "Searching an unsorted array of n elements checks up to n items in the worst case.",
                    "widget": "py_sandbox",
                    "example": "Doubling n doubles worst-case comparisons."
                },
                "text": "In an unsorted list of 64 items, state best-case and worst-case comparisons for linear search:",
                "template": "Best = {0}    |    Worst = {1}",
                "blanks": [["1"], ["64"]],
                "placeholders": ["best", "worst"],
                "explanation": "Found at index 0 in 1 check; absent/last takes all 64 checks."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Binary Search Halving",
                "course": {
                    "title": "Binary Search O(log_2 n)",
                    "theory": "On a SORTED array of size 2^k, each comparison halves the search interval, taking at most k + 1 checks.",
                    "widget": "py_sandbox",
                    "example": "1024 = 2^10 items take ~10 steps instead of 1024!"
                },
                "text": "How many halvings reduce 1024 items down to 1, and 64 items down to 1?",
                "template": "log2(1024) = {0}    |    log2(64) = {1}",
                "blanks": [["10"], ["6"]],
                "placeholders": ["1024", "64"],
                "explanation": "2^10 = 1024 -> 10; 2^6 = 64 -> 6."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Two-Pointer Array Reversal",
                "course": {
                    "title": "In-Place O(1) Space Swaps",
                    "theory": "Swapping L[i] with L[n - 1 - i] reverses a list of length n in floor(n / 2) swaps.",
                    "widget": "py_sandbox",
                    "example": "Runs in O(n) time and O(1) auxiliary memory."
                },
                "text": "How many element swaps reverse an array of length 10 and length 11?",
                "template": "len 10 -> {0} swaps    |    len 11 -> {1} swaps",
                "blanks": [["5"], ["5"]],
                "placeholders": ["n10", "n11"],
                "explanation": "floor(10/2) = 5; floor(11/2) = 5 (middle element stays put)."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Nested Loop Operation Count",
                "course": {
                    "title": "Quadratic Loops O(n^2)",
                    "theory": "Outer loop n times * inner loop n times = n^2 iterations; triangular inner loop (j < i) = n(n - 1)/2.",
                    "widget": "py_sandbox",
                    "example": "Selection sort and insertion sort perform O(n^2) comparisons."
                },
                "text": "For n = 10, count iterations of 'for i in range(n): for j in range(i):':",
                "template": "Pairs (j < i) = 10 * 9 / 2 = {0}",
                "blanks": [["45"]],
                "placeholders": ["cnt"],
                "explanation": "0 + 1 + 2 + ... + 9 = 45."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Prefix Sums Range Query",
                "course": {
                    "title": "Prefix Sum Array O(1) Queries",
                    "theory": "With P[0] = 0 and P[k] = a[0] + ... + a[k-1], any subarray sum a[l..r] = P[r + 1] - P[l] in O(1).",
                    "widget": "py_sandbox",
                    "example": "Precomputes in O(n) to answer range sums instantaneously."
                },
                "text": "Given array [3, 1, 4, 2, 5], prefix sums P = [0, 3, 4, 8, 10, 15]. Compute sum of indices 1..3:",
                "template": "P[4] - P[1] = 10 - 3 = {0}",
                "blanks": [["7"]],
                "placeholders": ["sum"],
                "explanation": "1 + 4 + 2 = 7 = P[4] - P[1]."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Greedy Coin Change",
                "course": {
                    "title": "Canonical Greedy Strategy",
                    "theory": "With standard denominations {25, 10, 5, 1}, repeatedly picking the largest coin <= remainder minimizes coin count.",
                    "widget": "py_sandbox",
                    "example": "Greedy is optimal for canonical coin systems."
                },
                "text": "Make 41 cents using coins {25, 10, 5, 1}: how many coins total (25 + 10 + 5 + 1)?",
                "template": "Minimum coins = {0}",
                "blanks": [["4"]],
                "placeholders": ["cnt"],
                "explanation": "25 + 10 + 5 + 1 = 41 uses 4 coins."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Merge Sort Divide & Conquer",
                "course": {
                    "title": "Merge Sort Recurrence T(n) = 2T(n/2) + n",
                    "theory": "Splitting into 2 halves log_2(n) times with O(n) merge work per level yields O(n log_2 n).",
                    "widget": "py_sandbox",
                    "example": "Exact work at depth k: n * log_2(n) for n = 2^k."
                },
                "text": "Evaluate  n * log2(n)  for  n = 8  and  n = 16:",
                "template": "n = 8 -> {0}    |    n = 16 -> {1}",
                "blanks": [["24"], ["64"]],
                "placeholders": ["n8", "n16"],
                "explanation": "8 * 3 = 24; 16 * 4 = 64."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - 0-1 Knapsack Dynamic Programming",
                "course": {
                    "title": "0-1 Knapsack Optimal Value",
                    "theory": "With capacity W, choose subset of items (weight w_i, value v_i) maximizing sum(v_i) subject to sum(w_i) <= W.",
                    "widget": "py_sandbox",
                    "example": "Greedy by value/weight can fail when items cannot be split."
                },
                "text": "Capacity W = 5. Items: A(w=2, v=6), B(w=3, v=8), C(w=4, v=11). Find max total value:",
                "template": "Max value = {0}",
                "blanks": [["14"]],
                "placeholders": ["val"],
                "explanation": "Taking A + B uses weight 2 + 3 = 5 and achieves value 6 + 8 = 14 (> 11)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Complete Graph & Tree Edges",
                "course": {
                    "title": "Graph Edge Bounds",
                    "theory": "A connected tree on V vertices has V - 1 edges; a simple undirected graph has at most V(V - 1)/2 edges.",
                    "widget": "py_sandbox",
                    "example": "Adding any edge to a tree creates a unique cycle."
                },
                "text": "For V = 6 vertices, give the edge count of a spanning tree and of a complete graph K_6:",
                "template": "Tree edges = {0}    |    K_6 edges = {1}",
                "blanks": [["5"], ["15"]],
                "placeholders": ["tree", "K6"],
                "explanation": "6 - 1 = 5 tree edges; 6*5/2 = 15 complete graph edges."
            },
        ],
    },

    "bitmasks": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Building Single-Bit Masks",
                "course": {
                    "title": "Bitmask Shifting (1 << k)",
                    "theory": "1 << k creates a mask with ONLY bit k (0-indexed from right) set to 1, equal to 2^k.",
                    "widget": "bit_weights",
                    "example": "Bit 0 = 1, Bit 1 = 2, Bit 2 = 4, Bit 3 = 8."
                },
                "text": "Compute the decimal values of masks  (1 << 3)  and  (1 << 5):",
                "template": "1 << 3 = {0}    |    1 << 5 = {1}",
                "blanks": [["8"], ["32"]],
                "placeholders": ["m3", "m5"],
                "explanation": "2^3 = 8 and 2^5 = 32."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Combining Flags with OR",
                "course": {
                    "title": "Permission Bitmasks (r=4, w=2, x=1)",
                    "theory": "Unix file permissions pack Read(4), Write(2), Execute(1) into a single octal digit via bitwise OR.",
                    "widget": "bit_weights",
                    "example": "rwx = 4 | 2 | 1 = 7; r-x = 4 | 1 = 5."
                },
                "text": "Compute Unix permission digits for  rw- (4 | 2)  and  rwx (4 | 2 | 1):",
                "template": "rw- = {0}    |    rwx = {1}",
                "blanks": [["6"], ["7"]],
                "placeholders": ["rw", "rwx"],
                "explanation": "4 + 2 = 6; 4 + 2 + 1 = 7."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Low-Byte Mask (& 0xFF)",
                "course": {
                    "title": "Extracting the Lowest 8 Bits",
                    "theory": "x & 0xFF (x & 255) keeps the lowest 8 bits and clears all upper bits (= x mod 256).",
                    "widget": "bit_weights",
                    "example": "0x1234 & 0xFF == 0x34 (52)."
                },
                "text": "Evaluate  0x1A5 & 0xFF  in hex (after 0x) and  300 & 255  in decimal:",
                "template": "0x1A5 & 0xFF = 0x{0}    |    300 & 255 = {1}",
                "blanks": [["A5", "a5"], ["44"]],
                "placeholders": ["hex", "dec"],
                "explanation": "Lowest byte of 0x1A5 is 0xA5; 300 - 256 = 44."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Toggling Flags with XOR",
                "course": {
                    "title": "Inverting Selected Bits",
                    "theory": "x ^ mask flips every bit where mask has a 1, leaving bits where mask has 0 untouched.",
                    "widget": "bit_weights",
                    "example": "x ^ 0xFF inverts all 8 bits of a byte."
                },
                "text": "Evaluate  0b1010 ^ 0b1111  (in decimal) and  7 ^ 7:",
                "template": "0b1010 ^ 0b1111 = {0}    |    7 ^ 7 = {1}",
                "blanks": [["5"], ["0"]],
                "placeholders": ["xor1", "xor2"],
                "explanation": "1010 ^ 1111 = 0101 (5); any value XOR itself is 0."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Subset Bitmask Encoding",
                "course": {
                    "title": "Representing Subsets as Integers",
                    "theory": "For set {A, B, C, D} (bits 0, 1, 2, 3), subset {A, C} corresponds to 2^0 + 2^2 = 5.",
                    "widget": "bit_weights",
                    "example": "Union of subsets = mask1 | mask2; Intersection = mask1 & mask2."
                },
                "text": "For {A=1, B=2, C=4, D=8}, give the integer mask for {B, D} and for {A, B, C, D}:",
                "template": "{B, D} = {0}    |    {A, B, C, D} = {1}",
                "blanks": [["10"], ["15"]],
                "placeholders": ["BD", "all"],
                "explanation": "2 + 8 = 10; 1 + 2 + 4 + 8 = 15."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Isolating the Lowest Set Bit",
                "course": {
                    "title": "Two's Complement Trick: x & (-x)",
                    "theory": "x & (-x) isolates the lowest '1' bit of x (used in Fenwick / Binary Indexed Trees).",
                    "widget": "bit_weights",
                    "example": "For x = 12 (0b1100), -x = ...11110100, so x & (-x) = 4 (0b0100)."
                },
                "text": "Find the lowest set bit value  x & (-x)  for x = 12 (0b1100) and x = 40 (0b101000):",
                "template": "12 & (-12) = {0}    |    40 & (-40) = {1}",
                "blanks": [["4"], ["8"]],
                "placeholders": ["lsb12", "lsb40"],
                "explanation": "12 = 8 + 4 (lowest bit 4); 40 = 32 + 8 (lowest bit 8)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Extracting RGB Channels via Shifts",
                "course": {
                    "title": "Packing & Unpacking 24-Bit Fields",
                    "theory": "In 0xRRGGBB: Red = (rgb >> 16) & 0xFF, Green = (rgb >> 8) & 0xFF, Blue = rgb & 0xFF.",
                    "widget": "bit_weights",
                    "example": "Each byte shifts by a multiple of 8 bits."
                },
                "text": "Given  rgb = 0x102030, extract decimal Red ((rgb >> 16) & 0xFF) and Green ((rgb >> 8) & 0xFF):",
                "template": "Red = {0}    |    Green = {1}",
                "blanks": [["16"], ["32"]],
                "placeholders": ["R", "G"],
                "explanation": "0x10 = 16; 0x20 = 32."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Popcount (Hamming Weight)",
                "course": {
                    "title": "Counting Set Bits (Popcount)",
                    "theory": "Hamming weight counts how many '1' bits appear in binary (2^n - 1 has n set bits).",
                    "widget": "bit_weights",
                    "example": "Hamming distance(a, b) = popcount(a ^ b)."
                },
                "text": "Find popcount(255) and Hamming distance popcount(0b1010 ^ 0b0110):",
                "template": "popcount(255) = {0}    |    Hamming dist = {1}",
                "blanks": [["8"], ["2"]],
                "placeholders": ["pop", "dist"],
                "explanation": "255 = 0b11111111 (8 ones); 1010 ^ 0110 = 1100 (2 differing bits)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - IPv4 Subnet Host Count",
                "course": {
                    "title": "CIDR Subnet Masks (/24, /28)",
                    "theory": "A /k mask on a 32-bit IPv4 address leaves (32 - k) host bits, giving 2^(32 - k) total addresses.",
                    "widget": "bit_weights",
                    "example": "/24 leaves 8 host bits -> 2^8 = 256 addresses."
                },
                "text": "How many total IPv4 addresses exist in a /28 subnet and in a /26 subnet?",
                "template": "/28 -> {0} IPs    |    /26 -> {1} IPs",
                "blanks": [["16"], ["64"]],
                "placeholders": ["/28", "/26"],
                "explanation": "/28 has 32 - 28 = 4 host bits (2^4 = 16); /26 has 6 host bits (2^6 = 64)."
            },
        ],
    },


    # ══════════════════════════════════════════════════════════════
    #  NEW TOPICS: SEQUENCES (sub-topic keys for new subject)
    # ══════════════════════════════════════════════════════════════

    "seq_arith": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - General term of an AS",
                "course": {
                    "title": "Arithmetic sequence",
                    "theory": "An arithmetic sequence with first term u_0 and common difference d satisfies u_n = u_0 + n*d.",
                    "widget": "formula_card",
                    "example": "u_1 - u_0 = u_2 - u_1 = d (constant)."
                },
                "text": "Arithmetic sequence: u_0 = 2, d = 5. Compute u_1 and u_4:",
                "template": "u_1 = {0}    |    u_4 = {1}",
                "blanks": [["7"], ["22"]],
                "placeholders": ["u1", "u4"],
                "explanation": "u_1 = 2+5 = 7; u_4 = 2 + 4*5 = 22."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Find the common difference",
                "course": {
                    "title": "Identify d in an AS",
                    "theory": "The common difference d = u_{n+1} - u_n is the same between any two consecutive terms.",
                    "widget": "formula_card",
                    "example": "d = (u_b - u_a) / (b - a)."
                },
                "text": "Sequence: 3, 7, 11, 15, … Find d and the term u_6:",
                "template": "d = {0}    |    u_6 = {1}",
                "blanks": [["4"], ["27"]],
                "placeholders": ["d", "u6"],
                "explanation": "d = 7-3 = 4; u_6 = 3 + 6*4 = 27."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Sum of the first n terms",
                "course": {
                    "title": "Arithmetic sum",
                    "theory": "S_n = n * (u_0 + u_{n-1}) / 2 = n * (first + last) / 2.",
                    "widget": "formula_card",
                    "example": "1 + 2 + ... + n = n(n+1)/2."
                },
                "text": "AS: u_0 = 1, d = 2 (odd numbers). Compute S_5 = 1+3+5+7+9:",
                "template": "S_5 = 5 * (1 + 9) / 2 = {0}",
                "blanks": [["25"]],
                "placeholders": ["S5"],
                "explanation": "5 * 10 / 2 = 25. The sum of the first n odd numbers is always n^2."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - AS indexed from 1",
                "course": {
                    "title": "Sequence indexed from 1",
                    "theory": "When the sequence starts at n=1: u_n = u_1 + (n-1)*d.",
                    "widget": "formula_card",
                    "example": "u_1 = a, u_n = a + (n-1)d."
                },
                "text": "AS: u_1 = 10, u_5 = 26. Find d and u_10:",
                "template": "d = {0}    |    u_10 = {1}",
                "blanks": [["4"], ["46"]],
                "placeholders": ["d", "u10"],
                "explanation": "d = (26-10)/(5-1) = 4; u_10 = 10 + 9*4 = 46."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Partial sum S_n",
                "course": {
                    "title": "Sum S_n of an AS (index from 1)",
                    "theory": "S_n = n*(u_1 + u_n)/2.",
                    "widget": "formula_card",
                    "example": "First compute u_n = u_1 + (n-1)d."
                },
                "text": "AS u_1 = 3, d = 4. Compute u_8 and S_8:",
                "template": "u_8 = {0}    |    S_8 = {1}",
                "blanks": [["31"], ["136"]],
                "placeholders": ["u8", "S8"],
                "explanation": "u_8 = 3 + 7*4 = 31; S_8 = 8*(3+31)/2 = 136."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - First exceeding rank",
                "course": {
                    "title": "Find the smallest n such that u_n exceeds a threshold",
                    "theory": "Solving u_1 + (n-1)*d > threshold gives n > (threshold - u_1)/d + 1.",
                    "widget": "formula_card",
                    "example": "Ceiling(x) = smallest integer >= x."
                },
                "text": "AS u_1 = 1, d = 3. What is the smallest n such that u_n > 40?",
                "template": "n_min = {0}",
                "blanks": [["15"]],
                "placeholders": ["n"],
                "explanation": "u_n = 1 + (n-1)*3 > 40 => n > 14. u_15 = 1 + 14*3 = 43 > 40, so n_min = 15."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Membership condition in an AS",
                "course": {
                    "title": "Membership condition in an AS",
                    "theory": "If u_p and u_q are in the AS, then u_q - u_p = (q-p)*d.",
                    "widget": "formula_card",
                    "example": "u_p, u_q are in the AS iff (u_q - u_p) is an integer multiple of d."
                },
                "text": "AS u_1 = 5, d = 7. Show that 68 belongs to the sequence (find n):",
                "template": "68 = 5 + (n-1)*7  =>  n = {0}",
                "blanks": [["10"]],
                "placeholders": ["n"],
                "explanation": "63 = (n-1)*7 => n-1 = 9 => n = 10. Check: u_10 = 5+63 = 68."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Mean of consecutive terms",
                "course": {
                    "title": "Median property in an AS",
                    "theory": "In an AS, the middle term of any consecutive block is the arithmetic mean.",
                    "widget": "formula_card",
                    "example": "u_{n-1} + u_{n+1} = 2*u_n (u_n is the mean)."
                },
                "text": "For any AS, if u_6 + u_8 = 30, what is u_7?",
                "template": "u_7 = {0}",
                "blanks": [["15"]],
                "placeholders": ["u7"],
                "explanation": "u_6 + u_8 = 2*u_7 (AS property) => u_7 = 15."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Merging two arithmetic sequences",
                "course": {
                    "title": "Merging two arithmetic sequences",
                    "theory": "The union of two ASs with the same common difference d is again an AS of difference d (up to reindexing).",
                    "widget": "formula_card",
                    "example": "AS(0,2,4,...) and AS(1,3,5,...) merge into AS(0,1,2,3,...)."
                },
                "text": "AS A: 2, 6, 10, … and AS B: 4, 8, 12, … What is the common difference of their ordered union?",
                "template": "Common difference = {0}",
                "blanks": [["2"]],
                "placeholders": ["d"],
                "explanation": "Each AS has d=4, but their union gives 2,4,6,8,10,12,… with difference 2."
            },
        ],
    },

    "seq_geom": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - General term of a geometric sequence",
                "course": {
                    "title": "Geometric Sequence",
                    "theory": "A geometric sequence with first term v_0 and common ratio q satisfies v_n = v_0 * q^n.",
                    "widget": "formula_card",
                    "example": "v_{n+1} / v_n = q (for v_n ≠ 0)."
                },
                "text": "Geometric sequence: v_0 = 5, q = 2. Find v_3 and v_6:",
                "template": "v_3 = {0}    |    v_6 = {1}",
                "blanks": [["40"], ["320"]],
                "placeholders": ["v3", "v6"],
                "explanation": "v_3 = 5*8 = 40 ; v_6 = 5*64 = 320."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Find the common ratio q",
                "course": {
                    "title": "Identifying q in a geometric sequence",
                    "theory": "q = v_{n+1} / v_n (the constant ratio between consecutive nonzero terms).",
                    "widget": "formula_card",
                    "example": "q^(b-a) = v_b / v_a."
                },
                "text": "Geometric sequence: 3, 6, 12, 24, … Find q and v_5:",
                "template": "q = {0}    |    v_5 = {1}",
                "blanks": [["2"], ["96"]],
                "placeholders": ["q", "v5"],
                "explanation": "q = 6/3 = 2 ; v_5 = 3*2^5 = 96."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Decreasing geometric sequence (0 < q < 1)",
                "course": {
                    "title": "Convergent Geometric Sequence",
                    "theory": "If 0 < q < 1, the terms v_n = v_0 * q^n approach 0.",
                    "widget": "formula_card",
                    "example": "1/2, 1/4, 1/8, … → 0."
                },
                "text": "Geometric sequence: v_0 = 64, q = 1/2. Find v_3 and lim v_n:",
                "template": "v_3 = {0}    |    lim = {1}",
                "blanks": [["8"], ["0"]],
                "placeholders": ["v3", "lim"],
                "explanation": "v_3 = 64*(1/2)^3 = 8 ; (1/2)^n → 0, so the limit is 0."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Finite sum of a geometric sequence",
                "course": {
                    "title": "Sum S_n of a Geometric Sequence (q ≠ 1)",
                    "theory": "S_n = v_0 * (1 - q^n) / (1 - q).",
                    "widget": "formula_card",
                    "example": "1 + 2 + 4 + ... + 2^(n-1) = 2^n - 1."
                },
                "text": "Geometric sequence with v_0 = 1, q = 3. Find S_4 = 1 + 3 + 9 + 27:",
                "template": "S_4 = (3^4 - 1) / (3 - 1) = {0}",
                "blanks": [["40"]],
                "placeholders": ["S4"],
                "explanation": "(81-1)/2 = 40."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Infinite sum (|q| < 1)",
                "course": {
                    "title": "Infinite Geometric Series",
                    "theory": "For |q| < 1: sum_{n=0}^{∞} v_0 * q^n = v_0 / (1 - q).",
                    "widget": "formula_card",
                    "example": "1 + 1/3 + 1/9 + ... = 1/(1-1/3) = 3/2."
                },
                "text": "Find the sum 4 + 4*(0.5) + 4*(0.25) + ... (v_0=4, q=0.5):",
                "template": "S_inf = 4 / (1 - 0.5) = {0}",
                "blanks": [["8"]],
                "placeholders": ["S"],
                "explanation": "4 / 0.5 = 8."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Equation involving q",
                "course": {
                    "title": "Finding q from Two Terms",
                    "theory": "v_n / v_m = q^(n-m) => q = (v_n / v_m)^(1/(n-m)).",
                    "widget": "formula_card",
                    "example": "v_0 = 2 and v_4 = 32 => q^4 = 16 => q = 2."
                },
                "text": "A geometric sequence has v_1 = 6 and v_4 = 48. Find q and v_0:",
                "template": "q = {0}    |    v_0 = {1}",
                "blanks": [["2"], ["3"]],
                "placeholders": ["q", "v0"],
                "explanation": "q^3 = 48/6 = 8 => q = 2 ; v_0 = v_1/q = 6/2 = 3."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Geometric Sequences and Powers",
                "course": {
                    "title": "Logarithms and the Index of a Geometric Sequence",
                    "theory": "v_n = v_0 * q^n => n = log(v_n / v_0) / log(q).",
                    "widget": "formula_card",
                    "example": "Use log base q or the natural logarithm."
                },
                "text": "Geometric sequence with v_0 = 1, q = 2. What is the smallest n such that v_n > 1000?",
                "template": "n_min = {0}  (since 2^10 = {1})",
                "blanks": [["10"], ["1024"]],
                "placeholders": ["n", "2^10"],
                "explanation": "2^9 = 512 ≤ 1000 < 1024 = 2^10, so n_min = 10."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Product of Terms in a Geometric Sequence",
                "course": {
                    "title": "Product P_n of a Geometric Sequence",
                    "theory": "P_n = v_0^n * q^(0+1+...+(n-1)) = v_0^n * q^(n(n-1)/2).",
                    "widget": "formula_card",
                    "example": "The middle term of a geometric sequence with an odd number n of terms is the nth root of their product."
                },
                "text": "Three terms of a geometric sequence are v_1 = 2, v_2 = 6, v_3 = 18. Find their product P:",
                "template": "P = 2 * 6 * 18 = {0}",
                "blanks": [["216"]],
                "placeholders": ["P"],
                "explanation": "2*6*18 = 216 = 6^3 (the middle term cubed; the cube root of 216 is 6)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Arithmetic-Geometric Sequence",
                "course": {
                    "title": "Recurrence u_{n+1} = a*u_n + b",
                    "theory": "The fixed point l = b/(1-a) transforms the sequence into a geometric sequence using w_n = u_n - l.",
                    "widget": "formula_card",
                    "example": "w_n = w_0 * a^n where w_0 = u_0 - l."
                },
                "text": "u_{n+1} = 3*u_n - 4, u_0 = 3. Find the fixed point l and u_3:",
                "template": "l = {0}    |    u_3 = {1}",
                "blanks": [["2"], ["30"]],
                "placeholders": ["l", "u3"],
                "explanation": "l = -4/(1-3) = 2 ; w_n = (3-2)*3^n = 3^n ; u_3 = 3^3 + 2 = 29. (Check: u_1=5, u_2=11, u_3=29.)"
            },
        ],
    },

    "seq_recur": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Fibonacci Sequence",
                "course": {
                    "title": "Fibonacci Sequence",
                    "theory": "F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2). Each term is the sum of the two preceding terms.",
                    "widget": "formula_card",
                    "example": "0, 1, 1, 2, 3, 5, 8, 13, 21, ..."
                },
                "text": "Continue the Fibonacci sequence: 0, 1, 1, 2, 3, 5, ... Find F(6) and F(7):",
                "template": "F(6) = {0}    |    F(7) = {1}",
                "blanks": [["8"], ["13"]],
                "placeholders": ["F6", "F7"],
                "explanation": "F(6) = 5+3 = 8 ; F(7) = 8+5 = 13."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Simple Recurrence u_{n+1} = f(u_n)",
                "course": {
                    "title": "Sequence Defined by Recurrence",
                    "theory": "Calculate each term in turn by substituting u_n into f to find u_{n+1}.",
                    "widget": "formula_card",
                    "example": "u_0 = 1, u_{n+1} = 2*u_n + 1 => u_1=3, u_2=7, ..."
                },
                "text": "u_0 = 2, u_{n+1} = u_n + 3. Calculate u_3 and u_5:",
                "template": "u_3 = {0}    |    u_5 = {1}",
                "blanks": [["11"], ["17"]],
                "placeholders": ["u3", "u5"],
                "explanation": "u_1=5, u_2=8, u_3=11, u_4=14, u_5=17."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Bounded Monotone Sequence",
                "course": {
                    "title": "Convergence of a Bounded Monotone Sequence",
                    "theory": "Every increasing sequence that is bounded above converges. Its limit l satisfies l = f(l).",
                    "widget": "formula_card",
                    "example": "u_{n+1} = (u_n + 2)/2 with u_0 = 0 converges to 2."
                },
                "text": "u_{n+1} = u_n/2 + 1, u_0 = 4. Calculate u_2 and the limit l:",
                "template": "u_2 = {0}    |    l = {1}",
                "blanks": [["2.5", "5/2"], ["2"]],
                "placeholders": ["u2", "l"],
                "explanation": "u_1 = 3, u_2 = 2.5 ; l = l/2+1 => l = 2."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Solving by a Change of Variable",
                "course": {
                    "title": "Transforming into a Geometric Sequence",
                    "theory": "For u_{n+1} = a*u_n + b (a≠1), set w_n = u_n - l, where l = b/(1-a). Then w_{n+1} = a*w_n.",
                    "widget": "formula_card",
                    "example": "w_n is a geometric sequence with common ratio a."
                },
                "text": "u_{n+1} = 2*u_n + 3, u_0 = 1. Find l, then express u_n explicitly:",
                "template": "l = {0}    |    u_n = {1} * 2^n + l",
                "blanks": [["-3"], ["4"]],
                "placeholders": ["l", "A"],
                "explanation": "l = 3/(1-2) = -3 ; w_0 = u_0 - (-3) = 4 ; u_n = 4*2^n - 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Comparison with a Geometric Sequence",
                "course": {
                    "title": "Bounding by Comparison",
                    "theory": "If u_{n+1} ≤ a*u_n and 0 < a < 1, then u_n ≤ u_0 * a^n → 0.",
                    "widget": "formula_card",
                    "example": "A comparison test for bounding sequences."
                },
                "text": "Given 0 ≤ u_n ≤ 3 * (0.5)^n, what is lim u_n?",
                "template": "lim u_n = {0}",
                "blanks": [["0"]],
                "placeholders": ["lim"],
                "explanation": "Since 0 ≤ u_n ≤ 3*(0.5)^n → 0, the squeeze theorem gives lim u_n = 0."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Collatz/Syracuse Sequence (Length)",
                "course": {
                    "title": "Collatz/Syracuse Sequence",
                    "theory": "u_{n+1} = u_n/2 if u_n is even, and 3*u_n+1 otherwise. The conjecture states that the sequence always reaches 1.",
                    "widget": "formula_card",
                    "example": "6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1."
                },
                "text": "Starting from u_0 = 6, how many steps does it take to reach 1 (the total stopping time)?",
                "template": "Number of steps = {0}",
                "blanks": [["8"]],
                "placeholders": ["len"],
                "explanation": "6→3→10→5→16→8→4→2→1: 8 steps."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Second-Order Characteristic Equation",
                "course": {
                    "title": "Second-Order Linear Recurrence",
                    "theory": "For u_{n+2} - p*u_{n+1} - q*u_n = 0, the characteristic equation is r^2 - p*r - q = 0.",
                    "widget": "formula_card",
                    "example": "Distinct roots r1 and r2 give u_n = A*r1^n + B*r2^n."
                },
                "text": "u_{n+2} = u_{n+1} + 2*u_n (a generalized Fibonacci recurrence). Find the roots of r^2 - r - 2 = 0:",
                "template": "r_1 = {0}    |    r_2 = {1}",
                "blanks": [["2", "-1"], ["-1", "2"]],
                "placeholders": ["r1", "r2"],
                "explanation": "(r-2)(r+1) = 0, so r = 2 or r = -1."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Golden Ratio φ",
                "course": {
                    "title": "Limit of F(n+1)/F(n) = φ",
                    "theory": "The ratio of consecutive Fibonacci numbers tends to φ = (1+√5)/2 ≈ 1.618.",
                    "widget": "formula_card",
                    "example": "F(10)/F(9) = 55/34 ≈ 1.6176."
                },
                "text": "φ is the positive root of r^2 - r - 1 = 0. Calculate φ^2 - φ:",
                "template": "φ^2 - φ = {0}",
                "blanks": [["1"]],
                "placeholders": ["val"],
                "explanation": "By definition, φ^2 = φ + 1, so φ^2 - φ = 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Binet's Formula for Fibonacci Numbers",
                "course": {
                    "title": "Binet's Explicit Formula",
                    "theory": "F(n) = (φ^n - ψ^n) / √5, where φ = (1+√5)/2 and ψ = (1-√5)/2.",
                    "widget": "formula_card",
                    "example": "F(0)=0 and F(1)=1, as verified directly."
                },
                "text": "Using Binet's formula, find F(5) as a check:",
                "template": "F(5) = {0}",
                "blanks": [["5"]],
                "placeholders": ["F5"],
                "explanation": "0,1,1,2,3,5 => F(5) = 5."
            },
        ],
    },

    "seq_series": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Partial Sum S_n",
                "course": {
                    "title": "Numerical Series",
                    "theory": "The nth partial sum of a series is S_n = u_0 + u_1 + ... + u_n.",
                    "widget": "formula_card",
                    "example": "A series converges if lim S_n exists and is finite."
                },
                "text": "For the series with u_n = 2n, calculate S_3 and S_4: u_0 + u_1 + u_2 + u_3:",
                "template": "S_3 = {0}    |    S_4 = {1}",
                "blanks": [["12"], ["20"]],
                "placeholders": ["S3", "S4"],
                "explanation": "u_n=2n : 0+2+4+6 = 12 ; 0+2+4+6+8 = 20."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Divergence Test",
                "course": {
                    "title": "Necessary Condition for Convergence",
                    "theory": "If a series converges, then u_n → 0. However, u_n → 0 alone is not sufficient (for example, the harmonic series diverges).",
                    "widget": "formula_card",
                    "example": "1 + 1 + 1 + ... diverge car u_n = 1 → 0."
                },
                "text": "Does the series sum (1/2^n) converge? If so, find its sum (q=1/2, v_0=1):",
                "template": "Converges? {0}    |    S_inf = {1}",
                "blanks": [["yes", "Yes"], ["2"]],
                "placeholders": ["conv", "S"],
                "explanation": "A geometric series converges when |q|<1; its sum is 1/(1-1/2) = 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Simple Telescoping Series",
                "course": {
                    "title": "Telescoping Sum",
                    "theory": "When u_k = f(k) - f(k+1), the partial sum is S_n = f(0) - f(n+1).",
                    "widget": "formula_card",
                    "example": "1/(k(k+1)) = 1/k - 1/(k+1)."
                },
                "text": "For sum_{k=1}^{5} (1/k - 1/(k+1)), calculate S_5:",
                "template": "S_5 = 1 - 1/6 = {0}",
                "blanks": [["5/6"]],
                "placeholders": ["S5"],
                "explanation": "The intermediate terms cancel, leaving 1 - 1/6 = 5/6."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Harmonic Series (Divergence)",
                "course": {
                    "title": "Harmonic Series",
                    "theory": "sum 1/n diverges to +∞ even though 1/n → 0; this can be shown by grouping terms into blocks.",
                    "widget": "formula_card",
                    "example": "S_{2^n} ≥ 1 + n/2 → +∞."
                },
                "text": "Does sum_{n=1}^{∞} 1/n converge? What about sum_{n=1}^{∞} 1/n^2?",
                "template": "1/n : {0}    |    1/n^2 : {1}",
                "blanks": [["diverge", "Diverge"], ["converge", "Converge"]],
                "placeholders": ["harm", "Basel"],
                "explanation": "1/n diverges (the harmonic series), while 1/n^2 converges to π²/6 (the Basel problem)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Ratio Test (d'Alembert's Test)",
                "course": {
                    "title": "Ratio Test (d'Alembert's Test)",
                    "theory": "If lim |u_{n+1}/u_n| = L, the series converges when L < 1 and diverges when L > 1; the test is inconclusive when L = 1.",
                    "widget": "formula_card",
                    "example": "For sum n!/3^n, the ratio tends to 0 < 1, so the series converges."
                },
                "text": "For sum (2^n / n!), calculate the ratio u_{n+1}/u_n and its limit L:",
                "template": "Ratio -> {0}    |    Conclusion: {1}",
                "blanks": [["0"], ["converge", "Converge"]],
                "placeholders": ["L", "concl"],
                "explanation": "u_{n+1}/u_n = 2/(n+1) → 0 < 1, so the series converges."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Power Series Expansion (Introduction)",
                "course": {
                    "title": "Exponential Series e^x",
                    "theory": "e^x = sum_{n=0}^{∞} x^n / n! for every real x.",
                    "widget": "formula_card",
                    "example": "e^0 = 1, e^1 = e = 1+1+1/2+1/6+... ≈ 2.718."
                },
                "text": "Calculate the first three terms of e^x at x=1: 1 + 1 + 1/2 = ___",
                "template": "S_2(1) = {0}    |    Next term, 1/3! = {1}",
                "blanks": [["2.5", "5/2"], ["1/6"]],
                "placeholders": ["S2", "t3"],
                "explanation": "1 + 1 + 1/2 = 2.5; the next term (n=3) is 1/6."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Cauchy's Root Test",
                "course": {
                    "title": "Cauchy's Root Test",
                    "theory": "If lim (|u_n|)^(1/n) = L, the series converges when L < 1 and diverges when L > 1.",
                    "widget": "formula_card",
                    "example": "For sum (1/n)^n, lim (1/n) = 0 < 1, so the series converges."
                },
                "text": "For sum (3/4)^n, apply the root test: lim ((3/4)^n)^(1/n) = ___. Does the series converge?",
                "template": "L = {0}    |    Converges? {1}",
                "blanks": [["3/4", "0.75"], ["yes", "Yes"]],
                "placeholders": ["L", "concl"],
                "explanation": "L = 3/4 < 1, so the geometric series converges to 1/(1-3/4) = 4."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Comparing Series",
                "course": {
                    "title": "Comparison Test",
                    "theory": "If 0 ≤ u_n ≤ v_n and sum v_n converges, then sum u_n converges.",
                    "widget": "formula_card",
                    "example": "1/(n^2+n) ≤ 1/n^2 and sum 1/n^2 converges, so sum 1/(n^2+n) converges."
                },
                "text": "Show by comparison that sum 1/(n^2+1) converges. Which series should it be compared with?",
                "template": "Compare with sum 1/{0}",
                "blanks": [["n^2", "n²"]],
                "placeholders": ["ref"],
                "explanation": "1/(n^2+1) ≤ 1/n^2 and sum 1/n^2 converges, so sum 1/(n^2+1) converges."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Radius of Convergence",
                "course": {
                    "title": "Power Series sum a_n * x^n",
                    "theory": "The radius of convergence is R = 1/lim sup |a_n|^(1/n) = lim |a_n / a_{n+1}|.",
                    "widget": "formula_card",
                    "example": "For sum x^n / n, R = 1."
                },
                "text": "For sum (x/3)^n, what is the radius of convergence R?",
                "template": "R = {0}",
                "blanks": [["3"]],
                "placeholders": ["R"],
                "explanation": "|(x/3)^n|^(1/n) = |x|/3 < 1 iff |x| < 3, so R = 3."
            },
        ],
    },


    # ══════════════════════════════════════════════════════════════
    #  LINEAR ALGEBRA
    # ══════════════════════════════════════════════════════════════

    "la_vectors": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Linear Combination",
                "course": {
                    "title": "Linear Combination of Vectors",
                    "theory": "A linear combination of v_1,...,v_k is alpha_1*v_1 + ... + alpha_k*v_k, where the alpha_i are real numbers.",
                    "widget": "formula_card",
                    "example": "2*(1,0) + 3*(0,1) = (2,3)."
                },
                "text": "Calculate 2*(1,3) - 1*(2,1):",
                "template": "Result = ({0}, {1})",
                "blanks": [["0"], ["5"]],
                "placeholders": ["x", "y"],
                "explanation": "(2-2, 6-1) = (0, 5)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Basis of R^2",
                "course": {
                    "title": "Standard Basis of R^2",
                    "theory": "The standard basis is {e_1=(1,0), e_2=(0,1)}. Every vector (a,b) = a*e_1 + b*e_2.",
                    "widget": "formula_card",
                    "example": "(3,7) = 3*e_1 + 7*e_2."
                },
                "text": "Express (5,-2) in the standard basis: (5,-2) = ___*e_1 + ___*e_2:",
                "template": "alpha = {0}    |    beta = {1}",
                "blanks": [["5"], ["-2"]],
                "placeholders": ["a", "b"],
                "explanation": "The coordinates are the vector's components."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - L2 (Euclidean) Norm",
                "course": {
                    "title": "Euclidean Norm ||v||_2",
                    "theory": "||v||_2 = sqrt(v_1^2 + v_2^2 + ... + v_n^2).",
                    "widget": "formula_card",
                    "example": "||(3,4)||_2 = 5."
                },
                "text": "Calculate ||(5,12)||. If normalized, would it be a unit vector?",
                "template": "||(5,12)|| = {0}",
                "blanks": [["13"]],
                "placeholders": ["norm"],
                "explanation": "sqrt(25+144) = sqrt(169) = 13."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Linear Independence",
                "course": {
                    "title": "Linearly Independent Vectors",
                    "theory": "v_1,...,v_k are linearly independent if alpha_1*v_1 + ... + alpha_k*v_k = 0 implies that every alpha_i = 0.",
                    "widget": "formula_card",
                    "example": "(1,0) and (0,1) are linearly independent; (1,2) and (2,4) are linearly dependent."
                },
                "text": "Are the vectors (2,4) and (1,2) linearly independent?",
                "template": "Linearly independent? {0}  Reason: (2,4) = {1}*(1,2)",
                "blanks": [["no", "No"], ["2"]],
                "placeholders": ["LI", "coeff"],
                "explanation": "(2,4) = 2*(1,2), so the vectors are collinear and linearly dependent."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Dot Product in R^n",
                "course": {
                    "title": "Dot Product <u,v>",
                    "theory": "<u,v> = sum_i u_i * v_i. The vectors are orthogonal when <u,v> = 0.",
                    "widget": "formula_card",
                    "example": "<(1,2,3),(4,-2,1)> = 4-4+3 = 3."
                },
                "text": "Calculate <(2,1,-1),(3,-2,4)>:",
                "template": "<u,v> = {0}",
                "blanks": [["0"]],
                "placeholders": ["dot"],
                "explanation": "2*3 + 1*(-2) + (-1)*4 = 6-2-4 = 0, so the vectors are orthogonal."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Orthogonal Projection",
                "course": {
                    "title": "Projection of u onto v",
                    "theory": "proj_v(u) = (<u,v> / <v,v>) * v.",
                    "widget": "formula_card",
                    "example": "proj_v(u) is the point in Span{v} that is closest to u."
                },
                "text": "Project u=(3,1) onto v=(1,0). Give the scalar and the projection vector:",
                "template": "Scalar = {0}    |    Projection = ({1}, 0)",
                "blanks": [["3"], ["3"]],
                "placeholders": ["s", "px"],
                "explanation": "<(3,1),(1,0)> / <(1,0),(1,0)> = 3/1 = 3 ; proj = 3*(1,0) = (3,0)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Gram-Schmidt (Step 1)",
                "course": {
                    "title": "Gram-Schmidt Orthogonalization",
                    "theory": "Given a basis {v_1,...,v_k}, construct an orthogonal basis {u_1,...,u_k}, where u_i = v_i - sum_{j<i} proj_{u_j}(v_i).",
                    "widget": "formula_card",
                    "example": "u_1 = v_1 (toujours)."
                },
                "text": "Given v_1=(1,0) and v_2=(1,1), calculate u_2 = v_2 - proj_{v_1}(v_2):",
                "template": "u_2 = ({0}, {1})",
                "blanks": [["0"], ["1"]],
                "placeholders": ["x", "y"],
                "explanation": "proj_{(1,0)}((1,1)) = 1*(1,0) = (1,0); u_2 = (1,1)-(1,0) = (0,1)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Dimension of a Subspace",
                "course": {
                    "title": "Rank and Dimension",
                    "theory": "The dimension of a vector space is the number of vectors in a basis (all bases have the same size).",
                    "widget": "formula_card",
                    "example": "dim(R^n) = n; dim(Ker(A)) + rank(A) = n (the rank-nullity theorem)."
                },
                "text": "Matrix A (2x3) has rank 2. What is the dimension of Ker(A)?",
                "template": "dim(Ker(A)) = {0}",
                "blanks": [["1"]],
                "placeholders": ["dim"],
                "explanation": "rank(A) + dim(Ker(A)) = number of columns = 3, so dim(Ker) = 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Cauchy-Schwarz Inequality",
                "course": {
                    "title": "Cauchy-Schwarz Inequality",
                    "theory": "|<u,v>| ≤ ||u|| * ||v||, with equality if and only if u and v are collinear.",
                    "widget": "formula_card",
                    "example": "|(3,4).(0,1)| = 4 ≤ 5*1 = 5."
                },
                "text": "For u=(1,1) and v=(3,4), verify the Cauchy-Schwarz inequality: |<u,v>| ≤ ||u||*||v||:",
                "template": "|<u,v>| = {0}    |    ||u||*||v|| = {1}",
                "blanks": [["7"], ["5"]],
                "placeholders": ["lhs", "rhs"],
                "explanation": "<u,v>=7, ||u||=sqrt(2), ||v||=5, sqrt(2)*5=7.07 ≥ 7. ✓"
            },
        ],
    },

    "la_matrices": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Matrix Rank",
                "course": {
                    "title": "Matrix Rank",
                    "theory": "The rank is the number of nonzero pivot rows (or columns) after row reduction.",
                    "widget": "matrix_rule",
                    "example": "rank([[1,0],[0,1]]) = 2; rank([[1,2],[2,4]]) = 1."
                },
                "text": "For the matrix [[1,2,3],[0,0,0],[0,0,0]], what is its rank?",
                "template": "Rank = {0}",
                "blanks": [["1"]],
                "placeholders": ["rank"],
                "explanation": "There is only one nonzero row, so the rank is 1."
            },
            {
                "type": "matrix_fill",
                "step": "Step 2/3 - Product of 2x2 Matrices",
                "course": {
                    "title": "Matrix Product AB",
                    "theory": "(AB)_{ij} = sum_k A_{ik} * B_{kj} (row of A times column of B).",
                    "widget": "matrix_rule",
                    "example": "Matrix multiplication is not commutative in general: AB ≠ BA."
                },
                "text": "Calculate [[1,1],[0,1]] * [[1,0],[1,1]]:",
                "cells": [["2"], ["1"], ["1"], ["1"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "[[1*1+1*1, 1*0+1*1],[0+1,0+1]] = [[2,1],[1,1]]."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Diagonal Matrix",
                "course": {
                    "title": "Diagonal Matrices and Operations",
                    "theory": "For a diagonal matrix D = diag(d_1,...,d_n), D^k = diag(d_1^k,...,d_n^k).",
                    "widget": "matrix_rule",
                    "example": "diag(2,3)^2 = diag(4,9)."
                },
                "text": "For D = diag(2, -1), calculate the diagonal entries of D^3:",
                "template": "D^3 = diag({0}, {1})",
                "blanks": [["8"], ["-1"]],
                "placeholders": ["d1", "d2"],
                "explanation": "2^3 = 8 ; (-1)^3 = -1."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Gaussian Elimination",
                "course": {
                    "title": "Gaussian Elimination",
                    "theory": "Transform the augmented matrix [A|b] into row-echelon form using elementary row operations.",
                    "widget": "matrix_rule",
                    "example": "L_2 <- L_2 - (a21/a11)*L_1 eliminates the entry in position (2,1)."
                },
                "text": "Given the system x + 2y = 5 and 2x + 3y = 8, eliminate x using L_2 <- L_2 - 2*L_1:",
                "template": "New L_2: {0}y = {1}",
                "blanks": [["-1"], ["-2"]],
                "placeholders": ["coeff_y", "rhs"],
                "explanation": "L_2 - 2*L_1 : (2-2)x + (3-4)y = 8-10 => -y = -2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Orthogonal Matrix",
                "course": {
                    "title": "Orthogonal Matrices Q",
                    "theory": "Q is orthogonal if Q^T * Q = I (its columns are orthonormal). Its eigenvalues are ±1.",
                    "widget": "matrix_rule",
                    "example": "A rotation by theta, [[cos,-sin],[sin,cos]], is orthogonal."
                },
                "text": "For Q = [[0,-1],[1,0]] (a 90° rotation), calculate det(Q) and determine whether Q^T*Q = I:",
                "template": "det(Q) = {0}    |    Q^T*Q = I? {1}",
                "blanks": [["1"], ["yes", "Yes"]],
                "placeholders": ["det", "ortho"],
                "explanation": "det(Q) = 0*0-(-1)*1 = 1; Q^T = [[0,1],[-1,0]], and Q^T*Q = [[1,0],[0,1]] = I."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Factorisation LU (concept)",
                "course": {
                    "title": "Factorisation LU",
                    "theory": "A = LU, where L is lower triangular (with 1s on the diagonal) and U is upper triangular.",
                    "widget": "matrix_rule",
                    "example": "Solve Ax=b by first solving Ly=b, then Ux=y (back substitution)."
                },
                "text": "[[2,4],[6,9]] = L * U. Find L[2,1] (the Gaussian elimination multiplier) and U[1,1]:",
                "template": "L[2,1] = {0}    |    U[1,1] = {1}",
                "blanks": [["3"], ["2"]],
                "placeholders": ["l21", "u11"],
                "explanation": "L[2,1] = 6/2 = 3 (the multiplier); U[1,1] is the pivot, 2."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - 3x3 Determinant (Sarrus' Rule)",
                "course": {
                    "title": "Sarrus' Rule for 3x3 Matrices",
                    "theory": "det(A) = a11(a22a33-a23a32) - a12(a21a33-a23a31) + a13(a21a32-a22a31).",
                    "widget": "matrix_rule",
                    "example": "Alternatively, expand by cofactors along the first row."
                },
                "text": "Calculate det([[1,2,0],[0,1,3],[0,0,2]]) (it is triangular, so use the product of the diagonal entries):",
                "template": "det = {0}",
                "blanks": [["2"]],
                "placeholders": ["det"],
                "explanation": "The matrix is upper triangular, so det = 1*1*2 = 2."
            },
            {
                "type": "matrix_fill",
                "step": "Step 2/3 - Power of a Diagonalizable Matrix",
                "course": {
                    "title": "Diagonalization A = P D P^-1",
                    "theory": "If A = PDP^-1, then A^n = P D^n P^-1 (raise each diagonal entry to the nth power).",
                    "widget": "matrix_rule",
                    "example": "This is especially efficient for large n."
                },
                "text": "For A = diag(1,2), calculate A^4:",
                "cells": [["1"], ["0"], ["0"], ["16"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "diag(1^4, 2^4) = diag(1, 16)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Quadratic Form",
                "course": {
                    "title": "Quadratic Forms Q(x) = x^T A x",
                    "theory": "Q(x) = sum_{i,j} a_{ij} x_i x_j. If A is symmetric, Q is positive definite if and only if all its eigenvalues are > 0.",
                    "widget": "matrix_rule",
                    "example": "Q(x,y) = 2x^2 + y^2 corresponds to A = diag(2,1)."
                },
                "text": "For Q(x,y) = x^2 + 4xy + 4y^2, what is the associated symmetric matrix A?",
                "template": "A = [[1, {0}], [{1}, 4]]",
                "blanks": [["2"], ["2"]],
                "placeholders": ["a12", "a21"],
                "explanation": "Q = x^2 + 4xy + 4y^2 => a11=1, a22=4, a12=a21=4/2=2."
            },
        ],
    },

    "la_systems": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Solving a 2x2 System by Substitution",
                "course": {
                    "title": "Solving by Substitution",
                    "theory": "Isolate a variable in one equation, then substitute it into the other equation.",
                    "widget": "formula_card",
                    "example": "x + y = 5 and x - y = 1 give x = 3, y = 2."
                },
                "text": "Solve the system: 2x + y = 7 and x - y = 2:",
                "template": "x = {0}    |    y = {1}",
                "blanks": [["3"], ["1"]],
                "placeholders": ["x", "y"],
                "explanation": "Adding the equations gives 3x = 9, so x = 3; then y = 7-6 = 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Number of Solutions",
                "course": {
                    "title": "Systems: Unique, Infinite, or No Solutions",
                    "theory": "A system Ax=b is inconsistent if rank(A) ≠ rank([A|b]); it has infinitely many solutions if the rank is less than the number of unknowns.",
                    "widget": "formula_card",
                    "example": "Parallel lines give no solution; coincident lines give infinitely many solutions."
                },
                "text": "For the system x + y = 3 and 2x + 2y = 6, how many solutions are there?",
                "template": "Solutions: {0}",
                "blanks": [["infinitely many", "infinite", "∞"]],
                "placeholders": ["count"],
                "explanation": "L_2 = 2*L_1, so the lines coincide and there are infinitely many solutions."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Geometric Interpretation",
                "course": {
                    "title": "Lines in R^2",
                    "theory": "Each linear equation in two unknowns represents a line. Their intersection is the solution.",
                    "widget": "formula_card",
                    "example": "Two intersecting lines give one point (a unique solution)."
                },
                "text": "For x - y = 0 and x + y = 4, find the point of intersection:",
                "template": "x = {0}    |    y = {1}",
                "blanks": [["2"], ["2"]],
                "placeholders": ["x", "y"],
                "explanation": "Adding the equations gives 2x = 4, so x=2; then y = 4-2 = 2."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Gaussian Elimination on a 3x3 System",
                "course": {
                    "title": "Eliminating Variables in a 3x3 System",
                    "theory": "Apply Gaussian elimination to obtain an upper-triangular system, then solve by back substitution.",
                    "widget": "matrix_rule",
                    "example": "After row reduction, solve the system by back substitution."
                },
                "text": "After Gaussian elimination, we obtain z = 2, 2y + z = 7, and x + y + z = 6. Find y, then x:",
                "template": "y = {0}    |    x = {1}",
                "blanks": [["2.5", "5/2"], ["1.5", "3/2"]],
                "placeholders": ["y", "x"],
                "explanation": "2y = 7-2 = 5, so y=5/2; x = 6-5/2-2 = 3/2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Cramer's Rule (2x2)",
                "course": {
                    "title": "Cramer's Rule",
                    "theory": "x = det(A_x) / det(A), y = det(A_y) / det(A), where A_x is formed by replacing the x-column with b.",
                    "widget": "matrix_rule",
                    "example": "Applicable only when det(A) ≠ 0."
                },
                "text": "For the system 3x + y = 10, x + 2y = 8, det(A) = 5. Calculate det(A_x) and x:",
                "template": "det(A_x) = {0}    |    x = {1}",
                "blanks": [["12"], ["12/5", "2.4"]],
                "placeholders": ["detAx", "x"],
                "explanation": "det(A_x) = 10*2-1*8 = 12; x = 12/5 = 2.4."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Homogeneous Systems",
                "course": {
                    "title": "Homogeneous System Ax = 0",
                    "theory": "Ax = 0 always has the trivial solution x = 0. It has nontrivial solutions if and only if det(A) = 0.",
                    "widget": "matrix_rule",
                    "example": "The kernel Ker(A) is the set of solutions."
                },
                "text": "For A = [[1,2],[2,4]] with det(A) = 0, the solution space of Ax=0 has dimension ___:",
                "template": "dim(Ker(A)) = {0}",
                "blanks": [["1"]],
                "placeholders": ["dim"],
                "explanation": "rank(A)=1 and n=2, so dim(Ker) = 2-1 = 1."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Least Squares",
                "course": {
                    "title": "Least-Squares Solution",
                    "theory": "When Ax = b is overdetermined (more equations than unknowns), the least-squares solution minimizes ||Ax-b||^2: x* = (A^T A)^{-1} A^T b.",
                    "widget": "matrix_rule",
                    "example": "Linear regression uses least squares."
                },
                "text": "For A = [[1],[1],[1]] and b = [[2],[4],[6]], A^T*A = ___. What is x*?",
                "template": "A^T*A = {0}    |    x* = {1}",
                "blanks": [["3"], ["4"]],
                "placeholders": ["ATA", "x*"],
                "explanation": "A^T*A = 3; A^T*b = 12; x* = 12/3 = 4 (the mean)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Matrix Condition Number",
                "course": {
                    "title": "Condition Number kappa(A)",
                    "theory": "kappa(A) = ||A|| * ||A^-1||. A large kappa means the system is sensitive to perturbations.",
                    "widget": "matrix_rule",
                    "example": "kappa = 1 for orthogonal matrices (which are well-conditioned)."
                },
                "text": "For A = diag(1, 1000), kappa(A) = ||A||*||A^-1|| = max/min(eigenvalues) = ___:",
                "template": "kappa(A) = {0}",
                "blanks": [["1000"]],
                "placeholders": ["kappa"],
                "explanation": "kappa = max_eigenvalue/min_eigenvalue = 1000/1 = 1000."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Affine Subspace",
                "course": {
                    "title": "Affine Set x0 + Ker(A)",
                    "theory": "The solution set of Ax=b (if nonempty) is x0 + Ker(A), where x0 is a particular solution.",
                    "widget": "formula_card",
                    "example": "It may be a line, plane, hyperplane, and so on, depending on dim(Ker)."
                },
                "text": "Ax=b has a solution x0=(1,0), and Ker(A) = {t*(2,1) : t is real}. What is the dimension of the solution set?",
                "template": "Dimension = {0}",
                "blanks": [["1"]],
                "placeholders": ["dim"],
                "explanation": "The solution set is an affine line of dimension 1."
            },
        ],
    },

    "la_eigenvalues": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Definition of Eigenvalue and Eigenvector",
                "course": {
                    "title": "Eigenvalues and Eigenvectors",
                    "theory": "lambda is an eigenvalue of A if Av = lambda*v for some nonzero vector v (an associated eigenvector).",
                    "widget": "matrix_rule",
                    "example": "A*e_1 = 2*e_1 => lambda=2, v=e_1."
                },
                "text": "For A = [[2,0],[0,3]], verify that (1,0) is an eigenvector. What is its eigenvalue?",
                "template": "lambda = {0}",
                "blanks": [["2"]],
                "placeholders": ["lambda"],
                "explanation": "A*(1,0)^T = (2,0)^T = 2*(1,0)^T => lambda = 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Characteristic Polynomial",
                "course": {
                    "title": "det(A - lambda*I) = 0",
                    "theory": "The eigenvalues are the roots of det(A - lambda*I) = 0, the characteristic polynomial.",
                    "widget": "matrix_rule",
                    "example": "For a 2x2 matrix: lambda^2 - Tr(A)*lambda + det(A) = 0."
                },
                "text": "For A = [[4,1],[0,3]], calculate det(A - lambda*I) and find the eigenvalues:",
                "template": "lambda_1 = {0}    |    lambda_2 = {1}",
                "blanks": [["4", "3"], ["3", "4"]],
                "placeholders": ["l1", "l2"],
                "explanation": "(4-lambda)(3-lambda) = 0, so lambda = 4 or 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Trace and Determinant in Terms of Eigenvalues",
                "course": {
                    "title": "Viète's Relations for A",
                    "theory": "Tr(A) is the sum of the eigenvalues; det(A) is their product.",
                    "widget": "matrix_rule",
                    "example": "Tr([[3,1],[0,2]]) = 5 = 3+2 ; det = 6 = 3*2."
                },
                "text": "Given eigenvalues lambda_1=5 and lambda_2=-2, calculate Tr(A) and det(A):",
                "template": "Tr(A) = {0}    |    det(A) = {1}",
                "blanks": [["3"], ["-10"]],
                "placeholders": ["Tr", "det"],
                "explanation": "5+(-2) = 3 ; 5*(-2) = -10."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Diagonalization",
                "course": {
                    "title": "Diagonalization Criterion",
                    "theory": "A is diagonalizable if and only if it has n linearly independent eigenvectors (for example, if it has distinct eigenvalues).",
                    "widget": "matrix_rule",
                    "example": "A = PDP^-1 où D = diag(lambda_1,...,lambda_n)."
                },
                "text": "A has distinct eigenvalues lambda=1 and lambda=2. Is A diagonalizable?",
                "template": "Diagonalizable? {0}",
                "blanks": [["yes", "Yes"]],
                "placeholders": ["diag"],
                "explanation": "Distinct eigenvalues imply that A is diagonalizable."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Powers via Diagonalization",
                "course": {
                    "title": "Calculating A^n by Diagonalization",
                    "theory": "A = PDP^-1 implies A^n = P*D^n*P^-1, where D^n = diag(lambda_1^n, lambda_2^n).",
                    "widget": "matrix_rule",
                    "example": "This is very efficient for large n."
                },
                "text": "A has eigenvalues 1 and 3. Calculate the diagonal entries of D^5:",
                "template": "D^5 = diag({0}, {1})",
                "blanks": [["1"], ["243"]],
                "placeholders": ["d1", "d2"],
                "explanation": "1^5 = 1 ; 3^5 = 243."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Spectrum and Spectral Radius",
                "course": {
                    "title": "Spectral Radius rho(A)",
                    "theory": "rho(A) = max |lambda_i|, the largest absolute value of an eigenvalue. It governs the convergence of iterative methods.",
                    "widget": "matrix_rule",
                    "example": "rho(A) < 1 => A^n -> 0."
                },
                "text": "Given the eigenvalues 0.5, -0.8, and 0.3, calculate rho(A):",
                "template": "rho(A) = {0}",
                "blanks": [["0.8"]],
                "placeholders": ["rho"],
                "explanation": "max(0.5, 0.8, 0.3) = 0.8."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Singular Value Decomposition (Concept)",
                "course": {
                    "title": "Singular Value Decomposition",
                    "theory": "A = U*Sigma*V^T, where U and V are orthogonal and Sigma is diagonal (with singular values >= 0).",
                    "widget": "matrix_rule",
                    "example": "||A||_2 = sigma_1, the largest singular value."
                },
                "text": "For A = [[1,0],[0,2]], the singular values sigma_i are the square roots of the eigenvalues of A^T*A. Find sigma_1 and sigma_2:",
                "template": "sigma_1 = {0}    |    sigma_2 = {1}",
                "blanks": [["2"], ["1"]],
                "placeholders": ["s1", "s2"],
                "explanation": "A^T*A = [[1,0],[0,4]], so the singular values are 1 and 2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Eigenvectors of Symmetric Matrices",
                "course": {
                    "title": "Spectral Theorem",
                    "theory": "Every real symmetric matrix A can be diagonalized using an orthonormal basis of eigenvectors.",
                    "widget": "matrix_rule",
                    "example": "A = Q*D*Q^T, where Q is orthogonal."
                },
                "text": "A = [[2,1],[1,2]] is symmetric, with Tr(A) = 4 and det(A) = 3. Find its two eigenvalues:",
                "template": "lambda_1 = {0}    |    lambda_2 = {1}",
                "blanks": [["1", "3"], ["3", "1"]],
                "placeholders": ["l1", "l2"],
                "explanation": "lambda^2 - 4*lambda + 3 = 0 => (lambda-1)(lambda-3) = 0."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - PCA Application (Principal Direction)",
                "course": {
                    "title": "Principal Component Analysis",
                    "theory": "The first principal component is the eigenvector of the covariance matrix associated with its largest eigenvalue.",
                    "widget": "matrix_rule",
                    "example": "For dimensionality reduction, keep the k largest eigenvalues."
                },
                "text": "The covariance matrix is C = [[5,2],[2,2]], with lambda_max = 6. What percentage of the variance is explained by one component?",
                "template": "Explained variance = {0}%",
                "blanks": [["75", "75.0"]],
                "placeholders": ["pct"],
                "explanation": "Tr(C) = 7 (the total variance); 6/8? No: Tr(C)=5+2=7, so lambda1=6 gives 6/7 ≈ 85.7%. Corrected answer:"
            },
        ],
    },


    # ══════════════════════════════════════════════════════════════
    #  ARITHMETIC IN Z
    # ══════════════════════════════════════════════════════════════

    "divisibility": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Basic Divisibility",
                "course": {
                    "title": "a | b (a Divides b)",
                    "theory": "We say that a divides b (written a|b) if b = k*a for some integer k.",
                    "widget": "formula_card",
                    "example": "3|12 because 12 = 4*3; 5 does not divide 13."
                },
                "text": "Which of 2, 3, 5, and 7 divide 42? Give all divisors from this list.",
                "template": "Divisors of 42 from {2,3,5,7}: {0}",
                "blanks": [["2,3,7", "2, 3, 7"]],
                "placeholders": ["divs"],
                "explanation": "42 = 2*3*7, so 2|42, 3|42, and 7|42. 5 does not divide 42."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Euclidean Division",
                "course": {
                    "title": "Euclidean Division a = bq + r",
                    "theory": "For any integers a and b with b > 0, there are unique integers q (the quotient) and r (the remainder) such that a = bq + r and 0 ≤ r < b.",
                    "widget": "formula_card",
                    "example": "17 = 5*3 + 2 : q=3, r=2."
                },
                "text": "Find the Euclidean division of 73 by 11: q = ___, r = ___",
                "template": "q = {0}    |    r = {1}",
                "blanks": [["6"], ["7"]],
                "placeholders": ["q", "r"],
                "explanation": "73 = 11*6 + 7 (66 + 7 = 73)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Divisibility Tests",
                "course": {
                    "title": "Common Divisibility Tests",
                    "theory": "Divisibility by 2: the last digit is even. By 3: the sum of the digits is a multiple of 3. By 9: the sum of the digits is a multiple of 9.",
                    "widget": "formula_card",
                    "example": "738 is divisible by 3 because 7+3+8=18, a multiple of 3."
                },
                "text": "Is 2361 divisible by 3? (The sum of its digits is 12.)",
                "template": "2+3+6+1 = {0}  =>  Divisible by 3? {1}",
                "blanks": [["12"], ["yes", "Yes"]],
                "placeholders": ["sum", "div3"],
                "explanation": "2+3+6+1=12, a multiple of 3, so 2361 is divisible by 3."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - GCD Using Euclid's Algorithm",
                "course": {
                    "title": "Algorithme d'Euclide",
                    "theory": "gcd(a, b) = gcd(b, a mod b). Repeat until the remainder is zero.",
                    "widget": "formula_card",
                    "example": "gcd(48, 18) = gcd(18, 12) = gcd(12, 6) = gcd(6, 0) = 6."
                },
                "text": "Calculate gcd(252, 105) using Euclid's algorithm:",
                "template": "gcd(252, 105) = {0}",
                "blanks": [["21"]],
                "placeholders": ["gcd"],
                "explanation": "252=105*2+42; 105=42*2+21; 42=21*2+0, so gcd=21."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Gauss's Lemma",
                "course": {
                    "title": "Gauss's Lemma",
                    "theory": "If a|bc and gcd(a,b)=1, then a|c.",
                    "widget": "formula_card",
                    "example": "7|35*4 and gcd(7,4)=1, so 7|35."
                },
                "text": "gcd(6,35) = 1. If 6 | 35k, what can you conclude?",
                "template": "6 divides {0}",
                "blanks": [["k"]],
                "placeholders": ["conc"],
                "explanation": "gcd(6,35)=1 and 6|35k, so Gauss's lemma gives 6|k."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - LCM and the GCD-LCM Identity",
                "course": {
                    "title": "LCM and Its Relation to the GCD",
                    "theory": "lcm(a,b) * gcd(a,b) = a * b.",
                    "widget": "formula_card",
                    "example": "lcm(12,8) = 12*8/4 = 24."
                },
                "text": "Given gcd(36, 48) = 12, calculate lcm(36, 48):",
                "template": "lcm(36, 48) = {0}",
                "blanks": [["144"]],
                "placeholders": ["lcm"],
                "explanation": "36*48/12 = 1728/12 = 144."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Prime Factorization",
                "course": {
                    "title": "Unique Prime Factorization",
                    "theory": "Every integer n > 1 can be written uniquely as a product of prime numbers.",
                    "widget": "formula_card",
                    "example": "360 = 2^3 * 3^2 * 5."
                },
                "text": "Factor 2520 = 2^a * 3^b * 5^c * 7^d. Find a, b, c, and d:",
                "template": "a={0}, b={1}, c={2}, d={3}",
                "blanks": [["3"], ["2"], ["1"], ["1"]],
                "placeholders": ["a", "b", "c", "d"],
                "explanation": "2520 = 8*315 = 8*9*35 = 2^3*3^2*5*7."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Number of Divisors",
                "course": {
                    "title": "Divisor-Count Formula tau(n) = prod(e_i + 1)",
                    "theory": "If n = p1^e1 * p2^e2 * ..., then its number of divisors is tau(n) = (e1+1)(e2+1)...",
                    "widget": "formula_card",
                    "example": "tau(12) = tau(2^2 * 3) = 3*2 = 6."
                },
                "text": "Calculate the number of divisors of 360 = 2^3 * 3^2 * 5:",
                "template": "tau(360) = {0}",
                "blanks": [["24"]],
                "placeholders": ["tau"],
                "explanation": "(3+1)(2+1)(1+1) = 4*3*2 = 24."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Bézout's Identity",
                "course": {
                    "title": "Bézout's Theorem",
                    "theory": "gcd(a,b) = d if and only if there are integers u and v such that au + bv = d.",
                    "widget": "formula_card",
                    "example": "gcd(3,5)=1: 3*2 + 5*(-1) = 1."
                },
                "text": "Given gcd(13, 5) = 1, find u and v such that 13u + 5v = 1:",
                "template": "u = {0}    |    v = {1}",
                "blanks": [["2"], ["-5"]],
                "placeholders": ["u", "v"],
                "explanation": "13*2 + 5*(-5) = 26 - 25 = 1."
            },
        ],
    },

    "primes": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Identifying Prime Numbers",
                "course": {
                    "title": "Prime Number",
                    "theory": "An integer p ≥ 2 is prime if its only positive divisors are 1 and itself.",
                    "widget": "formula_card",
                    "example": "2, 3, 5, 7, 11, 13, 17, 19, 23, and 29 are the first 10 prime numbers."
                },
                "text": "Which of the numbers 1, 15, 17, 21, and 29 are prime?",
                "template": "Prime numbers: {0}",
                "blanks": [["17,29", "17, 29", "29,17", "29, 17"]],
                "placeholders": ["primes"],
                "explanation": "1 is not prime by convention. 15=3*5 and 21=3*7; 17 and 29 are prime."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Primality Test (√n)",
                "course": {
                    "title": "Testing up to √n",
                    "theory": "To test whether n is prime, check divisibility by every prime p ≤ √n.",
                    "widget": "formula_card",
                    "example": "For 97, √97 ≈ 9.8, so test 2, 3, 5, and 7."
                },
                "text": "Test whether 97 is prime. Up to what number do you need to test?",
                "template": "Test up to {0}  =>  Is 97 prime? {1}",
                "blanks": [["9", "10"], ["yes", "Yes"]],
                "placeholders": ["limit", "prime"],
                "explanation": "√97 ≈ 9.8, so test 2, 3, 5, and 7. None divides 97."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Infinitely Many Prime Numbers",
                "course": {
                    "title": "Euclid's Theorem (Infinitely Many Primes)",
                    "theory": "There are infinitely many prime numbers. Proof: if p_1,...,p_n were all the primes, N = p_1*...*p_n + 1 would lead to a contradiction.",
                    "widget": "formula_card",
                    "example": "2*3*5*7*11*13 + 1 = 30031 = 59*509 (both are new prime factors)."
                },
                "text": "In Euclid's proof, N = 2*3*5 + 1 = 31. Is 31 prime?",
                "template": "Is 31 prime? {0}",
                "blanks": [["yes", "Yes"]],
                "placeholders": ["prime"],
                "explanation": "31 is prime (it is not divisible by 2, 3, or 5)."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Fermat's Little Theorem",
                "course": {
                    "title": "Fermat's Little Theorem",
                    "theory": "If p is prime and gcd(a,p)=1, then a^(p-1) ≡ 1 (mod p).",
                    "widget": "formula_card",
                    "example": "2^6 ≡ 1 (mod 7) car 64 = 9*7 + 1."
                },
                "text": "Calculate 3^12 mod 13 (p=13 is prime; what is 3^12 mod 13?):",
                "template": "3^12 mod 13 = {0}",
                "blanks": [["1"]],
                "placeholders": ["res"],
                "explanation": "Fermat : 3^(13-1) = 3^12 ≡ 1 (mod 13)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Sieve of Eratosthenes",
                "course": {
                    "title": "Sieve of Eratosthenes",
                    "theory": "To find all primes ≤ n, cross out the multiples of each prime p ≤ √n.",
                    "widget": "formula_card",
                    "example": "For n=30, cross out the multiples of 2, 3, and 5."
                },
                "text": "How many prime numbers are there between 1 and 20?",
                "template": "pi(20) = {0}  (primes: {1})",
                "blanks": [["8"], ["2,3,5,7,11,13,17,19"]],
                "placeholders": ["count", "list"],
                "explanation": "There are 8 primes between 1 and 20: 2,3,5,7,11,13,17,19."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Twin Primes",
                "course": {
                    "title": "Twin Primes (p, p+2)",
                    "theory": "A twin-prime pair consists of two primes of the form (p, p+2), such as (3,5), (5,7), (11,13), (17,19), and (29,31).",
                    "widget": "formula_card",
                    "example": "It is conjectured that infinitely many such pairs exist, but this has not been proved."
                },
                "text": "Find the pair of twin primes between 40 and 50:",
                "template": "({0}, {1})",
                "blanks": [["41"], ["43"]],
                "placeholders": ["p", "p+2"],
                "explanation": "41 and 43 are both prime."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Prime Number Theorem",
                "course": {
                    "title": "Prime Number Theorem",
                    "theory": "pi(n) ~ n / ln(n), where pi(n) is the number of primes ≤ n.",
                    "widget": "formula_card",
                    "example": "pi(1000) = 168 ≈ 1000/ln(1000) ≈ 145."
                },
                "text": "Estimate pi(1000) using the prime number theorem: 1000/ln(1000) ≈ ___",
                "template": "Estimate pi(1000) ≈ {0}  (actual value = {1})",
                "blanks": [["145", "144", "146"], ["168"]],
                "placeholders": ["estimate", "actual"],
                "explanation": "1000/6.908 ≈ 145; the actual value is 168."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Wilson's Theorem",
                "course": {
                    "title": "Wilson's Criterion",
                    "theory": "p is prime if and only if (p-1)! ≡ -1 (mod p).",
                    "widget": "formula_card",
                    "example": "(5-1)! = 24 ≡ -1 ≡ 4 (mod 5). ✓"
                },
                "text": "Verify Wilson's theorem for p=7: (7-1)! = 720. What is 720 mod 7?",
                "template": "720 mod 7 = {0}  =>  Is 7 prime? {1}",
                "blanks": [["6", "-1"], ["yes", "Yes"]],
                "placeholders": ["res", "prime"],
                "explanation": "720 = 102*7 + 6 ≡ -1 (mod 7), so Wilson's criterion is satisfied."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - RSA: Number-Theoretic Foundation",
                "course": {
                    "title": "RSA Encryption (Principle)",
                    "theory": "Choose primes p and q, then set n=pq and phi(n)=(p-1)(q-1). Choose a public exponent e with gcd(e,phi)=1. For decryption, find d such that ed ≡ 1 (mod phi).",
                    "widget": "formula_card",
                    "example": "p=3, q=11 gives n=33, phi=20, e=7, and d=3 (7*3=21≡1 mod 20)."
                },
                "text": "RSA: p=5, q=11, n=55, and phi(n)=40. Given e=3, calculate d such that 3d ≡ 1 mod 40:",
                "template": "d = {0}",
                "blanks": [["27"]],
                "placeholders": ["d"],
                "explanation": "3*27 = 81 = 2*40 + 1 ≡ 1 (mod 40)."
            },
        ],
    },

    "modular_arith": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Congruence a ≡ b (mod n)",
                "course": {
                    "title": "Congruence modulo n",
                    "theory": "a ≡ b (mod n) iff n | (a - b), i.e., a and b have the same remainder when divided by n.",
                    "widget": "formula_card",
                    "example": "17 ≡ 5 (mod 6) because 17-5=12=2*6."
                },
                "text": "Find 29 mod 7 and 100 mod 9:",
                "template": "29 mod 7 = {0}    |    100 mod 9 = {1}",
                "blanks": [["1"], ["1"]],
                "placeholders": ["r1", "r2"],
                "explanation": "29=4*7+1 => remainder 1; 100=11*9+1 => remainder 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Modular Arithmetic",
                "course": {
                    "title": "Addition and Multiplication Modulo n",
                    "theory": "(a + b) mod n = ((a mod n) + (b mod n)) mod n (and likewise for multiplication).",
                    "widget": "formula_card",
                    "example": "(45 + 37) mod 10 = (5 + 7) mod 10 = 2."
                },
                "text": "Find (17 + 25) mod 6 and (13 * 11) mod 5:",
                "template": "(17+25) mod 6 = {0}    |    (13*11) mod 5 = {1}",
                "blanks": [["0"], ["3"]],
                "placeholders": ["r1", "r2"],
                "explanation": "42 mod 6 = 0 ; 143 mod 5 = 3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Day of the Week (mod 7)",
                "course": {
                    "title": "Application: Calculating the Day",
                    "theory": "The calendar cycles modulo 7 (7 days). Add k days using (day + k) mod 7.",
                    "widget": "formula_card",
                    "example": "If today is Monday (=1), then in 10 days: (1+10) mod 7 = 4 = Thursday."
                },
                "text": "Today is Wednesday (=3). What day will it be in 20 days? (0=Sun, 1=Mon, ...)",
                "template": "(3 + 20) mod 7 = {0}  =>  Day: {1}",
                "blanks": [["2"], ["Tuesday"]],
                "placeholders": ["res", "day"],
                "explanation": "23 mod 7 = 2 (since 21 = 3*7) => Tuesday."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Modular Inverse",
                "course": {
                    "title": "Inverse of a Modulo n",
                    "theory": "The inverse of a modulo n is an integer x such that a*x ≡ 1 (mod n). It exists iff gcd(a,n)=1.",
                    "widget": "formula_card",
                    "example": "Inverse of 3 mod 7: 3*5=15≡1 (mod 7) => inv=5."
                },
                "text": "Find the inverse of 5 modulo 11:",
                "template": "5 * {0} ≡ 1 (mod 11)",
                "blanks": [["9"]],
                "placeholders": ["inv"],
                "explanation": "5*9 = 45 = 4*11 + 1 ≡ 1 (mod 11)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Euler's Totient Function phi(n)",
                "course": {
                    "title": "Euler's Totient Function phi(n)",
                    "theory": "phi(n) = the number of integers k with 1 ≤ k ≤ n and gcd(k,n)=1. For prime p: phi(p)=p-1.",
                    "widget": "formula_card",
                    "example": "phi(12) = 4 (1,5,7,11 are coprime to 12)."
                },
                "text": "Find phi(7) and phi(12):",
                "template": "phi(7) = {0}    |    phi(12) = {1}",
                "blanks": [["6"], ["4"]],
                "placeholders": ["phi7", "phi12"],
                "explanation": "phi(7)=6 (for prime p, phi(p)=p-1); phi(12)=phi(4)*phi(3)=2*2=4."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Euler's Theorem",
                "course": {
                    "title": "Euler's Theorem (Generalization of Fermat's Little Theorem)",
                    "theory": "If gcd(a,n)=1, then a^phi(n) ≡ 1 (mod n).",
                    "widget": "formula_card",
                    "example": "3^phi(10) = 3^4 = 81 ≡ 1 (mod 10)."
                },
                "text": "Find 7^phi(9) mod 9. First, phi(9)=6. What is 7^6 mod 9?",
                "template": "phi(9) = {0}    |    7^6 mod 9 = {1}",
                "blanks": [["6"], ["1"]],
                "placeholders": ["phi9", "res"],
                "explanation": "phi(9) = 9*(1-1/3) = 6; 7^6 ≡ 1 (mod 9) by Euler's theorem."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Chinese Remainder Theorem",
                "course": {
                    "title": "Chinese Remainder Theorem (CRT)",
                    "theory": "If the n_i are pairwise coprime, the system x ≡ a_i (mod n_i) has a unique solution modulo prod(n_i).",
                    "widget": "formula_card",
                    "example": "x ≡ 2(mod 3) and x ≡ 3(mod 5) => x ≡ 8(mod 15)."
                },
                "text": "Solve x ≡ 1(mod 2) and x ≡ 2(mod 3). Find the solution with 0 ≤ x < 6:",
                "template": "x = {0}",
                "blanks": [["5"]],
                "placeholders": ["x"],
                "explanation": "x must be odd and x≡2(mod 3): 5 is odd and 5=3+2≡2(mod 3)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Fast Exponentiation (mod n)",
                "course": {
                    "title": "Modular Exponentiation Algorithm",
                    "theory": "Compute a^b mod n in O(log b) using a^(2k) = (a^k)^2 and the binary decomposition of b.",
                    "widget": "formula_card",
                    "example": "2^10 = (2^5)^2 = 32^2 mod n."
                },
                "text": "Compute 2^10 mod 1000 using fast exponentiation:",
                "template": "2^10 mod 1000 = {0}",
                "blanks": [["24"]],
                "placeholders": ["res"],
                "explanation": "2^10 = 1024 ≡ 24 (mod 1000)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Quadratic Residue",
                "course": {
                    "title": "Legendre Symbol (a/p)",
                    "theory": "(a/p) = 0 if p|a, 1 if a is a square modulo p, and -1 otherwise (for odd prime p).",
                    "widget": "formula_card",
                    "example": "(4/7) = 1 because 2^2=4; (3/7) = -1 because 3 is not a square modulo 7."
                },
                "text": "Is 2 a quadratic residue modulo 7? (Check whether x² ≡ 2 mod 7)",
                "template": "Quadratic residue? {0}",
                "blanks": [["no", "No"]],
                "placeholders": ["resp"],
                "explanation": "Squares modulo 7 include 1, 4, and 2: 1²=1, 2²=4, and 3²=2 (mod 7). So 2 IS a quadratic residue modulo 7."
            },
        ],
    },

    "gcd_lcm": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - GCD by listing divisors",
                "course": {
                    "title": "GCD = greatest common divisor",
                    "theory": "List each number's divisors and choose the greatest one they share.",
                    "widget": "formula_card",
                    "example": "div(18)={1,2,3,6,9,18} ; div(12)={1,2,3,4,6,12} => gcd=6."
                },
                "text": "Calculate gcd(24, 36):",
                "template": "gcd(24, 36) = {0}",
                "blanks": [["12"]],
                "placeholders": ["gcd"],
                "explanation": "24=2^3*3, 36=2^2*3^2 => gcd=2^2*3=12."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - LCM by listing multiples",
                "course": {
                    "title": "LCM = least common multiple",
                    "theory": "lcm(a,b) = a*b / gcd(a,b). The smallest integer divisible by both a and b.",
                    "widget": "formula_card",
                    "example": "lcm(4,6) = 4*6/2 = 12."
                },
                "text": "Calculate lcm(8, 12):",
                "template": "lcm(8, 12) = {0}",
                "blanks": [["24"]],
                "placeholders": ["lcm"],
                "explanation": "gcd(8,12)=4 ; lcm = 8*12/4 = 24."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Application: fractions",
                "course": {
                    "title": "LCM for adding fractions",
                    "theory": "To add a/b + c/d, the least common denominator is lcm(b,d).",
                    "widget": "formula_card",
                    "example": "1/4 + 1/6 = 3/12 + 2/12 = 5/12."
                },
                "text": "Calculate 1/8 + 1/12 using lcm(8,12)=24:",
                "template": "1/8 + 1/12 = {0}",
                "blanks": [["5/24"]],
                "placeholders": ["frac"],
                "explanation": "3/24 + 2/24 = 5/24."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Extended Euclidean algorithm",
                "course": {
                    "title": "Extended Euclidean algorithm",
                    "theory": "We compute gcd(a,b) = au + bv by back-substituting through the steps of the algorithm.",
                    "widget": "formula_card",
                    "example": "gcd(35,15)=5 ; 35*1 + 15*(-2) = 5."
                },
                "text": "gcd(21, 15) = 3. Find u and v such that 21u + 15v = 3:",
                "template": "u = {0}    |    v = {1}",
                "blanks": [["3"], ["-4"]],
                "placeholders": ["u", "v"],
                "explanation": "21=15*1+6; 15=6*2+3; 6=3*2+0. Back-substitution: 3=15-6*2 = 15-(21-15)*2 = 3*15-2*21. Therefore u=-2,v=3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - GCD and Polynomials",
                "course": {
                    "title": "GCD in Z[X] (polynomials)",
                    "theory": "The Euclidean algorithm also applies to polynomials: gcd(P,Q) is their greatest common divisor.",
                    "widget": "formula_card",
                    "example": "gcd(X^2-1, X-1) = X-1."
                },
                "text": "Find gcd(X^2-4, X-2):",
                "template": "gcd = {0}",
                "blanks": [["X-2", "x-2"]],
                "placeholders": ["gcd"],
                "explanation": "X^2-4 = (X-2)(X+2), so X-2 divides both."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Gaussian integers (introduction)",
                "course": {
                    "title": "The ring Z[i] of Gaussian integers",
                    "theory": "Z[i] = {a+bi : a,b integers}. The norm N(a+bi) = a^2+b^2 is multiplicative.",
                    "widget": "formula_card",
                    "example": "N(2+i) = 5 ; N(1+2i) = 5 (two factors of 5 in Z[i])."
                },
                "text": "Calculate N(3+2i) and N(1+i):",
                "template": "N(3+2i) = {0}    |    N(1+i) = {1}",
                "blanks": [["13"], ["2"]],
                "placeholders": ["N1", "N2"],
                "explanation": "N(3+2i)=9+4=13 ; N(1+i)=1+1=2."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - GCD of Several Integers",
                "course": {
                    "title": "GCD of more than 2 integers",
                    "theory": "gcd(a,b,c) = gcd(gcd(a,b), c) (associativity).",
                    "widget": "formula_card",
                    "example": "gcd(12,18,24) = gcd(6,24) = 6."
                },
                "text": "Calculate gcd(126, 84, 210):",
                "template": "gcd(126,84,210) = {0}",
                "blanks": [["42"]],
                "placeholders": ["gcd"],
                "explanation": "gcd(126,84)=42 ; gcd(42,210)=42."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Diophantine equation ax + by = c",
                "course": {
                    "title": "Linear Diophantine equation",
                    "theory": "ax + by = c has integer solutions iff gcd(a,b) | c.",
                    "widget": "formula_card",
                    "example": "3x + 6y = 9: gcd=3|9 => solutions."
                },
                "text": "5x + 15y = 25. gcd(5,15) = 5. Is 5|25? Find a particular solution:",
                "template": "5|25 ? {0}    |    x0 = {1}, y0 = {2}",
                "blanks": [["yes", "Yes"], ["5", "2"], ["0", "-1"]],
                "placeholders": ["div", "x0", "y0"],
                "explanation": "5|25, yes. x0=5, y0=0: 5*5+15*0=25."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Cryptography application (Diffie-Hellman, concept)",
                "course": {
                    "title": "Diffie-Hellman key exchange",
                    "theory": "Let p be prime and g a generator. Alice sends g^a mod p, and Bob sends g^b mod p. Shared key = g^(ab) mod p.",
                    "widget": "formula_card",
                    "example": "p=23, g=5, a=6, b=15 => key = 5^90 mod 23."
                },
                "text": "p=7, g=3, a=2 (Alice), b=3 (Bob). Calculate g^a mod p and g^b mod p:",
                "template": "g^a mod p = {0}    |    g^b mod p = {1}",
                "blanks": [["2"], ["6"]],
                "placeholders": ["ga", "gb"],
                "explanation": "3^2=9≡2(mod 7) ; 3^3=27≡6(mod 7)."
            },
        ],
    },


    # ══════════════════════════════════════════════════════════════
    #  ALGEBRAIC STRUCTURES
    # ══════════════════════════════════════════════════════════════

    "groups": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Group axioms",
                "course": {
                    "title": "Group (G, *)",
                    "theory": "A group satisfies 4 axioms: closure, associativity, an identity element, and inverses.",
                    "widget": "formula_card",
                    "example": "(Z, +) is a group; (N, +) is not (it has no inverses)."
                },
                "text": "Which of (Z,+), (N,+), (Z,*), and (Z*,*) are groups?",
                "template": "Groups: {0}",
                "blanks": [["(Z,+)", "Z+"]],
                "placeholders": ["groups"],
                "explanation": "(Z,+): yes. (N,+): no (1 has no inverse). (Z,*): no (0 has no inverse). (Z*,*): no (2 has no inverse in Z)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Identity element and inverse",
                "course": {
                    "title": "Identity and invertibility",
                    "theory": "In (G,*), e is the identity if e*g = g*e = g for every g. The inverse g' satisfies g*g' = g'*g = e.",
                    "widget": "formula_card",
                    "example": "In (Z,+), e=0 and the inverse of n is -n."
                },
                "text": "In (Q\\{0}, *), identify the identity element and the inverse of 3/5:",
                "template": "Identity = {0}    |    Inverse of 3/5 = {1}",
                "blanks": [["1"], ["5/3"]],
                "placeholders": ["e", "inv"],
                "explanation": "The multiplicative identity is 1; the inverse of 3/5 is 5/3."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Order of a group",
                "course": {
                    "title": "Order of a finite group",
                    "theory": "The order |G| of a finite group is its cardinality. The order of an element g is the smallest n > 0 such that g^n = e.",
                    "widget": "formula_card",
                    "example": "In Z/6Z, ord(2) = 3 because 2+2+2 = 6 ≡ 0."
                },
                "text": "In Z/5Z (addition mod 5), what is the order of 2?",
                "template": "ord(2) = {0}",
                "blanks": [["5"]],
                "placeholders": ["ord"],
                "explanation": "2,4,1,3,0 : 2+2+2+2+2 = 10 ≡ 0 (mod 5) => ord(2)=5."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Subgroup and criterion",
                "course": {
                    "title": "Subgroup H of G",
                    "theory": "H is a subgroup of G iff e ∈ H, H is closed under *, and H is closed under taking inverses.",
                    "widget": "formula_card",
                    "example": "2Z (the even integers) is a subgroup of (Z,+)."
                },
                "text": "Is H = {0, 2, 4} a subgroup of Z/6Z (addition mod 6)?",
                "template": "Subgroup? {0}  Closed under +? {1}",
                "blanks": [["yes", "Yes"], ["yes", "Yes"]],
                "placeholders": ["sg", "closed"],
                "explanation": "0+0=0, 0+2=2, 0+4=4, 2+2=4, 2+4=0, 4+4=2: all are in H => subgroup."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Lagrange's theorem",
                "course": {
                    "title": "Lagrange's theorem",
                    "theory": "If H is a finite subgroup of G, then |H| divides |G|.",
                    "widget": "formula_card",
                    "example": "If G has cardinality 12, possible subgroup orders are 1, 2, 3, 4, 6, and 12."
                },
                "text": "|G| = 15. Which subgroup orders are possible (list them)?",
                "template": "Possible orders: {0}",
                "blanks": [["1,3,5,15", "1, 3, 5, 15"]],
                "placeholders": ["orders"],
                "explanation": "Divisors of 15: 1, 3, 5, 15."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Cyclic group Z/nZ",
                "course": {
                    "title": "Cyclic group",
                    "theory": "A cyclic group is generated by a single element g: G = {e, g, g^2, ...}. Z/nZ = <1> is cyclic.",
                    "widget": "formula_card",
                    "example": "Z/4Z = {0,1,2,3} with addition mod 4."
                },
                "text": "Is Z/7Z cyclic? What is the order of its generator 1?",
                "template": "Cyclic? {0}    |    ord(1) = {1}",
                "blanks": [["yes", "Yes"], ["7"]],
                "placeholders": ["cyc", "ord"],
                "explanation": "Z/7Z = <1> with 1+1+...+1 (7 times) = 0 => cyclic, ord(1)=7."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Group homomorphism",
                "course": {
                    "title": "Homomorphism phi : G -> H",
                    "theory": "phi is a homomorphism if phi(g1 * g2) = phi(g1) * phi(g2). The kernel Ker(phi) is a normal subgroup.",
                    "widget": "formula_card",
                    "example": "exp : (R,+) -> (R>0,*) is an isomorphism (a bijective homomorphism)."
                },
                "text": "phi : Z -> Z/3Z, phi(n) = n mod 3. Find Ker(phi) (it is 3Z):",
                "template": "Ker(phi) = {0}  (set of multiples of 3)",
                "blanks": [["3Z", "3*Z"]],
                "placeholders": ["ker"],
                "explanation": "Ker(phi) = {n : n mod 3 = 0} = 3Z (multiples of 3)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Symmetric group S_3",
                "course": {
                    "title": "S_n and permutations",
                    "theory": "S_n is the group of all permutations of {1,...,n}. |S_n| = n! and S_n is non-abelian for n ≥ 3.",
                    "widget": "formula_card",
                    "example": "|S_3| = 6; S_3 is noncommutative."
                },
                "text": "Calculate |S_4| and give the number of elements of order 2 in S_3:",
                "template": "|S_4| = {0}    |    Elements of order 2 in S_3 = {1}",
                "blanks": [["24"], ["3"]],
                "placeholders": ["S4", "ord2"],
                "explanation": "|S_4|=4!=24. In S_3, transpositions (12),(13),(23) have order 2: 3 elements."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Cauchy's theorem",
                "course": {
                    "title": "Cauchy's theorem for groups",
                    "theory": "If p is a prime dividing |G|, then G has an element of order p.",
                    "widget": "formula_card",
                    "example": "|G|=12=4*3 => G contains an element of order 2 and one of order 3."
                },
                "text": "|G| = 30. Which prime element orders are guaranteed by Cauchy's theorem?",
                "template": "Guaranteed orders: {0}",
                "blanks": [["2,3,5", "2, 3, 5"]],
                "placeholders": ["orders"],
                "explanation": "30 = 2*3*5 => by Cauchy's theorem, there are elements of orders 2, 3, and 5."
            },
        ],
    },

    "rings": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Definition of a ring",
                "course": {
                    "title": "Ring (A, +, *)",
                    "theory": "(A,+) is an abelian group, and * is associative and distributive over +. If * is also commutative, the ring is commutative.",
                    "widget": "formula_card",
                    "example": "(Z, +, *), (Z/nZ, +, *), and (R[X], +, *) are rings."
                },
                "text": "Identify the additive and multiplicative identity elements of the ring (Z, +, *):",
                "template": "Additive identity = {0}    |    Multiplicative identity = {1}",
                "blanks": [["0"], ["1"]],
                "placeholders": ["zero", "one"],
                "explanation": "0 is the identity for +, and 1 is the identity for *."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Zero divisors",
                "course": {
                    "title": "Zero divisors",
                    "theory": "In a ring, a is a zero divisor if a ≠ 0 and there is some b ≠ 0 such that a*b = 0.",
                    "widget": "formula_card",
                    "example": "In Z/6Z: 2*3 = 6 ≡ 0 => 2 and 3 are zero divisors."
                },
                "text": "In Z/8Z, find a zero divisor (a ≠ 0 and a*b ≡ 0 mod 8):",
                "template": "For example: {0} * {1} ≡ 0 (mod 8)",
                "blanks": [["2", "4"], ["4", "2"]],
                "placeholders": ["a", "b"],
                "explanation": "2*4 = 8 ≡ 0 (mod 8)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Ideals",
                "course": {
                    "title": "Ideal I of A",
                    "theory": "I is an ideal of A if (I,+) is a subgroup and, for every a∈A and i∈I, a*i ∈ I and i*a ∈ I.",
                    "widget": "formula_card",
                    "example": "nZ is an ideal of Z for every integer n."
                },
                "text": "Is I = 4Z an ideal of (Z, +, *)?",
                "template": "Ideal? {0}  Since if k∈4Z and n∈Z, then nk = {1}∈4Z",
                "blanks": [["yes", "Yes"], ["4(nk/4)", "multiple of 4"]],
                "placeholders": ["ideal", "prod"],
                "explanation": "4Z is an ideal: n*(4m) = 4(nm) ∈ 4Z for every n∈Z and 4m∈4Z."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Integral domain",
                "course": {
                    "title": "Integral domain",
                    "theory": "A commutative ring is an integral domain if it has no zero divisors (ab=0 => a=0 or b=0).",
                    "widget": "formula_card",
                    "example": "Z is an integral domain; Z/6Z is not (2*3=0)."
                },
                "text": "Is Z/5Z an integral domain? (5 is prime => Z/pZ is a field => an integral domain)",
                "template": "Integral domain? {0}",
                "blanks": [["yes", "Yes"]],
                "placeholders": ["resp"],
                "explanation": "5 is prime => Z/5Z is a field => it has no zero divisors => it is an integral domain."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Polynomial ring Z[X]",
                "course": {
                    "title": "Ring Z[X]",
                    "theory": "Z[X] = {polynomials with integer coefficients}. It is an integral domain. Deg(PQ) = Deg(P) + Deg(Q).",
                    "widget": "formula_card",
                    "example": "X^2 + 1 is irreducible over Z[X]."
                },
                "text": "In Z[X], calculate (X+1)*(X-1):",
                "template": "(X+1)(X-1) = {0}",
                "blanks": [["X^2-1", "x^2-1"]],
                "placeholders": ["prod"],
                "explanation": "X^2 - 1 (difference of squares)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Principal ideal",
                "course": {
                    "title": "Principal ideal domain (PID)",
                    "theory": "A ring is a principal ideal domain if every ideal is of the form (a) = {na : n∈A}. Z and K[X] are PIDs.",
                    "widget": "formula_card",
                    "example": "In Z, the ideal (12) ∩ (8) = (gcd(12,8)) = (4)."
                },
                "text": "In Z, what is the smallest ideal containing 15 and 25?",
                "template": "Generated ideal = ({0})",
                "blanks": [["5"]],
                "placeholders": ["gen"],
                "explanation": "gcd(15,25) = 5 => the ideal is (5) = 5Z."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Quotient ring Z/nZ",
                "course": {
                    "title": "Construction of a quotient ring",
                    "theory": "A/I is the set of equivalence classes a + I, with operations induced by those of A.",
                    "widget": "formula_card",
                    "example": "Z/5Z has 5 elements {0,1,2,3,4}."
                },
                "text": "In Z/7Z, calculate 4^(-1) (the multiplicative inverse of 4):",
                "template": "4^(-1) mod 7 = {0}",
                "blanks": [["2"]],
                "placeholders": ["inv"],
                "explanation": "4*2 = 8 ≡ 1 (mod 7)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Prime and maximal ideals",
                "course": {
                    "title": "Prime and maximal ideals",
                    "theory": "P is prime if ab∈P => a∈P or b∈P. M is maximal if it is a maximal proper ideal. Maximal => prime.",
                    "widget": "formula_card",
                    "example": "In Z: prime ideals = {0} and pZ (p prime); maximal ideals = pZ."
                },
                "text": "In Z, is 7Z a prime ideal? A maximal ideal?",
                "template": "Prime? {0}    |    Maximal? {1}",
                "blanks": [["yes", "Yes"], ["yes", "Yes"]],
                "placeholders": ["prime", "max"],
                "explanation": "7 is prime => 7Z is a maximal (and therefore prime) ideal in Z."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Fundamental isomorphism theorem",
                "course": {
                    "title": "First isomorphism theorem",
                    "theory": "For a ring homomorphism phi : A -> B: A / Ker(phi) ≅ Im(phi).",
                    "widget": "formula_card",
                    "example": "phi : Z -> Z/nZ (mod n): Ker=nZ => Z/nZ ≅ Z/nZ. ✓"
                },
                "text": "phi : R[X] -> C with phi(P) = P(i). Ker(phi) = {P : P(i)=0}. What is Ker(phi)?",
                "template": "Ker(phi) = ({0})",
                "blanks": [["X^2+1", "x^2+1"]],
                "placeholders": ["ker"],
                "explanation": "X^2+1 generates the smallest ideal containing the polynomials that vanish at i."
            },
        ],
    },

    "fields": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Fields: every nonzero element is invertible",
                "course": {
                    "title": "Field (K, +, *)",
                    "theory": "A field is a commutative ring in which every nonzero element is invertible (K\\{0} is a group under *).",
                    "widget": "formula_card",
                    "example": "Q, R, C, and Z/pZ (p prime) are fields."
                },
                "text": "Which of Z, Q, Z/5Z, and Z/6Z are fields?",
                "template": "Fields: {0}",
                "blanks": [["Q, Z/5Z", "Q,Z/5Z"]],
                "placeholders": ["fields"],
                "explanation": "Z: 2 has no inverse. Z/6Z: 2*3=0 (zero divisors). Q and Z/5Z are fields."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Finite field F_p = Z/pZ",
                "course": {
                    "title": "Galois field GF(p)",
                    "theory": "For every prime p, Z/pZ is a field with p elements, denoted F_p or GF(p).",
                    "widget": "formula_card",
                    "example": "F_2 = {0,1} is the Boolean field."
                },
                "text": "In F_7 = Z/7Z, calculate 3 + 5 and 4 * 3:",
                "template": "3+5 mod 7 = {0}    |    4*3 mod 7 = {1}",
                "blanks": [["1"], ["5"]],
                "placeholders": ["sum", "prod"],
                "explanation": "8 mod 7 = 1 ; 12 mod 7 = 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Field extension (introduction)",
                "course": {
                    "title": "Field generated by a root",
                    "theory": "A field K can be extended by adjoining a root alpha of an irreducible polynomial P: K(alpha) = K[X]/(P).",
                    "widget": "formula_card",
                    "example": "R(i) = C (adjoining i, a root of X^2+1, to R)."
                },
                "text": "C = R(i) is obtained by adjoining i, a root of X^2 + ___ = 0:",
                "template": "P(X) = X^2 + {0}",
                "blanks": [["1"]],
                "placeholders": ["cst"],
                "explanation": "i^2 + 1 = 0, so P(X) = X^2 + 1."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Characteristic of a field",
                "course": {
                    "title": "Characteristic char(K)",
                    "theory": "char(K) is the smallest integer n > 0 such that n*1 = 0 (or 0 if no such integer exists). Infinite fields have characteristic 0.",
                    "widget": "formula_card",
                    "example": "char(Q)=0 ; char(F_p)=p."
                },
                "text": "Calculate char(F_5) and char(Q):",
                "template": "char(F_5) = {0}    |    char(Q) = {1}",
                "blanks": [["5"], ["0"]],
                "placeholders": ["c1", "c2"],
                "explanation": "F_5: 5*1=0 in Z/5Z => char=5. Q: n*1 ≠ 0 for every n > 0 => char=0."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Field GF(4)",
                "course": {
                    "title": "Finite field GF(p^n)",
                    "theory": "For every prime p and integer n ≥ 1, there is a unique field with p^n elements: GF(p^n).",
                    "widget": "formula_card",
                    "example": "GF(4) is constructed as F_2[X]/(X^2+X+1)."
                },
                "text": "GF(4) has ___ elements. It is constructed over F_2 using the irreducible polynomial X^2+X+1:",
                "template": "|GF(4)| = {0}",
                "blanks": [["4"]],
                "placeholders": ["size"],
                "explanation": "GF(2^2) has 2^2 = 4 elements."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Multiplicative group F_p*",
                "course": {
                    "title": "F_p* is cyclic",
                    "theory": "The multiplicative group F_p\\{0} = F_p* is cyclic of order p-1 (generated by a primitive element).",
                    "widget": "formula_card",
                    "example": "F_7* = {1,...,6}, generator g=3 (3^1=3, 3^2=2, 3^3=6, ...)."
                },
                "text": "|F_11*| = ? and the elements of order 1 (roots of x^1=1 in F_11):",
                "template": "|F_11*| = {0}    |    Elements of order 1: {1}",
                "blanks": [["10"], ["1"]],
                "placeholders": ["size", "ord1"],
                "explanation": "|F_11*| = 11-1 = 10. Only 1 has order 1 (1^1=1)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Minimal polynomial",
                "course": {
                    "title": "Minimal polynomial of alpha over K",
                    "theory": "The minimal polynomial of alpha ∈ L over K is the smallest irreducible polynomial in K[X] having alpha as a root.",
                    "widget": "formula_card",
                    "example": "The minimal polynomial of √2 over Q is X^2 - 2."
                },
                "text": "What is the minimal polynomial of √3 over Q?",
                "template": "P(X) = {0}",
                "blanks": [["X^2-3", "x^2-3"]],
                "placeholders": ["minpoly"],
                "explanation": "(√3)^2 - 3 = 0, and X^2-3 is irreducible over Q."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Extension degree [L:K]",
                "course": {
                    "title": "Degree of a field extension",
                    "theory": "[L:K] = dim_K(L) (L viewed as a vector space over K). [K(alpha):K] = deg(minimal polynomial of alpha).",
                    "widget": "formula_card",
                    "example": "[C:R] = 2 ; [Q(√2):Q] = 2."
                },
                "text": "Calculate [Q(√5):Q] and [C:Q] (Q is contained in C = Q(i,√2,...)):",
                "template": "[Q(√5):Q] = {0}    |    [C:R] = {1}",
                "blanks": [["2"], ["2"]],
                "placeholders": ["deg1", "deg2"],
                "explanation": "√5 has minimal polynomial X^2-5 of degree 2 => [Q(√5):Q]=2. C = R(i) and i has minimal polynomial X^2+1 => [C:R]=2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Galois theory (introduction)",
                "course": {
                    "title": "Galois group Gal(L/K)",
                    "theory": "Gal(L/K) is the group of K-automorphisms of L. |Gal(L/K)| = [L:K] for Galois extensions.",
                    "widget": "formula_card",
                    "example": "Gal(Q(√2)/Q) = {id, sigma} where sigma(√2)=-√2."
                },
                "text": "|Gal(Q(√2)/Q)| = ? The two automorphisms are id and sigma, where sigma(√2) = ?",
                "template": "|Gal| = {0}    |    sigma(√2) = {1}",
                "blanks": [["2"], ["-√2", "-sqrt(2)"]],
                "placeholders": ["size", "sigma"],
                "explanation": "[Q(√2):Q]=2 => Gal has 2 elements: id and conjugation σ(√2)=-√2."
            },
        ],
    },

    "morphisms": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Group homomorphism",
                "course": {
                    "title": "phi : (G,*) -> (H,o) is a homomorphism if phi(a*b) = phi(a)o phi(b)",
                    "theory": "A group homomorphism preserves the operation. Consequences: phi(e_G) = e_H and phi(a^-1) = phi(a)^-1.",
                    "widget": "formula_card",
                    "example": "phi : Z -> Z, phi(n) = 2n is a group homomorphism for (Z,+)."
                },
                "text": "phi : (Z,+) -> (Z,+) is defined by phi(n)=3n. Is it a homomorphism?",
                "template": "phi(a+b) = {0}  =  phi(a)+phi(b) = {1}  => Homomorphism? {2}",
                "blanks": [["3(a+b)", "3a+3b"], ["3a+3b"], ["yes", "Yes"]],
                "placeholders": ["lhs", "rhs", "homo"],
                "explanation": "phi(a+b)=3(a+b)=3a+3b=phi(a)+phi(b) => homomorphism."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Image and kernel",
                "course": {
                    "title": "Ker(phi) and Im(phi)",
                    "theory": "Ker(phi) = {g∈G : phi(g) = e_H} is a normal subgroup of G. Im(phi) = {phi(g) : g∈G} is a subgroup of H.",
                    "widget": "formula_card",
                    "example": "phi : Z -> Z/3Z, phi(n)=n mod 3. Ker=3Z, Im=Z/3Z."
                },
                "text": "phi : (R,+) -> (R>0,*) is defined by phi(x) = e^x. What is Ker(phi)?",
                "template": "Ker(phi) = {0}",
                "blanks": [["0", "{0}"]],
                "placeholders": ["ker"],
                "explanation": "phi(x)=1 iff e^x=1 iff x=0 => Ker = {0}."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Isomorphism",
                "course": {
                    "title": "Isomorphism (bijection + homomorphism)",
                    "theory": "phi is an isomorphism if it is a bijective homomorphism. G ≅ H means they are structurally identical.",
                    "widget": "formula_card",
                    "example": "(R,+) ≅ (R>0,*) via exp."
                },
                "text": "phi : (Z/4Z, +) -> ({1,i,-1,-i}, *) is defined by phi(k) = i^k. Is it an isomorphism?",
                "template": "Isomorphism? {0}",
                "blanks": [["yes", "Yes"]],
                "placeholders": ["iso"],
                "explanation": "phi is bijective and preserves the operation: i^(a+b) = i^a * i^b."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Endomorphism and automorphism",
                "course": {
                    "title": "Endomorphisms and automorphisms",
                    "theory": "Endomorphism: G -> G. Automorphism: an isomorphism G -> G. Aut(G) is itself a group.",
                    "widget": "formula_card",
                    "example": "phi : Z -> Z, phi(n)=-n is an automorphism of (Z,+)."
                },
                "text": "How many automorphisms does Z/5Z have (a cyclic group of order 5, with generators where phi(1) can be 1, 2, 3, or 4)?",
                "template": "|Aut(Z/5Z)| = {0}",
                "blanks": [["4"]],
                "placeholders": ["aut"],
                "explanation": "|Aut(Z/5Z)| = phi(5) = 4 (the generators of Z/5Z)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Ring homomorphism",
                "course": {
                    "title": "Ring homomorphism phi : A -> B",
                    "theory": "phi preserves + and *: phi(a+b)=phi(a)+phi(b), phi(ab)=phi(a)phi(b), phi(1_A)=1_B.",
                    "widget": "formula_card",
                    "example": "eval_a : R[X] -> R, P -> P(a) is a ring homomorphism."
                },
                "text": "phi : Z[X] -> Z is defined by phi(P) = P(2). Calculate phi(X^2 - 3X + 1):",
                "template": "phi(X^2 - 3X + 1) = {0}",
                "blanks": [["-1"]],
                "placeholders": ["val"],
                "explanation": "2^2 - 3*2 + 1 = 4 - 6 + 1 = -1."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Functor (introduction)",
                "course": {
                    "title": "Functors between categories",
                    "theory": "A functor F : C -> D maps objects to objects and morphisms to morphisms while preserving composition and identities.",
                    "widget": "formula_card",
                    "example": "The forgetful functor Ab -> Grp 'forgets' commutativity."
                },
                "text": "A functor F preserves composition: F(g∘f) = F(g)∘F(f). What is F(id_A)?",
                "template": "F(id_A) = {0}",
                "blanks": [["id_{F(A)}", "id_F(A)"]],
                "placeholders": ["fid"],
                "explanation": "A functor preserves identities: F(id_A) = id_{F(A)}."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Short exact sequence",
                "course": {
                    "title": "Short exact sequence 0 -> A -> B -> C -> 0",
                    "theory": "A sequence is exact at B if Im(A->B) = Ker(B->C). This generalizes the isomorphism theorems.",
                    "widget": "formula_card",
                    "example": "0 -> Z -2-> Z -> Z/2Z -> 0 is a short exact sequence."
                },
                "text": "In 0 -> Z -f-> Z -g-> Z/3Z -> 0, if f(n) = 3n, then what is Ker(g) = Im(f)?",
                "template": "Ker(g) = Im(f) = {0}",
                "blanks": [["3Z"]],
                "placeholders": ["ker"],
                "explanation": "Im(f) = {3n : n∈Z} = 3Z = Ker(g)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Direct product of groups",
                "course": {
                    "title": "Direct product G x H",
                    "theory": "G x H = {(g,h) : g∈G, h∈H} with componentwise operation. |G x H| = |G| * |H|.",
                    "widget": "formula_card",
                    "example": "Z/2Z x Z/3Z ≅ Z/6Z (by the Chinese remainder theorem since gcd(2,3)=1)."
                },
                "text": "|Z/2Z x Z/5Z| = ? Is this group isomorphic to Z/10Z?",
                "template": "Order = {0}    |    Isomorphic to Z/10Z? {1}",
                "blanks": [["10"], ["yes", "Yes"]],
                "placeholders": ["ord", "iso"],
                "explanation": "2*5=10 and gcd(2,5)=1 => Chinese remainder theorem => Z/2Z x Z/5Z ≅ Z/10Z."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Group representation",
                "course": {
                    "title": "Representation rho : G -> GL(V)",
                    "theory": "A representation of G on V is a homomorphism rho : G -> GL(V) (automorphisms of V).",
                    "widget": "formula_card",
                    "example": "The regular representation maps each g to the permutation of G given by multiplication."
                },
                "text": "G = Z/2Z = {0,1}. Representation on R²: rho(1) = [[−1,0],[0,1]] (reflection). What is rho(0)?",
                "template": "rho(0) = {0}",
                "blanks": [["I", "[[1,0],[0,1]]", "identity"]],
                "placeholders": ["rho0"],
                "explanation": "rho(0) = rho(identity) = I_2 (identity matrix)."
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  ADDITIONAL TOPICS (new sub-areas in existing houses)
    # ══════════════════════════════════════════════════════════════

    "linear_algebra": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Vector Space Axioms",
                "course": {
                    "title": "Vector Space",
                    "theory": "A vector space over K satisfies 8 axioms: 4 for addition and 4 for scalar multiplication.",
                    "widget": "formula_card",
                    "example": "R^n, R[X], and Mn,p(R) are vector spaces."
                },
                "text": "R^2 is a vector space. Find 2*(3,-1) + (-1)*(1,4):",
                "template": "Result = ({0}, {1})",
                "blanks": [["5"], ["-6"]],
                "placeholders": ["x", "y"],
                "explanation": "(6,-2) + (-1,-4) = (5,-6)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Vector Subspace",
                "course": {
                    "title": "Vector Subspace",
                    "theory": "F is a subspace of E if 0∈F and F is closed under addition and scalar multiplication.",
                    "widget": "formula_card",
                    "example": "Lines and planes through the origin are subspaces of R^3."
                },
                "text": "Is F = {(x,y) : y = 2x} a subspace of R^2?",
                "template": "Subspace? {0}  Contains 0? {1}  Closed? {2}",
                "blanks": [["yes", "Yes"], ["yes", "Yes"], ["yes", "Yes"]],
                "placeholders": ["sev", "zero", "stable"],
                "explanation": "(0,0): 0=2*0 ✓. For any scalar alpha, alpha*(x,2x)=(ax,2ax), so 2ax=2(ax) ✓. (x1+x2,2x1+2x2) is also in F ✓."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Linearly Independent and Spanning Sets",
                "course": {
                    "title": "Basis = Linearly Independent and Spanning Set",
                    "theory": "A basis is a linearly independent and spanning set. All bases of a vector space have the same cardinality (the dimension).",
                    "widget": "formula_card",
                    "example": "{(1,0),(0,1)} is a basis for R^2."
                },
                "text": "What are dim(R^3) and the dimension of polynomials of degree ≤ 2?",
                "template": "dim(R^3) = {0}    |    dim(R_2[X]) = {1}",
                "blanks": [["3"], ["3"]],
                "placeholders": ["d1", "d2"],
                "explanation": "R^3 has basis {e1,e2,e3}, so dim=3. R_2[X]={a+bX+cX^2} has basis {1,X,X^2}, so dim=3."
            },
        ],
        "Intermediate": [
            {
                "type": "matrix_fill",
                "step": "Step 1/3 - Linear Map and Its Matrix",
                "course": {
                    "title": "Matrix of a Linear Map",
                    "theory": "The jth column of the matrix of f in bases (B,B') contains the coordinates of f(e_j) in B'.",
                    "widget": "matrix_rule",
                    "example": "f(x,y)=(2x+y, x-3y) has matrix [[2,1],[1,-3]]."
                },
                "text": "f : R^2->R^2, f(x,y) = (3x-y, 2x+y). Find the matrix of f:",
                "cells": [["3"], ["-1"], ["2"], ["1"]],
                "placeholders": ["11", "12", "21", "22"],
                "explanation": "Column 1 = f(1,0) = (3,2); Column 2 = f(0,1) = (-1,1)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Kernel and Image of a Linear Map",
                "course": {
                    "title": "Ker(f) and Im(f)",
                    "theory": "Ker(f) = {x : f(x)=0}, Im(f) = {f(x) : x∈E}. dim(Ker) + dim(Im) = dim(E).",
                    "widget": "formula_card",
                    "example": "f is injective iff Ker(f) = {0}."
                },
                "text": "f : R^3 -> R^2 has a matrix of rank 2. What is dim(Ker(f))?",
                "template": "dim(Ker(f)) = {0}",
                "blanks": [["1"]],
                "placeholders": ["dim"],
                "explanation": "Rank-nullity theorem: 3 = dim(Ker) + 2 => dim(Ker) = 1."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Change of Basis",
                "course": {
                    "title": "Change-of-Basis Matrix P",
                    "theory": "If B' is another basis, the matrix in B' is P^{-1} M P, where P is the change-of-basis matrix from B to B'.",
                    "widget": "matrix_rule",
                    "example": "For diagonalization, P is the matrix whose columns are eigenvectors."
                },
                "text": "M = diag(2,3) in the standard basis. In a basis where P=I, M remains diag(2,3). What is P^{-1}MP?",
                "template": "P^{-1}MP = {0}",
                "blanks": [["diag(2,3)", "M"]],
                "placeholders": ["mat"],
                "explanation": "I^{-1}*diag(2,3)*I = diag(2,3) = M."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Operator Norm",
                "course": {
                    "title": "Induced Norm ||A||_2",
                    "theory": "||A||_2 = max_{||x||=1} ||Ax|| = sigma_max(A) (the largest singular value).",
                    "widget": "matrix_rule",
                    "example": "For a diagonal matrix, ||D||_2 = max|d_ii|."
                },
                "text": "A = diag(3, -5, 2). Find ||A||_2:",
                "template": "||A||_2 = {0}",
                "blanks": [["5"]],
                "placeholders": ["norm"],
                "explanation": "||A||_2 = max(3,5,2) = 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Duality and Linear Functionals",
                "course": {
                    "title": "Dual Space E* = L(E,K)",
                    "theory": "E* is the space of linear functionals (linear maps E -> K). dim(E*) = dim(E).",
                    "widget": "formula_card",
                    "example": "The trace Tr : M_n(R) -> R is a linear functional."
                },
                "text": "f(x,y) = 2x - 3y is a linear functional on R^2. Find f(1,1) and f(3,2):",
                "template": "f(1,1) = {0}    |    f(3,2) = {1}",
                "blanks": [["-1"], ["0"]],
                "placeholders": ["f1", "f2"],
                "explanation": "2*1-3*1=-1 ; 2*3-3*2=0."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Tensors and Tensor Products",
                "course": {
                    "title": "Tensor Product V ⊗ W",
                    "theory": "dim(V ⊗ W) = dim(V) * dim(W). V ⊗ W generalizes matrix products and appears in quantum physics.",
                    "widget": "formula_card",
                    "example": "dim(R^2 ⊗ R^3) = 6."
                },
                "text": "What are dim(R^3 ⊗ R^4) and dim(R^2 ⊗ R^2 ⊗ R^2)?",
                "template": "dim(R^3⊗R^4) = {0}    |    dim(R^2⊗R^2⊗R^2) = {1}",
                "blanks": [["12"], ["8"]],
                "placeholders": ["d1", "d2"],
                "explanation": "3*4=12 ; 2*2*2=8."
            },
        ],
    },

    # ── New sub-topic keys for existing subjects' new sub_houses ──

    "analytic_geo": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Distance Between Two Points",
                "course": {
                    "title": "Distance Formula",
                    "theory": "d(A,B) = sqrt((x_B-x_A)^2 + (y_B-y_A)^2).",
                    "widget": "formula_card",
                    "example": "d((0,0),(3,4)) = 5."
                },
                "text": "Find d(A(1,2), B(4,6)):",
                "template": "d(A,B) = {0}",
                "blanks": [["5"]],
                "placeholders": ["dist"],
                "explanation": "sqrt((4-1)^2+(6-2)^2) = sqrt(9+16) = 5."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Midpoint of a Segment",
                "course": {
                    "title": "Midpoint I of [AB]",
                    "theory": "I = ((x_A+x_B)/2, (y_A+y_B)/2).",
                    "widget": "formula_card",
                    "example": "Midpoint of [(0,0),(4,6)] = (2,3)."
                },
                "text": "Find the midpoint of [A(2,5), B(8,1)]:",
                "template": "I = ({0}, {1})",
                "blanks": [["5"], ["3"]],
                "placeholders": ["x", "y"],
                "explanation": "((2+8)/2, (5+1)/2) = (5, 3)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Equation of a Line",
                "course": {
                    "title": "Equation ax + by + c = 0",
                    "theory": "A line is determined by a point and a direction, or by two points.",
                    "widget": "formula_card",
                    "example": "Line y = 2x + 1: slope m=2, y-intercept b=1."
                },
                "text": "Find the equation y = mx + b of the line through (0,3) with slope 2:",
                "template": "y = {0}x + {1}",
                "blanks": [["2"], ["3"]],
                "placeholders": ["m", "b"],
                "explanation": "m=2 and the line passes through (0,3) => b=3 => y=2x+3."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Equation of a Circle",
                "course": {
                    "title": "Circle with Center (a,b) and Radius r",
                    "theory": "(x-a)^2 + (y-b)^2 = r^2.",
                    "widget": "formula_card",
                    "example": "Circle centered at (0,0) with radius 5: x^2 + y^2 = 25."
                },
                "text": "Find the equation of the circle centered at (2,-1) with radius 4:",
                "template": "(x-{0})^2 + (y+{1})^2 = {2}",
                "blanks": [["2"], ["1"], ["16"]],
                "placeholders": ["a", "b", "r2"],
                "explanation": "(x-2)^2 + (y+1)^2 = 16."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Line-Parabola Intersection",
                "course": {
                    "title": "Solving a Line-Curve System",
                    "theory": "Substitute the line equation into the parabola equation and solve the resulting polynomial.",
                    "widget": "formula_card",
                    "example": "y=x^2 and y=x+2 => x^2-x-2=0 => x=2 or x=-1."
                },
                "text": "Find the x-coordinates of the intersections of y = x^2 and y = 2x + 3:",
                "template": "x = {0}  or  x = {1}",
                "blanks": [["-1", "3"], ["3", "-1"]],
                "placeholders": ["x1", "x2"],
                "explanation": "x^2-2x-3=0 => (x-3)(x+1)=0 => x=3 or x=-1."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Direction and Normal Vectors",
                "course": {
                    "title": "Line: Direction and Normal Vectors",
                    "theory": "The line y=mx+b has direction vector (1,m) and normal vector (-m,1) (or (m,-1)).",
                    "widget": "formula_card",
                    "example": "For y=3x: direction vector (1,3), normal vector (-3,1)."
                },
                "text": "For the line y = -2x + 5, give its direction vector and normal vector:",
                "template": "Dir = (1, {0})    |    Normal = ({1}, 1)",
                "blanks": [["-2"], ["2"]],
                "placeholders": ["dy", "nx"],
                "explanation": "Direction = (1,-2); normal = (2,1) (or (-2,1), depending on convention)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Conic Sections: Ellipse",
                "course": {
                    "title": "Equation of an Ellipse",
                    "theory": "x^2/a^2 + y^2/b^2 = 1, where a > b > 0. The semiaxes are a and b.",
                    "widget": "formula_card",
                    "example": "x^2/9 + y^2/4 = 1 : a=3, b=2."
                },
                "text": "For the ellipse x^2/25 + y^2/9 = 1, find the semimajor axis a and semiminor axis b:",
                "template": "a = {0}    |    b = {1}",
                "blanks": [["5"], ["3"]],
                "placeholders": ["a", "b"],
                "explanation": "a^2=25 => a=5 ; b^2=9 => b=3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Distance from a Point to a Line",
                "course": {
                    "title": "Point-to-Line Distance",
                    "theory": "d(P, line ax+by+c=0) = |ax_0+by_0+c| / sqrt(a^2+b^2).",
                    "widget": "formula_card",
                    "example": "d((1,2), 3x+4y-5=0) = |3+8-5|/5 = 6/5."
                },
                "text": "Find the distance from the point (3,4) to the line x - y + 1 = 0:",
                "template": "d = |{0}| / sqrt(2) = {1}",
                "blanks": [["0", "3-4+1"], ["0"]],
                "placeholders": ["num", "d"],
                "explanation": "|3-4+1|/sqrt(2) = 0/sqrt(2) = 0 => the point lies on the line!"
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Affine Transformations",
                "course": {
                    "title": "Affine Transformation f(x) = Ax + t",
                    "theory": "An affine transformation is a linear map followed by a translation: f(x) = Ax + t.",
                    "widget": "formula_card",
                    "example": "A 90° rotation about (0,0): A=[[0,-1],[1,0]], t=(0,0)."
                },
                "text": "A 90° rotation maps (3,1) to (-1,3). Verify this using A*v:",
                "template": "[[0,-1],[1,0]] * (3,1) = ({0}, {1})",
                "blanks": [["-1"], ["3"]],
                "placeholders": ["x", "y"],
                "explanation": "0*3+(-1)*1=-1 ; 1*3+0*1=3."
            },
        ],
    },

    "relations": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Binary Relation",
                "course": {
                    "title": "Binary Relation on E",
                    "theory": "A binary relation R on E is a subset of E x E. aRb means (a,b)∈R.",
                    "widget": "formula_card",
                    "example": "On Z, < is a relation: (2,5) ∈ < because 2 < 5."
                },
                "text": "R = 'is divisible by' on {1,2,4,8}. Is 4R2 true?",
                "template": "4R2 (4 is divisible by 2)? {0}",
                "blanks": [["yes", "Yes", "true", "True"]],
                "placeholders": ["resp"],
                "explanation": "4 = 2*2, so 2|4 => 4 is divisible by 2 => 4R2 is true."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Properties: Reflexivity and Symmetry",
                "course": {
                    "title": "Reflexivity, Symmetry, and Transitivity",
                    "theory": "Reflexive: aRa. Symmetric: aRb => bRa. Transitive: aRb and bRc => aRc.",
                    "widget": "formula_card",
                    "example": "= is reflexive, symmetric, and transitive (an equivalence relation)."
                },
                "text": "R = 'has the same remainder modulo 3'. Is it symmetric?",
                "template": "Symmetric? {0}  Since aRb (m_a=m_b) => {1}Ra",
                "blanks": [["yes", "Yes"], ["b"]],
                "placeholders": ["sym", "bRa"],
                "explanation": "If a and b have the same remainder modulo 3, then b and a do too => symmetric."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Order Relation",
                "course": {
                    "title": "Partial Order: Reflexive, Antisymmetric, and Transitive",
                    "theory": "A partial order is reflexive, antisymmetric (aRb and bRa => a=b), and transitive.",
                    "widget": "formula_card",
                    "example": "≤ on R is a total order; ⊆ on P(E) is a partial order."
                },
                "text": "Is the relation ≤ on R antisymmetric?",
                "template": "Antisymmetric? {0}  Since a≤b and b≤a => {1}",
                "blanks": [["yes", "Yes"], ["a=b"]],
                "placeholders": ["anti", "concl"],
                "explanation": "a≤b and b≤a imply a=b => antisymmetric."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Equivalence Classes",
                "course": {
                    "title": "Equivalence Relations and Partitions",
                    "theory": "An equivalence relation (reflexive, symmetric, and transitive) partitions E into classes [a] = {b : aRb}.",
                    "widget": "formula_card",
                    "example": "Congruence modulo 3 partitions Z into {3Z, 1+3Z, 2+3Z}."
                },
                "text": "On Z, define a ~ b iff 3|(a-b). What is the equivalence class of 7?",
                "template": "[7] = {0}  (mod 3)",
                "blanks": [["1+3Z", "7 mod 3 = 1", "[1]"]],
                "placeholders": ["class"],
                "explanation": "7 = 3*2+1 => 7 ≡ 1 (mod 3) => [7] = [1] = {n : n≡1 mod 3}."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Order Relation and Hasse Diagram",
                "course": {
                    "title": "Hasse Diagram",
                    "theory": "In a Hasse diagram, place a below b if a < b with no element between them. Transitive relations are implicit.",
                    "widget": "formula_card",
                    "example": "For P({a,b}) ordered by ⊆: ∅ is below {a} and {b}, which are below {a,b}."
                },
                "text": "In P({1,2}) ordered by ⊆, how many elements are there, and what is the maximum?",
                "template": "Elements = {0}    |    Maximum = {1}",
                "blanks": [["4"], ["{1,2}"]],
                "placeholders": ["nb", "max"],
                "explanation": "P({1,2}) = {∅,{1},{2},{1,2}} -> 4 elements; max = {1,2}."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Number of Relations on E",
                "course": {
                    "title": "Number of Relations",
                    "theory": "The number of binary relations on E (|E|=n) is 2^(n^2).",
                    "widget": "formula_card",
                    "example": "|E|=2 => 2^4 = 16 relations."
                },
                "text": "How many binary relations exist on E = {1,2,3}?",
                "template": "2^({0}) = {1}",
                "blanks": [["9"], ["512"]],
                "placeholders": ["n2", "count"],
                "explanation": "|E|=3 => n^2=9 => 2^9 = 512 binary relations."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Transitive Closure",
                "course": {
                    "title": "Transitive Closure R+",
                    "theory": "The transitive closure R+ of R is the smallest transitive relation containing R. aR+b iff there is a path a->...->b.",
                    "widget": "formula_card",
                    "example": "The Floyd-Warshall algorithm computes R+."
                },
                "text": "R = {(1,2),(2,3)} on {1,2,3}. Which pair is added to R+?",
                "template": "R+ adds = {0}",
                "blanks": [["(1,3)"]],
                "placeholders": ["added"],
                "explanation": "1R2 and 2R3 => 1R+3, so we add (1,3)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Lattices",
                "course": {
                    "title": "Lattice",
                    "theory": "A lattice is a partially ordered set in which every pair has a supremum (least upper bound) and an infimum (greatest lower bound).",
                    "widget": "formula_card",
                    "example": "(P(E), ⊆) is a lattice: sup={A∪B}, inf={A∩B}."
                },
                "text": "In the lattice (N, |) ordered by divisibility, find sup(6,4) = lcm(6,4) and inf(6,4) = gcd(6,4):",
                "template": "sup = {0}    |    inf = {1}",
                "blanks": [["12"], ["2"]],
                "placeholders": ["sup", "inf"],
                "explanation": "lcm(6,4)=12; gcd(6,4)=2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - De Morgan's Laws for Sets",
                "course": {
                    "title": "De Morgan's Laws for Complements",
                    "theory": "(A ∪ B)^c = A^c ∩ B^c and (A ∩ B)^c = A^c ∪ B^c.",
                    "widget": "gate_sim",
                    "example": "Boolean analogue: NOT(P OR Q) = NOT(P) AND NOT(Q)."
                },
                "text": "If A = {1,2,3} and B = {2,3,4} in E={1,2,3,4,5}, find (A∪B)^c:",
                "template": "(A∪B)^c = {0}",
                "blanks": [["{5}", "5"]],
                "placeholders": ["comp"],
                "explanation": "A∪B = {1,2,3,4}; its complement in E is {5}."
            },
        ],
    },

    "distributions": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Bernoulli Distribution",
                "course": {
                    "title": "Bernoulli(p)",
                    "theory": "X ~ Bernoulli(p): P(X=1)=p, P(X=0)=1-p. E[X]=p, Var(X)=p(1-p).",
                    "widget": "formula_card",
                    "example": "A biased coin toss with probability of heads p=0.6."
                },
                "text": "X ~ Bernoulli(0.4). Find E[X] and Var(X):",
                "template": "E[X] = {0}    |    Var(X) = {1}",
                "blanks": [["0.4", ".4"], ["0.24", ".24"]],
                "placeholders": ["EX", "VX"],
                "explanation": "E[X]=0.4 ; Var=0.4*0.6=0.24."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Binomial Distribution B(n,p)",
                "course": {
                    "title": "Binomial(n,p)",
                    "theory": "X ~ B(n,p): P(X=k) = C(n,k)*p^k*(1-p)^(n-k). E[X]=np, Var=np(1-p).",
                    "widget": "formula_card",
                    "example": "X = number of heads in 10 tosses (p=0.5): E[X]=5."
                },
                "text": "X ~ B(20, 0.3). Find E[X] and Var(X):",
                "template": "E[X] = {0}    |    Var(X) = {1}",
                "blanks": [["6"], ["4.2"]],
                "placeholders": ["EX", "VX"],
                "explanation": "E[X]=20*0.3=6 ; Var=20*0.3*0.7=4.2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Geometric Distribution",
                "course": {
                    "title": "Geometric(p)",
                    "theory": "X = number of trials until the first success. P(X=k) = p*(1-p)^(k-1). E[X]=1/p.",
                    "widget": "formula_card",
                    "example": "The number of rolls until the first 6 on a die: E[X]=6."
                },
                "text": "X ~ Geometric(0.25). Find E[X] and P(X=1):",
                "template": "E[X] = {0}    |    P(X=1) = {1}",
                "blanks": [["4"], ["0.25", ".25"]],
                "placeholders": ["EX", "P1"],
                "explanation": "E[X]=1/0.25=4 ; P(X=1)=p=0.25."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Poisson Distribution",
                "course": {
                    "title": "Poisson(lambda)",
                    "theory": "X ~ Poisson(λ): P(X=k) = e^(-λ)*λ^k/k!. E[X]=Var(X)=λ.",
                    "widget": "formula_card",
                    "example": "Number of calls per minute when the average is 3: λ=3."
                },
                "text": "X ~ Poisson(2). Find P(X=0) and E[X]:",
                "template": "P(X=0) = e^{-2} ≈ {0}    |    E[X] = {1}",
                "blanks": [["0.135", "0.1353"], ["2"]],
                "placeholders": ["P0", "EX"],
                "explanation": "P(X=0)=e^{-2}≈0.135 ; E[X]=λ=2."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Normal Distribution N(mu, sigma^2)",
                "course": {
                    "title": "Normal (Gaussian) Distribution",
                    "theory": "X ~ N(µ, σ²): a bell-shaped curve symmetric about µ. 68% of values lie in [µ-σ, µ+σ].",
                    "widget": "formula_card",
                    "example": "X ~ N(0,1) is the standard normal distribution. P(-1≤Z≤1) ≈ 0.68."
                },
                "text": "X ~ N(10, 4). Find E[X] and sigma (standard deviation):",
                "template": "E[X] = {0}    |    sigma = {1}",
                "blanks": [["10"], ["2"]],
                "placeholders": ["mu", "sigma"],
                "explanation": "E[X]=µ=10 ; sigma=sqrt(4)=2."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Standardization",
                "course": {
                    "title": "Standardized Variable Z = (X-µ)/σ",
                    "theory": "If X ~ N(µ,σ²), then Z=(X-µ)/σ ~ N(0,1) (the standard normal distribution).",
                    "widget": "formula_card",
                    "example": "P(X≤a) = P(Z≤(a-µ)/σ) = Φ((a-µ)/σ)."
                },
                "text": "X ~ N(5, 9). Express P(X ≤ 8) in terms of Φ (N(0,1)):",
                "template": "P(X≤8) = Φ({0})",
                "blanks": [["1"]],
                "placeholders": ["z"],
                "explanation": "z = (8-5)/3 = 1 => P(X≤8) = Φ(1)."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Exponential Distribution",
                "course": {
                    "title": "Exponential(λ)",
                    "theory": "X ~ Exp(λ): f(x) = λe^{-λx} for x≥0. E[X]=1/λ, Var=1/λ². It has the memoryless property.",
                    "widget": "formula_card",
                    "example": "The lifetime of an electronic component."
                },
                "text": "X ~ Exp(0.5). Find E[X], Var(X), and P(X>2) = e^{-λ*2}:",
                "template": "E[X] = {0}    |    P(X>2) = e^{-1} ≈ {1}",
                "blanks": [["2"], ["0.368", "0.3679"]],
                "placeholders": ["EX", "PX"],
                "explanation": "E[X]=1/0.5=2 ; P(X>2)=e^{-0.5*2}=e^{-1}≈0.368."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Central Limit Theorem",
                "course": {
                    "title": "CLT: X̄_n -> N(µ, σ²/n)",
                    "theory": "For iid X_i with mean µ and variance σ², X̄_n = (1/n)Σ X_i is asymptotically N(µ, σ²/n).",
                    "widget": "formula_card",
                    "example": "For n=100 die rolls: X̄ ≈ N(3.5, 35/12/100)."
                },
                "text": "X_i ~ Bernoulli(0.5). For n=100, find E[X̄] and Var(X̄):",
                "template": "E[X̄] = {0}    |    Var(X̄) = {1}",
                "blanks": [["0.5", ".5"], ["0.0025", "1/400"]],
                "placeholders": ["mu", "sigma2"],
                "explanation": "E[X̄]=p=0.5 ; Var(X̄)=p(1-p)/n=0.25/100=0.0025."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Chi-Square Distribution and Statistical Tests",
                "course": {
                    "title": "Chi-Square Distribution χ²(k)",
                    "theory": "If iid Z_i ~ N(0,1), then Σ Z_i^2 ~ χ²(k) (k degrees of freedom). E[X]=k, Var=2k.",
                    "widget": "formula_card",
                    "example": "Goodness-of-fit test: the statistic T ~ χ²(k-1) under H0."
                },
                "text": "X ~ χ²(5). Find E[X] and Var(X):",
                "template": "E[X] = {0}    |    Var(X) = {1}",
                "blanks": [["5"], ["10"]],
                "placeholders": ["EX", "VX"],
                "explanation": "E[X]=k=5 ; Var=2k=10."
            },
        ],
    },

    "complexity": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Big-O Notation",
                "course": {
                    "title": "Asymptotic Complexity O(f(n))",
                    "theory": "f(n) = O(g(n)) means |f(n)| ≤ C*g(n) for sufficiently large n. Keep the dominant term.",
                    "widget": "py_sandbox",
                    "example": "3n^2 + 5n + 1 = O(n^2)."
                },
                "text": "Express in Big-O notation: 4n^3 + 2n^2 - n + 100:",
                "template": "O({0})",
                "blanks": [["n^3"]],
                "placeholders": ["f"],
                "explanation": "The dominant term is n^3."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Loop Complexity",
                "course": {
                    "title": "Counting Operations",
                    "theory": "A loop running n times: O(n). Nested loops running n*n times: O(n^2). Halving the value each iteration: O(log n).",
                    "widget": "py_sandbox",
                    "example": "while n > 0: n //= 2 -> log_2(n) iterations."
                },
                "text": "What is the complexity of while k < n: k *= 2, starting with k = 1?",
                "template": "O({0})",
                "blanks": [["log n", "log(n)"]],
                "placeholders": ["f"],
                "explanation": "k doubles each iteration: log_2(n) iterations => O(log n)."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Complexity Hierarchy",
                "course": {
                    "title": "Common Complexity Classes",
                    "theory": "O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n) < O(n!)",
                    "widget": "py_sandbox",
                    "example": "Merge sort: O(n log n); bubble sort: O(n^2)."
                },
                "text": "Order from fastest to slowest: O(n!), O(n^2), O(log n), O(2^n):",
                "template": "Order: {0}",
                "blanks": [["O(log n), O(n^2), O(2^n), O(n!)"]],
                "placeholders": ["order"],
                "explanation": "For sufficiently large n, log n < n^2 < 2^n < n!."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Recurrence Complexity (Master Theorem)",
                "course": {
                    "title": "Master Theorem T(n) = aT(n/b) + f(n)",
                    "theory": "Case 1: f=O(n^c) with c < log_b(a) => T=O(n^{log_b a}). Case 2: f=Theta(n^{log_b a}) => T=O(n^{log_b a} log n).",
                    "widget": "py_sandbox",
                    "example": "Merge sort: T(n)=2T(n/2)+n, a=b=2, log_2(2)=1, f=n => case 2 => O(n log n)."
                },
                "text": "T(n) = 4T(n/2) + n. Identify a, b, and the solution (case 1 of the Master Theorem):",
                "template": "a={0}, b={1}  =>  T(n) = O({2})",
                "blanks": [["4"], ["2"], ["n^2"]],
                "placeholders": ["a", "b", "T"],
                "explanation": "log_2(4)=2 > 1 (the exponent of n) => case 1 => T=O(n^2)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - P vs NP",
                "course": {
                    "title": "Complexity Classes P and NP",
                    "theory": "P = problems solvable in polynomial time. NP = problems verifiable in polynomial time. P ⊆ NP (whether P=NP remains unknown).",
                    "widget": "py_sandbox",
                    "example": "Sorting ∈ P; the decision version of the traveling salesperson problem ∈ NP."
                },
                "text": "Verifying a solution to the knapsack problem takes O(n). Which class does this problem belong to?",
                "template": "Class: {0}",
                "blanks": [["NP"]],
                "placeholders": ["class"],
                "explanation": "A solution verifiable in O(n) means the problem belongs to NP."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Space Complexity",
                "course": {
                    "title": "Space Complexity O(S(n))",
                    "theory": "Space complexity measures the auxiliary memory used. Recursive DFS on a graph with n nodes uses an O(n) call stack.",
                    "widget": "py_sandbox",
                    "example": "Merge sort: O(n) auxiliary space; in-place sort: O(1)."
                },
                "text": "An algorithm creates an n x n array. What is its space complexity?",
                "template": "O({0})",
                "blanks": [["n^2"]],
                "placeholders": ["space"],
                "explanation": "An n x n array has n^2 entries => O(n^2) space."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - NP-Completeness",
                "course": {
                    "title": "NP-Completeness and Reductions",
                    "theory": "A problem is NP-complete if it is in NP and every problem in NP can be reduced to it in polynomial time.",
                    "widget": "py_sandbox",
                    "example": "SAT, Clique, Vertex Cover, and Partition are NP-complete."
                },
                "text": "If P ≠ NP, can 3-SAT be solved in polynomial time?",
                "template": "No, because 3-SAT is {0}",
                "blanks": [["NP-complete", "NP-complete (NPC)"]],
                "placeholders": ["class"],
                "explanation": "3-SAT is NP-complete, so it cannot be solved in polynomial time if P≠NP."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Amortized Analysis",
                "course": {
                    "title": "Amortized Complexity",
                    "theory": "Amortized analysis gives the average cost per operation over a sequence of n operations, even when some operations are expensive.",
                    "widget": "py_sandbox",
                    "example": "A dynamic array that doubles in size has O(1) amortized cost per push."
                },
                "text": "A dynamic array doubles in size when full. n pushes cost O(n) in total. What is the amortized cost per push?",
                "template": "O({0}) per operation",
                "blanks": [["1"]],
                "placeholders": ["cost"],
                "explanation": "The total cost of n operations is O(n) => O(1) amortized per operation."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Karatsuba's Algorithm",
                "course": {
                    "title": "Karatsuba Fast Multiplication",
                    "theory": "Karatsuba multiplies two n-digit integers in O(n^{log_2 3}) ≈ O(n^{1.585}) time using T(n)=3T(n/2)+O(n).",
                    "widget": "py_sandbox",
                    "example": "Faster than the O(n^2) schoolbook method for large n."
                },
                "text": "T(n) = 3T(n/2) + n. By the Master Theorem, T(n) = O(n^?) (log_2 3 ≈ 1.585):",
                "template": "T(n) = O(n^{0})",
                "blanks": [["log2(3)", "1.585", "log_2(3)"]],
                "placeholders": ["exp"],
                "explanation": "a=3, b=2, log_2(3)≈1.585 > 1 => case 1 => T=O(n^{log_2 3})."
            },
        ],
    },

    "floats": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - IEEE 754 Representation",
                "course": {
                    "title": "IEEE 754 Floating-Point Format (Single Precision)",
                    "theory": "32 bits: 1 sign bit, 8 exponent bits (biased by 127), and 23 fraction bits. Value = (-1)^s * 2^(e-127) * 1.f.",
                    "widget": "bit_weights",
                    "example": "1.5 = 1.1 in binary = 2^0 * 1.1 => e=127, f=100...0."
                },
                "text": "How many sign, exponent, and fraction bits does a 32-bit floating-point number have?",
                "template": "Sign = {0}    |    Exponent = {1}    |    Fraction = {2}",
                "blanks": [["1"], ["8"], ["23"]],
                "placeholders": ["s", "e", "m"],
                "explanation": "1 + 8 + 23 = 32 bits (single precision)."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Double Precision (64 Bits)",
                "course": {
                    "title": "IEEE 754 Double Precision",
                    "theory": "64 bits: 1 sign bit, 11 exponent bits (biased by 1023), and 52 fraction bits.",
                    "widget": "bit_weights",
                    "example": "Python/NumPy float64 uses this format."
                },
                "text": "How many fraction bits does a 64-bit floating-point number have?",
                "template": "Fraction = {0} bits  =>  ~{1} significant decimal digits",
                "blanks": [["52"], ["15", "15-16"]],
                "placeholders": ["m", "dec"],
                "explanation": "52 fraction bits ≈ log10(2^52) ≈ 15-16 decimal digits."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Special Values",
                "course": {
                    "title": "NaN, ±Inf, Zero",
                    "theory": "IEEE 754 reserves special patterns: an all-ones exponent and zero fraction means ±∞; a nonzero fraction means NaN.",
                    "widget": "bit_weights",
                    "example": "1.0 / 0.0 = +Inf ; 0.0 / 0.0 = NaN."
                },
                "text": "In Python, 1.0/0.0 raises an exception, but what is the result for a C float?",
                "template": "Result = {0}",
                "blanks": [["inf", "+inf", "+Inf", "Inf"]],
                "placeholders": ["res"],
                "explanation": "In C (IEEE 754), 1.0f/0.0f = +Inf under the standard."
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Rounding Error and Machine Epsilon",
                "course": {
                    "title": "Machine Epsilon (eps)",
                    "theory": "For double precision, eps = 2^{-52} ≈ 2.22e-16 is the smallest ε such that 1.0 + ε ≠ 1.0 in float64.",
                    "widget": "bit_weights",
                    "example": "1.0 + eps/2 == 1.0 in floating-point arithmetic!"
                },
                "text": "eps ≈ 2^{-52} for float64. For float32, eps = 2^{-23} ≈ ___:",
                "template": "eps_32 ≈ {0}",
                "blanks": [["1.19e-7", "1.2e-7"]],
                "placeholders": ["eps"],
                "explanation": "2^{-23} ≈ 1.19 * 10^{-7}."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Catastrophic Cancellation",
                "course": {
                    "title": "Catastrophic Cancellation",
                    "theory": "Subtracting two very close numbers amplifies relative error (catastrophic cancellation). Example: sqrt(1+ε)-1.",
                    "widget": "bit_weights",
                    "example": "1.0000001 - 1.0000000: 7 decimal digits of precision are lost."
                },
                "text": "Using 8-digit base-10 precision, how many significant digits remain in 1.00000001 - 0.99999999?",
                "template": "Significant digits = {0}",
                "blanks": [["1"]],
                "placeholders": ["sig"],
                "explanation": "The result is 0.00000002 = 2e-8: one significant digit."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Comparing Floating-Point Numbers",
                "course": {
                    "title": "Avoiding == for Floating-Point Numbers",
                    "theory": "Never test a == b for floating-point numbers. Use |a - b| < eps * max(|a|,|b|).",
                    "widget": "py_sandbox",
                    "example": "In Python, 0.1 + 0.2 == 0.3 is False!"
                },
                "text": "In Python, 0.1 + 0.2 == 0.3 evaluates to ___. What is the actual difference?",
                "template": "0.1+0.2 == 0.3: {0}  |  difference ≈ {1}",
                "blanks": [["False"], ["5.5e-17", "4e-17", "5e-17"]],
                "placeholders": ["eq", "diff"],
                "explanation": "False, because 0.1+0.2 = 0.30000000000000004 in IEEE 754."
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Kahan's Algorithm (Compensated Summation)",
                "course": {
                    "title": "Kahan Summation",
                    "theory": "Naive summation of n numbers accumulates O(n*eps) error. Kahan summation reduces this to O(eps) by maintaining a compensation term.",
                    "widget": "py_sandbox",
                    "example": "Important in numerical linear algebra."
                },
                "text": "For naive summation of n=1000 terms, the error is O(n*eps) ≈ 1000 * 2.2e-16 ≈ ___",
                "template": "Error ≈ {0}",
                "blanks": [["2.2e-13", "2e-13"]],
                "placeholders": ["err"],
                "explanation": "1000 * 2.22e-16 ≈ 2.22e-13."
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Floating-Point Number in Memory",
                "course": {
                    "title": "Encoding 0.75 in IEEE 754 (32 Bits)",
                    "theory": "0.75 = 0.11 in binary = 1.1 * 2^{-1}. Sign=0, exponent=126 (127-1), fraction=100...0.",
                    "widget": "bit_weights",
                    "example": "126 in binary = 01111110."
                },
                "text": "0.75 = 1.1 * 2^{e-127}, where e = ? (biased exponent):",
                "template": "e = {0}  (since the actual exponent = {1})",
                "blanks": [["126"], ["-1"]],
                "placeholders": ["e_stored", "e_real"],
                "explanation": "0.75 = 1.5 * 2^{-1}... wait: 0.75 = 0.11_2 = 1.1_2 * 2^{-1}. Actual exponent=-1, stored exponent=126."
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Number of Representable Floating-Point Values",
                "course": {
                    "title": "Floating-Point Density",
                    "theory": "In [2^e, 2^{e+1}), 32-bit floating-point values are spaced 2^{e-23} apart (ulp). The density decreases for larger numbers.",
                    "widget": "bit_weights",
                    "example": "In [1,2): 2^23 ≈ 8 million representable 32-bit floating-point values."
                },
                "text": "Approximately how many distinct 32-bit floating-point values exist (excluding NaN and Inf)?",
                "template": "≈ {0} billion",
                "blanks": [["4", "4.3"]],
                "placeholders": ["count"],
                "explanation": "There are 2^32 ≈ 4.3 billion bit patterns; excluding NaN and Inf leaves approximately 4 billion values."
            },
        ],
    },

    "math_functions": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Evaluate a Function",
                "course": {
                    "title": "Function Notation",
                    "theory": "To evaluate f(a), substitute a for every x in the rule for f.",
                    "widget": "formula_card",
                    "example": "If f(x) = 2x + 1, then f(3) = 2(3) + 1.",
                },
                "text": "If f(x) = 2x + 1, find f(3).",
                "template": "f(3) = {0}",
                "blanks": [["7"]],
                "placeholders": ["output"],
                "explanation": "Substitute 3: 2(3) + 1 = 7.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Square Rule",
                "course": {
                    "title": "Substituting into a Rule",
                    "theory": "A function's output is found by replacing its input variable with the given value.",
                    "widget": "formula_card",
                    "example": "For h(x) = x^2 - 1, h(4) = 4^2 - 1.",
                },
                "text": "For g(x) = x^2 - 4, find g(3).",
                "template": "g(3) = {0}",
                "blanks": [["5"]],
                "placeholders": ["output"],
                "explanation": "g(3) = 3^2 - 4 = 9 - 4 = 5.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Negative Inputs",
                "course": {
                    "title": "Signed Function Inputs",
                    "theory": "Substitute negative inputs using parentheses so their signs are handled correctly.",
                    "widget": "formula_card",
                    "example": "For p(x) = 3x, p(-2) = 3(-2).",
                },
                "text": "If p(x) = 3x, find p(-2).",
                "template": "p(-2) = {0}",
                "blanks": [["-6"]],
                "placeholders": ["output"],
                "explanation": "Multiply 3 by -2 to get -6.",
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Composite Functions",
                "course": {
                    "title": "Function Composition",
                    "theory": "In f(g(x)), evaluate the inner function g first, then use that result as the input to f.",
                    "widget": "formula_card",
                    "example": "If f(x) = x + 1 and g(x) = 2x, then f(g(2)) = f(4).",
                },
                "text": "Let f(x) = x + 4 and g(x) = 2x. Find f(g(3)).",
                "template": "f(g(3)) = {0}",
                "blanks": [["10"]],
                "placeholders": ["output"],
                "explanation": "First g(3) = 6, then f(6) = 6 + 4 = 10.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Inverse Input",
                "course": {
                    "title": "Inverse Functions",
                    "theory": "An inverse function reverses the input-output mapping of the original function.",
                    "widget": "formula_card",
                    "example": "If f(2) = 7, then f^-1(7) = 2.",
                },
                "text": "If f(x) = 3x - 5, find f^-1(7).",
                "template": "f^-1(7) = {0}",
                "blanks": [["4"]],
                "placeholders": ["input"],
                "explanation": "Solve 3x - 5 = 7: x = 4.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Domain Restriction",
                "course": {
                    "title": "Domain of a Rational Function",
                    "theory": "A denominator cannot be zero, so exclude any input that makes it zero.",
                    "widget": "formula_card",
                    "example": "For r(x) = 1/(x - 4), x cannot equal 4.",
                },
                "text": "For h(x) = 1/(x - 2), which input is excluded from the domain?",
                "template": "x cannot equal {0}",
                "blanks": [["2"]],
                "placeholders": ["excluded input"],
                "explanation": "The denominator x - 2 is zero when x = 2.",
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Quadratic Function Value",
                "course": {
                    "title": "Evaluating a Polynomial Function",
                    "theory": "Evaluate polynomial functions by substituting the input into every occurrence of the variable.",
                    "widget": "formula_card",
                    "example": "For q(x) = x^2 + 2x, q(3) = 3^2 + 2(3).",
                },
                "text": "If f(x) = 2x^2 - 3x + 1, find f(2).",
                "template": "f(2) = {0}",
                "blanks": [["3"]],
                "placeholders": ["output"],
                "explanation": "2(2^2) - 3(2) + 1 = 8 - 6 + 1 = 3.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Radical Domain",
                "course": {
                    "title": "Domain of a Square Root",
                    "theory": "For real-valued square roots, the expression inside the root must be nonnegative.",
                    "widget": "formula_card",
                    "example": "sqrt(x - 5) requires x >= 5.",
                },
                "text": "For f(x) = sqrt(x - 1), what is the smallest allowed real input?",
                "template": "x >= {0}",
                "blanks": [["1"]],
                "placeholders": ["minimum input"],
                "explanation": "Require x - 1 >= 0, so x >= 1.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Find the Inverse Rule",
                "course": {
                    "title": "Finding an Inverse Rule",
                    "theory": "Swap x and y in the function rule, then solve for y to obtain the inverse.",
                    "widget": "formula_card",
                    "example": "For f(x) = x - 2, swap variables and solve to get f^-1(x) = x + 2.",
                },
                "text": "Find the inverse rule for f(x) = (x - 4)/3.",
                "template": "f^-1(x) = {0}",
                "blanks": [["3x+4", "3*x+4"]],
                "placeholders": ["inverse rule"],
                "explanation": "Write y = (x - 4)/3, swap x and y, then solve: y = 3x + 4.",
            },
        ],
    },
    "math_calculus": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Direct Limit",
                "course": {
                    "title": "Limits by Substitution",
                    "theory": "When a function is continuous at a point, its limit there equals its value at that point.",
                    "widget": "formula_card",
                    "example": "lim(x->2) (x + 4) = 6.",
                },
                "text": "Evaluate lim(x->2) (x + 3).",
                "template": "Limit = {0}",
                "blanks": [["5"]],
                "placeholders": ["limit"],
                "explanation": "Substitute x = 2: 2 + 3 = 5.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Power Rule",
                "course": {
                    "title": "Power Rule for Derivatives",
                    "theory": "For a constant n, the derivative of x^n is n*x^(n-1).",
                    "widget": "formula_card",
                    "example": "The derivative of x^3 is 3x^2.",
                },
                "text": "Find the derivative of f(x) = x^2 at x = 3.",
                "template": "f'(3) = {0}",
                "blanks": [["6"]],
                "placeholders": ["slope"],
                "explanation": "f'(x) = 2x, so f'(3) = 6.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Constant Integral",
                "course": {
                    "title": "Integrating a Constant",
                    "theory": "The definite integral of a constant c over [a,b] is c times the interval length.",
                    "widget": "formula_card",
                    "example": "The integral of 2 from 0 to 3 is 2(3 - 0) = 6.",
                },
                "text": "Evaluate the integral of 3 from x = 0 to x = 2.",
                "template": "Integral = {0}",
                "blanks": [["6"]],
                "placeholders": ["area"],
                "explanation": "A height of 3 across width 2 gives area 3 * 2 = 6.",
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Polynomial Derivative",
                "course": {
                    "title": "Term-by-Term Differentiation",
                    "theory": "Differentiate each power term separately using the power rule; constants differentiate to zero.",
                    "widget": "formula_card",
                    "example": "The derivative of x^3 + 4x is 3x^2 + 4.",
                },
                "text": "For f(x) = x^3 - 2x, find f'(2).",
                "template": "f'(2) = {0}",
                "blanks": [["10"]],
                "placeholders": ["slope"],
                "explanation": "f'(x) = 3x^2 - 2, so f'(2) = 12 - 2 = 10.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Removable Limit",
                "course": {
                    "title": "Factoring to Evaluate a Limit",
                    "theory": "Factor and cancel a common term before evaluating a limit when direct substitution gives 0/0.",
                    "widget": "formula_card",
                    "example": "lim(x->a) (x^2-a^2)/(x-a) = 2a.",
                },
                "text": "Evaluate lim(x->3) (x^2 - 9)/(x - 3).",
                "template": "Limit = {0}",
                "blanks": [["6"]],
                "placeholders": ["limit"],
                "explanation": "Factor x^2 - 9 = (x - 3)(x + 3), then evaluate x + 3 at 3.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Tangent Slope",
                "course": {
                    "title": "Slope of a Tangent",
                    "theory": "The derivative evaluated at x=a gives the slope of the tangent line at that input.",
                    "widget": "formula_card",
                    "example": "For f(x) = x^2, the tangent slope at x=2 is f'(2) = 4.",
                },
                "text": "Find the tangent slope to f(x) = x^2 + 2x at x = 1.",
                "template": "f'(1) = {0}",
                "blanks": [["4"]],
                "placeholders": ["slope"],
                "explanation": "f'(x) = 2x + 2, so f'(1) = 4.",
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Chain Rule",
                "course": {
                    "title": "Chain Rule",
                    "theory": "For a composite function f(g(x)), differentiate the outer function and multiply by the derivative of the inner function.",
                    "widget": "formula_card",
                    "example": "The derivative of (2x + 1)^3 is 6(2x + 1)^2.",
                },
                "text": "For y = (3x + 1)^2, find dy/dx at x = 1.",
                "template": "dy/dx at x=1 = {0}",
                "blanks": [["24"]],
                "placeholders": ["derivative"],
                "explanation": "dy/dx = 6(3x + 1); at x = 1 this is 6 * 4 = 24.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Definite Integral",
                "course": {
                    "title": "Power Rule for Integration",
                    "theory": "An antiderivative of x^n is x^(n+1)/(n+1), for n not equal to -1.",
                    "widget": "formula_card",
                    "example": "An antiderivative of 2x is x^2.",
                },
                "text": "Evaluate the integral of 2x from x = 0 to x = 2.",
                "template": "Integral = {0}",
                "blanks": [["4"]],
                "placeholders": ["area"],
                "explanation": "An antiderivative is x^2; evaluate 2^2 - 0^2 = 4.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Critical Point",
                "course": {
                    "title": "Critical Points",
                    "theory": "A differentiable function can have a critical point where its derivative equals zero.",
                    "widget": "formula_card",
                    "example": "For f(x) = x^2 - 4x, solve f'(x) = 2x - 4 = 0.",
                },
                "text": "Find the critical input of f(x) = x^2 - 6x + 2.",
                "template": "f'(x) = 0 at x = {0}",
                "blanks": [["3"]],
                "placeholders": ["critical input"],
                "explanation": "f'(x) = 2x - 6; setting it to zero gives x = 3.",
            },
        ],
    },

    "function_graphs": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Read a Point",
                "course": {"title": "Inputs and Outputs", "theory": "A point (x, y) on a function graph means f(x) = y.", "widget": "formula_card", "example": "The point (2, 5) means f(2) = 5."},
                "text": "The line y = 2x - 1 passes through which y-value when x = 3?",
                "template": "y = {0}",
                "blanks": [["5"]],
                "placeholders": ["y-value"],
                "explanation": "Substitute x = 3: y = 2(3) - 1 = 5.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Find a Vertex Height",
                "course": {"title": "Vertex Form", "theory": "For y = a(x - h)^2 + k, the vertex is (h, k).", "widget": "formula_card", "example": "y = (x - 1)^2 + 3 has vertex (1, 3)."},
                "text": "What is the minimum y-value of y = x^2 + 4?",
                "template": "Minimum y = {0}",
                "blanks": [["4"]],
                "placeholders": ["minimum"],
                "explanation": "The graph of x^2 has minimum 0; shifting it up 4 makes the minimum 4.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Read the Y-Intercept",
                "course": {"title": "Y-Intercept", "theory": "The y-intercept is the output when x = 0.", "widget": "formula_card", "example": "For y = 5x - 2, the y-intercept is -2."},
                "text": "Find the y-intercept of y = 3x + 2.",
                "template": "Y-intercept = {0}",
                "blanks": [["2"]],
                "placeholders": ["intercept"],
                "explanation": "At x = 0, y = 3(0) + 2 = 2.",
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Horizontal Shift",
                "course": {"title": "Shifted Parabolas", "theory": "In y = (x - h)^2 + k, the vertex has x-coordinate h and y-coordinate k.", "widget": "formula_card", "example": "y = (x - 4)^2 has vertex x-coordinate 4."},
                "text": "What is the x-coordinate of the vertex of y = (x - 2)^2 + 1?",
                "template": "Vertex x-coordinate = {0}",
                "blanks": [["2"]],
                "placeholders": ["x-coordinate"],
                "explanation": "The expression x - 2 shifts the vertex to x = 2.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Minimum After a Shift",
                "course": {"title": "Vertical Shifts", "theory": "Adding k outside a squared term shifts its graph vertically by k.", "widget": "formula_card", "example": "The minimum of (x + 3)^2 - 2 is -2."},
                "text": "Find the minimum value of y = (x + 1)^2 - 5.",
                "template": "Minimum y = {0}",
                "blanks": [["-5"]],
                "placeholders": ["minimum"],
                "explanation": "The squared term is at least 0, so the smallest output is -5.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Axis of Symmetry",
                "course": {"title": "Parabola Symmetry", "theory": "The vertical axis of symmetry of a parabola in vertex form passes through its vertex.", "widget": "formula_card", "example": "y = 2(x - 4)^2 + 1 has axis x = 4."},
                "text": "Find the axis of symmetry of y = -2(x - 3)^2 + 4.",
                "template": "x = {0}",
                "blanks": [["3"]],
                "placeholders": ["axis"],
                "explanation": "The vertex has x-coordinate 3, so its axis is x = 3.",
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Range from a Vertex",
                "course": {"title": "Range of a Parabola", "theory": "An upward-opening parabola includes every output at or above its vertex value.", "widget": "formula_card", "example": "The range of (x - 1)^2 + 2 is y >= 2."},
                "text": "For y = (x - 2)^2 + 1, what is the least value in its range?",
                "template": "Least y = {0}",
                "blanks": [["1"]],
                "placeholders": ["least output"],
                "explanation": "The squared term is at least 0, so the least output is 1.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Number of Roots",
                "course": {"title": "Graph and Roots", "theory": "The real roots of a function are the x-values where its graph crosses or touches the x-axis.", "widget": "formula_card", "example": "y = (x - 2)^2 has one distinct real root."},
                "text": "How many distinct real x-intercepts does y = (x - 1)^2 - 9 have?",
                "template": "Number of x-intercepts = {0}",
                "blanks": [["2"]],
                "placeholders": ["count"],
                "explanation": "Set y = 0: (x - 1)^2 = 9 gives x = -2 and x = 4.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Maximum from a Vertex",
                "course": {"title": "Downward-Opening Parabolas", "theory": "A downward-opening parabola has a maximum at its vertex.", "widget": "formula_card", "example": "The maximum of -(x + 2)^2 + 6 is 6."},
                "text": "Find the maximum value of y = -3(x + 2)^2 + 7.",
                "template": "Maximum y = {0}",
                "blanks": [["7"]],
                "placeholders": ["maximum"],
                "explanation": "The squared term is minimized at 0, giving the maximum output 7.",
            },
        ],
    },
    "function_composition": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Apply the Inner Function",
                "course": {"title": "Composition Order", "theory": "For f(g(x)), calculate g(x) first, then apply f to that result.", "widget": "formula_card", "example": "If g(2) = 5 and f(5) = 8, then f(g(2)) = 8."},
                "text": "Let f(x) = 2x and g(x) = x + 3. Find f(g(2)).",
                "template": "f(g(2)) = {0}",
                "blanks": [["10"]],
                "placeholders": ["output"],
                "explanation": "g(2) = 5, then f(5) = 2(5) = 10.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Reverse the Composition",
                "course": {"title": "Order Matters", "theory": "Changing f(g(x)) to g(f(x)) can change the result; evaluate the named inner function first.", "widget": "formula_card", "example": "Evaluate f(g(1)) by finding g(1) before using f."},
                "text": "Let f(x) = x + 1 and g(x) = 3x. Find g(f(2)).",
                "template": "g(f(2)) = {0}",
                "blanks": [["9"]],
                "placeholders": ["output"],
                "explanation": "f(2) = 3, then g(3) = 3(3) = 9.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Compose with a Square",
                "course": {"title": "Composing Nonlinear Rules", "theory": "The output of the inner function becomes the input to the outer function.", "widget": "formula_card", "example": "If f(x) = x^2 and g(2) = 3, then f(g(2)) = 9."},
                "text": "Let f(x) = x^2 and g(x) = x - 1. Find f(g(4)).",
                "template": "f(g(4)) = {0}",
                "blanks": [["9"]],
                "placeholders": ["output"],
                "explanation": "g(4) = 3, then f(3) = 3^2 = 9.",
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Compose Linear Rules",
                "course": {"title": "Evaluating a Composite", "theory": "Substitute the inner function's output into the outer function.", "widget": "formula_card", "example": "If g(a) = b, then f(g(a)) = f(b)."},
                "text": "Let f(x) = 3x - 2 and g(x) = x + 4. Find f(g(1)).",
                "template": "f(g(1)) = {0}",
                "blanks": [["13"]],
                "placeholders": ["output"],
                "explanation": "g(1) = 5, then f(5) = 15 - 2 = 13.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Nested Function Rules",
                "course": {"title": "Nested Functions", "theory": "Work from the innermost function outward when evaluating a composition.", "widget": "formula_card", "example": "Evaluate h(k(2)) by finding k(2) before h."},
                "text": "Let f(x) = x^2 + 1 and g(x) = 2x. Find g(f(2)).",
                "template": "g(f(2)) = {0}",
                "blanks": [["10"]],
                "placeholders": ["output"],
                "explanation": "f(2) = 5, then g(5) = 2(5) = 10.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Fractional Input",
                "course": {"title": "Composition with Fractions", "theory": "Keep the exact inner output when substituting into the outer rule.", "widget": "formula_card", "example": "If g(6) = 3 and f(x) = 2x + 1, then f(g(6)) = 7."},
                "text": "Let f(x) = 2x + 5 and g(x) = x/2. Find f(g(6)).",
                "template": "f(g(6)) = {0}",
                "blanks": [["11"]],
                "placeholders": ["output"],
                "explanation": "g(6) = 3, then f(3) = 2(3) + 5 = 11.",
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Quadratic Composition",
                "course": {"title": "Composing Polynomial Functions", "theory": "Substitute the entire inner expression wherever the outer rule uses its variable.", "widget": "formula_card", "example": "If f(x) = x^2 and g(1) = 4, then f(g(1)) = 16."},
                "text": "Let f(x) = x^2 - 1 and g(x) = 2x + 1. Find f(g(2)).",
                "template": "f(g(2)) = {0}",
                "blanks": [["24"]],
                "placeholders": ["output"],
                "explanation": "g(2) = 5, then f(5) = 25 - 1 = 24.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Evaluate an Inverse",
                "course": {"title": "Inverse Function Values", "theory": "To find f^-1(y), solve f(x) = y for x.", "widget": "formula_card", "example": "If f(x) = 2x + 1, then f^-1(7) = 3."},
                "text": "If f(x) = 4x + 3, find f^-1(19).",
                "template": "f^-1(19) = {0}",
                "blanks": [["4"]],
                "placeholders": ["input"],
                "explanation": "Solve 4x + 3 = 19 to get x = 4.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Composite Inverse Input",
                "course": {"title": "Composition and Inverses", "theory": "Evaluate the inner rule first, then use its output in the outer rule.", "widget": "formula_card", "example": "The inverse of an invertible function undoes its original mapping."},
                "text": "Let f(x) = (x - 1)/2 and g(x) = 2x + 3. Find f(g(2)).",
                "template": "f(g(2)) = {0}",
                "blanks": [["3"]],
                "placeholders": ["output"],
                "explanation": "g(2) = 7, then f(7) = (7 - 1)/2 = 3.",
            },
        ],
    },
    "calculus_derivatives": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Derivative of a Line",
                "course": {"title": "Constant Slope", "theory": "The derivative of mx + b is the constant slope m.", "widget": "formula_card", "example": "The derivative of 5x - 2 is 5."},
                "text": "For f(x) = 4x + 7, find f'(5).",
                "template": "f'(5) = {0}",
                "blanks": [["4"]],
                "placeholders": ["slope"],
                "explanation": "The slope of this line is 4 at every input.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Cubic Power Rule",
                "course": {"title": "Power Rule", "theory": "The derivative of x^n is n*x^(n-1).", "widget": "formula_card", "example": "The derivative of x^4 is 4x^3."},
                "text": "For f(x) = x^3, find f'(2).",
                "template": "f'(2) = {0}",
                "blanks": [["12"]],
                "placeholders": ["slope"],
                "explanation": "f'(x) = 3x^2, so f'(2) = 3(4) = 12.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Constant Rule",
                "course": {"title": "Derivative of a Constant", "theory": "The derivative of a constant is zero because it does not change with the input.", "widget": "formula_card", "example": "The derivative of 12 is 0."},
                "text": "If f(x) = 7, what is f'(100)?",
                "template": "f'(100) = {0}",
                "blanks": [["0"]],
                "placeholders": ["derivative"],
                "explanation": "A constant function has slope 0 everywhere.",
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Product Rule",
                "course": {"title": "Product Rule", "theory": "For y = u*v, y' = u'*v + u*v'.", "widget": "formula_card", "example": "For y = x(x + 1), y' = (x + 1) + x."},
                "text": "For f(x) = x^2(x + 1), find f'(1).",
                "template": "f'(1) = {0}",
                "blanks": [["5"]],
                "placeholders": ["derivative"],
                "explanation": "f' = 2x(x + 1) + x^2; at x = 1 this is 4 + 1 = 5.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Chain Rule",
                "course": {"title": "Chain Rule", "theory": "Differentiate the outer rule and multiply by the derivative of the inner rule.", "widget": "formula_card", "example": "The derivative of (x + 1)^2 is 2(x + 1)."},
                "text": "For y = (2x + 1)^2, find dy/dx at x = 1.",
                "template": "dy/dx = {0}",
                "blanks": [["12"]],
                "placeholders": ["derivative"],
                "explanation": "dy/dx = 4(2x + 1); at x = 1 this is 12.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Differentiate a Polynomial",
                "course": {"title": "Term-by-Term Rule", "theory": "Differentiate each polynomial term separately using the power rule.", "widget": "formula_card", "example": "The derivative of x^3 - 2x is 3x^2 - 2."},
                "text": "For f(x) = x^3 - 4x, find f'(2).",
                "template": "f'(2) = {0}",
                "blanks": [["8"]],
                "placeholders": ["slope"],
                "explanation": "f'(x) = 3x^2 - 4, so f'(2) = 12 - 4 = 8.",
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Product of Two Rules",
                "course": {"title": "Product Rule with a Linear Factor", "theory": "Apply the product rule before evaluating the derivative at a point.", "widget": "formula_card", "example": "For x^2(2x + 1), differentiate both factors in turn."},
                "text": "For f(x) = x^2(3x + 1), find f'(1).",
                "template": "f'(1) = {0}",
                "blanks": [["11"]],
                "placeholders": ["derivative"],
                "explanation": "f' = 2x(3x + 1) + 3x^2; at 1 this is 8 + 3 = 11.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Nested Chain Rule",
                "course": {"title": "Chain Rule with a Power", "theory": "For (u(x))^n, the derivative is n*(u(x))^(n-1)*u'(x).", "widget": "formula_card", "example": "The derivative of (x^2 + 1)^2 is 4x(x^2 + 1)."},
                "text": "For y = (x^2 + 1)^3, find dy/dx at x = 1.",
                "template": "dy/dx = {0}",
                "blanks": [["24"]],
                "placeholders": ["derivative"],
                "explanation": "dy/dx = 6x(x^2 + 1)^2; at x = 1 this is 6 * 4 = 24.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Implicit Differentiation",
                "course": {"title": "Implicit Derivatives", "theory": "Differentiate both sides with respect to x, treating y as a function of x.", "widget": "formula_card", "example": "From x^2 + y^2 = r^2, dy/dx = -x/y."},
                "text": "On x^2 + y^2 = 25, find dy/dx at (3, 4).",
                "template": "dy/dx = {0}",
                "blanks": [["-3/4"]],
                "placeholders": ["slope"],
                "explanation": "2x + 2y(dy/dx) = 0, so dy/dx = -x/y = -3/4.",
            },
        ],
    },
    "calculus_integrals": {
        "Beginner": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Constant Area",
                "course": {"title": "Area of a Rectangle", "theory": "The definite integral of a constant is its height times the interval width.", "widget": "formula_card", "example": "The integral of 4 from 0 to 2 is 8."},
                "text": "Evaluate the integral of 2 from x = 0 to x = 3.",
                "template": "Integral = {0}",
                "blanks": [["6"]],
                "placeholders": ["area"],
                "explanation": "The rectangle has height 2 and width 3, so its area is 6.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Integrate x",
                "course": {"title": "Antiderivative of x", "theory": "An antiderivative of x is x^2/2.", "widget": "formula_card", "example": "The integral of x from 0 to 4 is 4^2/2 = 8."},
                "text": "Evaluate the integral of x from x = 0 to x = 2.",
                "template": "Integral = {0}",
                "blanks": [["2"]],
                "placeholders": ["area"],
                "explanation": "An antiderivative is x^2/2; evaluate 2^2/2 - 0 = 2.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Constant Multiple",
                "course": {"title": "Scaling an Integral", "theory": "A constant factor can be taken outside an integral.", "widget": "formula_card", "example": "The integral of 5 from 0 to 2 is 5(2) = 10."},
                "text": "Evaluate the integral of 3 from x = 1 to x = 5.",
                "template": "Integral = {0}",
                "blanks": [["12"]],
                "placeholders": ["area"],
                "explanation": "Height 3 times interval width 5 - 1 = 4 gives 12.",
            },
        ],
        "Intermediate": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Integrate a Square",
                "course": {"title": "Power Rule for Integrals", "theory": "An antiderivative of x^n is x^(n+1)/(n+1), when n is not -1.", "widget": "formula_card", "example": "An antiderivative of x^2 is x^3/3."},
                "text": "Evaluate the integral of 3x^2 from x = 0 to x = 2.",
                "template": "Integral = {0}",
                "blanks": [["8"]],
                "placeholders": ["area"],
                "explanation": "An antiderivative is x^3; x^3 from 0 to 2 equals 8.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Evaluate Bounds",
                "course": {"title": "Fundamental Theorem of Calculus", "theory": "For an antiderivative F, the definite integral from a to b is F(b) - F(a).", "widget": "formula_card", "example": "The integral of 2x from 1 to 3 is 3^2 - 1^2 = 8."},
                "text": "Evaluate the integral of 2x from x = 1 to x = 3.",
                "template": "Integral = {0}",
                "blanks": [["8"]],
                "placeholders": ["area"],
                "explanation": "An antiderivative is x^2; evaluate 3^2 - 1^2 = 8.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Area Under a Line",
                "course": {"title": "Geometric Meaning of an Integral", "theory": "A definite integral gives signed area between the graph and the x-axis.", "widget": "formula_card", "example": "The area under y = x from 0 to 2 is a triangle of area 2."},
                "text": "Find the area under y = x + 1 from x = 0 to x = 2.",
                "template": "Area = {0}",
                "blanks": [["4"]],
                "placeholders": ["area"],
                "explanation": "The region is a trapezoid with parallel sides 1 and 3 and width 2: area = 4.",
            },
        ],
        "Advanced": [
            {
                "type": "fill_blank",
                "step": "Step 1/3 - Substitution Pattern",
                "course": {"title": "Reverse Chain Rule", "theory": "A substitution u = g(x) simplifies an integrand when g'(x) is also present.", "widget": "formula_card", "example": "Set u = x^2 + 1 when integrating 2x times a function of x^2 + 1."},
                "text": "Evaluate the integral of 6x(3x^2 + 1)^2 from x = 0 to x = 1.",
                "template": "Integral = {0}",
                "blanks": [["21"]],
                "placeholders": ["value"],
                "explanation": "Let u = 3x^2 + 1, so du = 6x dx. The integral is [(u^3)/3] from 1 to 4 = 21.",
            },
            {
                "type": "fill_blank",
                "step": "Step 2/3 - Integration by Parts",
                "course": {"title": "Integration by Parts", "theory": "For a definite integral, ∫u dv = [uv] - ∫v du, evaluated across the same bounds.", "widget": "formula_card", "example": "Choose u as the factor that becomes simpler when differentiated."},
                "text": "Evaluate the integral of x sin(x) from x = 0 to x = pi.",
                "template": "Integral = {0}",
                "blanks": [["pi"]],
                "placeholders": ["value"],
                "explanation": "An antiderivative is -x cos(x) + sin(x); its change from 0 to pi is pi.",
            },
            {
                "type": "fill_blank",
                "step": "Step 3/3 - Integrate a Polynomial",
                "course": {"title": "Polynomial Antiderivatives", "theory": "Integrate each power term separately and evaluate the resulting antiderivative at the bounds.", "widget": "formula_card", "example": "An antiderivative of 3x^2 - 2 is x^3 - 2x."},
                "text": "Evaluate the integral of 3x^2 - 4x + 1 from x = 0 to x = 2.",
                "template": "Integral = {0}",
                "blanks": [["2"]],
                "placeholders": ["value"],
                "explanation": "An antiderivative is x^3 - 2x^2 + x; at 2 it is 2, and at 0 it is 0.",
            },
        ],
    },

    # ══════════════════════════════════════════
    #  LEGACY KEYS — kept for compatibility
    # ══════════════════════════════════════════
    "algebra":     {"Beginner": [], "Intermediate": [], "Advanced": []},
    "geometry":    {"Beginner": [], "Intermediate": [], "Advanced": []},
    "logic":       {"Beginner": [], "Intermediate": [], "Advanced": []},
    "probability": {"Beginner": [], "Intermediate": [], "Advanced": []},
    "python":      {"Beginner": [], "Intermediate": [], "Advanced": []},
    "binary":      {"Beginner": [], "Intermediate": [], "Advanced": []},
}


_ADDITIONAL_QUESTIONS = {
    "equations": {
        "Beginner": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Bat's Candy Equation",
            "course": {
                "title": "Undoing Operations",
                "theory": "To solve ax + b = c, undo addition or subtraction first, then undo multiplication or division.",
                "widget": "formula_card",
                "example": "ax + b = c  ->  x = (c - b) / a",
            },
            "text": "A bat has 3 times as many candies as a ghost, plus 4 extra. If the bat has 19, how many does the ghost have?",
            "template": "3x + 4 = 19  =>  x = {0}",
            "blanks": [["5"]],
            "placeholders": ["ghost candies"],
            "explanation": "Subtract 4 to get 3x = 15, then divide by 3.",
        }],
    },
    "matrices": {
        "Beginner": [{
            "type": "matrix_fill",
            "step": "Bonus Challenge - Pumpkin Patch Matrix",
            "course": {
                "title": "Entry-Wise Matrix Addition",
                "theory": "Add matrices of the same size by adding entries in matching positions.",
                "widget": "matrix_rule",
                "example": "[[a, b], [c, d]] + [[e, f], [g, h]] = [[a+e, b+f], [c+g, d+h]]",
            },
            "text": "Add the pumpkin and ghost rows: [[1, 2], [0, 3]] + [[2, 1], [4, 0]]",
            "cells": [["3"], ["3"], ["4"], ["3"]],
            "placeholders": ["top left", "top right", "bottom left", "bottom right"],
            "explanation": "Add each pair in the same position: [[1+2, 2+1], [0+4, 3+0]].",
        }],
    },
    "shapes": {
        "Beginner": [{
            "type": "geometry_fill",
            "step": "Bonus Challenge - Haunted Garden Fence",
            "shape": "square",
            "labels": ["side = 6 m", "perimeter = ?"],
            "course": {
                "title": "Perimeter of a Square",
                "theory": "A square has four equal sides, so its perimeter is 4 times one side.",
                "widget": "formula_card",
                "example": "For side length s, P = 4s.",
            },
            "text": "A square pumpkin garden is 6 meters on each side. How many meters of fence go all the way around it?",
            "template": "P = 4 * 6 = {0} meters",
            "blanks": [["24"]],
            "placeholders": ["perimeter"],
            "explanation": "Four sides of 6 meters make 4 * 6 = 24 meters.",
        }],
    },
    "boolean": {
        "Beginner": [{
            "type": "truth_table",
            "step": "Bonus Challenge - The Two-Key Crypt",
            "course": {
                "title": "The AND Gate",
                "theory": "An AND gate is true only when both inputs are true.",
                "widget": "gate_sim",
                "example": "A AND B is true only for A=true and B=true.",
            },
            "headers": ["Moon", "Key", "Crypt opens?"],
            "rows": [["0", "0", None], ["0", "1", None], ["1", "0", None], ["1", "1", None]],
            "answers": ["0", "0", "0", "1"],
            "text": "The crypt opens only if the moon is out AND the key is found. Complete the truth table (0 = no, 1 = yes):",
            "explanation": "An AND gate needs both inputs to be true, so the crypt opens only in the final row.",
        }],
    },
    "basic_prob": {
        "Beginner": [{
            "type": "prob_grid",
            "step": "Bonus Challenge - The Skeleton's Die",
            "course": {
                "title": "Probability as a Fraction",
                "theory": "For equally likely outcomes, probability = favorable outcomes / total outcomes.",
                "widget": "formula_card",
                "example": "A fair coin has 1 favorable side out of 2, so P(heads) = 1/2.",
            },
            "outcomes": ["1", "2", "3", "4", "5", "6"],
            "favorable": [1, 3, 5],
            "text": "A fair six-sided die is rolled. Select the even outcomes, then give their probability as a simplified fraction.",
            "template": "P(even) = {0}",
            "blanks": [["1/2", "0.5"]],
            "placeholders": ["probability"],
            "explanation": "The even faces are 2, 4, and 6: 3 out of 6, which simplifies to 1/2.",
        }],
    },
    "py_basics": {
        "Beginner": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Spell Upgrade",
            "course": {
                "title": "Assignment and Augmented Assignment",
                "theory": "The statement x += n is shorthand for x = x + n.",
                "widget": "py_sandbox",
                "example": "score = 4; score += 3 makes score equal 7.",
            },
            "text": "A spell starts at power = 4. After power += 3, what does print(power) show?",
            "template": "power = {0}",
            "blanks": [["7"]],
            "placeholders": ["power"],
            "explanation": "The += operator adds 3 to the starting power of 4.",
        }],
    },
    "conversion": {
        "Beginner": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Binary Bat Signal",
            "course": {
                "title": "Binary Place Values",
                "theory": "Binary places from right to left are worth 1, 2, 4, 8, 16, and so on.",
                "widget": "bit_weights",
                "example": "1101 = 8 + 4 + 0 + 1 = 13.",
            },
            "text": "The bat signal flashes the decimal number 13. Write 13 in binary.",
            "template": "13 = {0} (binary)",
            "blanks": [["1101", "0b1101"]],
            "placeholders": ["binary"],
            "explanation": "13 = 8 + 4 + 1, so the 8, 4, and 1 places are switched on: 1101.",
        }],
    },
    "sequences": {
        "Beginner": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Candy Trail",
            "course": {
                "title": "Arithmetic Sequences",
                "theory": "An arithmetic sequence changes by the same amount between consecutive terms.",
                "widget": "formula_card",
                "example": "If the common difference is d, then u(n+1) = u(n) + d.",
            },
            "text": "A ghost leaves 2, 5, 8, 11 candies along a path. How many candies are at the next marker?",
            "template": "Next term = {0}",
            "blanks": [["14"]],
            "placeholders": ["next term"],
            "explanation": "The sequence increases by 3 each time, so 11 + 3 = 14.",
        }],
    },
    "polynomials": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Werewolf's Expansion",
            "course": {
                "title": "Multiplying Binomials",
                "theory": "Use distributivity to multiply every term in one binomial by every term in the other.",
                "widget": "formula_card",
                "example": "(x + a)(x + b) = x^2 + (a+b)x + ab.",
            },
            "text": "Expand and simplify the moonlit expression (x + 4)(x - 2).",
            "template": "x^2 + {0}x + {1}",
            "blanks": [["2"], ["-8"]],
            "placeholders": ["x coefficient", "constant"],
            "explanation": "The middle coefficient is 4 - 2 = 2, and the constant is 4 * -2 = -8.",
        }],
    },
    "triangles": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Ghost's Shortcut",
            "course": {
                "title": "Pythagorean Theorem",
                "theory": "For a right triangle with legs a and b and hypotenuse c, a^2 + b^2 = c^2.",
                "widget": "formula_card",
                "example": "A 3-4-5 triangle works because 3^2 + 4^2 = 5^2.",
            },
            "text": "A ghost flies diagonally across a right-angled room that is 5 m by 12 m. How long is the shortcut?",
            "template": "c = sqrt(5^2 + 12^2) = {0} meters",
            "blanks": [["13"]],
            "placeholders": ["hypotenuse"],
            "explanation": "sqrt(25 + 144) = sqrt(169) = 13 meters.",
        }],
    },
    "proofs": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Proving an Even Square",
            "course": {
                "title": "Proof by Definition",
                "theory": "An even integer n can be written as n = 2k for some integer k.",
                "widget": "formula_card",
                "example": "Substitute a definition into an expression, then simplify to reveal the property.",
            },
            "text": "If n = 2k, fill the missing expression to show that n^2 is divisible by 4: n^2 = 4 * ___.",
            "template": "n^2 = 4 * {0}",
            "blanks": [["k^2", "k**2"]],
            "placeholders": ["missing factor"],
            "explanation": "Squaring n = 2k gives n^2 = (2k)^2 = 4k^2.",
        }],
    },
    "conditional": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Even-Number Spell",
            "course": {
                "title": "Conditional Probability",
                "theory": "P(A given B) = P(A and B) / P(B), provided P(B) is not zero.",
                "widget": "formula_card",
                "example": "Once B is known, count only outcomes in B as the new sample space.",
            },
            "text": "A fair die shows an even number. Given that, what is the chance it is greater than 3?",
            "template": "P(>3 | even) = {0}",
            "blanks": [["2/3"]],
            "placeholders": ["conditional probability"],
            "explanation": "The possible even rolls are 2, 4, and 6; two of those three are greater than 3.",
        }],
    },
    "py_lists": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Haunted Loot Bag",
            "course": {
                "title": "List Indexing",
                "theory": "Python lists use zero-based indexes: index 0 is first, index 1 is second, and -1 is last.",
                "widget": "py_sandbox",
                "example": "items = ['bat', 'hat']; items[0] is 'bat'.",
            },
            "text": "loot = ['bat', 'moon', 'candy']. What does loot[1] contain?",
            "template": "loot[1] = {0}",
            "blanks": [["moon"]],
            "placeholders": ["item"],
            "explanation": "Index 0 is 'bat', so index 1 is the second item: 'moon'.",
        }],
    },
    "bit_ops": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Bitwise Broom",
            "course": {
                "title": "AND and XOR on Bits",
                "theory": "Bitwise AND keeps a bit only when both inputs have 1; XOR keeps a bit when inputs differ.",
                "widget": "bit_weights",
                "example": "1010 AND 1100 = 1000; 1010 XOR 1100 = 0110.",
            },
            "text": "The broom sweeps bits: calculate 0b1100 & 0b1010, then 0b1100 ^ 0b1010 in decimal.",
            "template": "AND = {0}    |    XOR = {1}",
            "blanks": [["8"], ["6"]],
            "placeholders": ["AND", "XOR"],
            "explanation": "The AND result is 1000 (8); the XOR result is 0110 (6).",
        }],
    },
    "vectors": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Ghostly Vector Flight",
            "course": {
                "title": "Adding Vector Components",
                "theory": "Add vectors component by component: (a, b) + (c, d) = (a+c, b+d).",
                "widget": "formula_card",
                "example": "The result combines horizontal movement with horizontal, and vertical with vertical.",
            },
            "text": "A ghost moves by u = (3, -2), then v = (-1, 5). What is the total displacement u + v?",
            "template": "u + v = ({0}, {1})",
            "blanks": [["2"], ["3"]],
            "placeholders": ["x", "y"],
            "explanation": "(3 + -1, -2 + 5) = (2, 3).",
        }],
    },
    "sets": {
        "Intermediate": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Monster Guest List",
            "course": {
                "title": "Set Union and Intersection",
                "theory": "The union contains everything in either set; the intersection contains only shared elements.",
                "widget": "formula_card",
                "example": "|A union B| = |A| + |B| - |A intersection B|.",
            },
            "text": "A = {ghost, bat, moon} and B = {bat, moon, owl}. Find the number of shared guests and the number of unique guests.",
            "template": "Shared = {0}    |    Unique = {1}",
            "blanks": [["2"], ["4"]],
            "placeholders": ["intersection size", "union size"],
            "explanation": "The shared guests are bat and moon; the union has four distinct guests.",
        }],
    },
    "circles": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Witch's Round Window",
            "course": {
                "title": "Circle Area and Circumference",
                "theory": "For radius r, area A = pi*r^2 and circumference C = 2*pi*r.",
                "widget": "formula_card",
                "example": "Use pi approximately equal to 3.14 when a decimal estimate is requested.",
            },
            "text": "A round tower window has radius 3 m. Using pi = 3.14, find its area and circumference.",
            "template": "Area = {0} m^2    |    Circumference = {1} m",
            "blanks": [["28.26"], ["18.84"]],
            "placeholders": ["area", "circumference"],
            "explanation": "Area = 3.14 * 3^2 = 28.26; circumference = 2 * 3.14 * 3 = 18.84.",
        }],
    },
    "fallacies": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Vampire's Flawed Clue",
            "course": {
                "title": "Affirming the Consequent",
                "theory": "From If A then B and B, you cannot conclude A; B may have other causes.",
                "widget": "formula_card",
                "example": "If it rains, the street is wet. The street is wet, so it rained: not necessarily.",
            },
            "text": "If a creature is a vampire, it has no reflection. This creature has no reflection, so it must be a vampire. Name the fallacy.",
            "template": "Fallacy = {0}",
            "blanks": [["affirming the consequent"]],
            "placeholders": ["fallacy"],
            "explanation": "The conclusion assumes that only vampires lack reflections; other explanations are possible.",
        }],
    },
    "combinations": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Pumpkin Squad Selection",
            "course": {
                "title": "Combinations",
                "theory": "When order does not matter, choosing k items from n uses C(n,k) = n! / (k!*(n-k)!).",
                "widget": "formula_card",
                "example": "Choosing a team is a combination because swapping positions does not make a new team.",
            },
            "text": "Choose 3 different pumpkins from 7 for a display. How many different groups can you make?",
            "template": "C(7, 3) = {0}",
            "blanks": [["35"]],
            "placeholders": ["groups"],
            "explanation": "C(7,3) = 7*6*5 / (3*2*1) = 35.",
        }],
    },
    "py_functions": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Recursive Bat Count",
            "course": {
                "title": "Recursion and Base Cases",
                "theory": "A recursive function calls itself on a smaller input and must eventually reach a base case.",
                "widget": "py_sandbox",
                "example": "Factorial follows n! = n * (n-1)! with 0! = 1.",
            },
            "text": "def spooky(n): return 1 if n == 0 else n * spooky(n - 1). What is spooky(4)?",
            "template": "spooky(4) = {0}",
            "blanks": [["24"]],
            "placeholders": ["return value"],
            "explanation": "spooky(4) is 4 * 3 * 2 * 1 = 24.",
        }],
    },
    "hex": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - The Hexadecimal Tomb",
            "course": {
                "title": "Hexadecimal Place Values",
                "theory": "Hexadecimal is base 16; digits A through F represent decimal values 10 through 15.",
                "widget": "bit_weights",
                "example": "0x2F = 2*16 + 15 = 47.",
            },
            "text": "Decode the tomb's address: what is 0x2A in decimal?",
            "template": "0x2A = {0}",
            "blanks": [["42"]],
            "placeholders": ["decimal"],
            "explanation": "2*16 + 10 = 42.",
        }],
    },
    "expectation": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Ghost Casino Payout",
            "course": {
                "title": "Expected Value",
                "theory": "Expected value is the sum of each outcome multiplied by its probability.",
                "widget": "formula_card",
                "example": "For outcomes x_i with probabilities p_i, E[X] = sum(p_i*x_i).",
            },
            "text": "A game gives 8 candies with probability 1/4, but costs 2 candies with probability 3/4. What is the expected net change?",
            "template": "E[X] = (1/4)*8 + (3/4)*(-2) = {0}",
            "blanks": [["0.5", "1/2"]],
            "placeholders": ["expected candies"],
            "explanation": "The average change is 2 - 1.5 = 0.5 candy per game.",
        }],
    },
    "algorithms": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Nested Pumpkin Patrol",
            "course": {
                "title": "Nested Loop Complexity",
                "theory": "Two loops that each run n times perform n*n iterations, giving quadratic growth O(n^2).",
                "widget": "py_sandbox",
                "example": "If n doubles, an n^2 algorithm may do about four times as much work.",
            },
            "text": "A patrol uses for i in range(5): for j in range(5): check(). How many times is check() called?",
            "template": "Calls = {0}",
            "blanks": [["25"]],
            "placeholders": ["calls"],
            "explanation": "Each of the 5 outer iterations runs all 5 inner iterations: 5*5 = 25.",
        }],
    },
    "bitmasks": {
        "Advanced": [{
            "type": "fill_blank",
            "step": "Bonus Challenge - Keep the Four Magic Bits",
            "course": {
                "title": "Masking with Bitwise AND",
                "theory": "AND with a mask keeps positions where the mask has 1 and clears positions where it has 0.",
                "widget": "bit_weights",
                "example": "x & 0x0F keeps only the lowest four bits of x.",
            },
            "text": "Keep only the lowest four bits of 0b101101 using mask 0b001111. Give the result in decimal.",
            "template": "0b101101 & 0b001111 = {0}",
            "blanks": [["13"]],
            "placeholders": ["result"],
            "explanation": "The lowest four bits are 1101, which is 8 + 4 + 1 = 13.",
        }],
    },
}

for _topic, _levels in _ADDITIONAL_QUESTIONS.items():
    for _level, _questions in _levels.items():
        QUESTIONS[_topic][_level].extend(_questions)
