# Integer Rectangles Requiring a 7x7 Square: Constructive Lean 4 Frobenius {2,3} Strip Decomposition, Packing Bound, 4a+9b=49 Classification & Exhaustive 7x7 Impossibility

- **Original Paper:** Omer Tal, [arXiv:2612.02855](https://arxiv.org/abs/2612.02855)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2f65bd69db6e2bbe`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_rectangles_requiring_square_7.py`](src/verify_rectangles_requiring_square_7.py), [`lean/RectanglesRequiringSquare7.lean`](lean/RectanglesRequiringSquare7.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Omer Tal ([arXiv:2612.02855](https://arxiv.org/abs/2612.02855), *Which Integer Rectangles Require a Square of Side Length 7?*) settles the classification of integer rectangles tilable by integer squares of side `>= 2` that require a `7 x 7` square, proving that contrary to an earlier conjecture of infinitely many, there are only seven such rectangles up to rotation.

## Our Verified Contribution

1. **Frobenius `{2, 3}` Strip Decomposition, `4k <= a*b` Packing Bound & Exact `7 x 7` Area/Corner Classifications (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) Frobenius `{2, 3}` decomposition: EVERY integer `m >= 2` equals `2x + 3y` for `x, y : Nat`; (b) exact tile-count bound `4 * k <= sum s_i^2` whenever every tile has side `s_i >= 2`; (c) complete classification of `4a + 9b = 49` (`7 x 7` tiled by `2x2` and `3x3` squares): EXCLUSIVELY `(10, 1)` or `(1, 5)`; and (d) complete 2-part corner partition of side `7` into parts `>= 2`: EXCLUSIVELY `(2, 5)` or `(3, 4)`.
2. **Exact Exhaustive Backtracking Tiling Proof (`7 x 7` Requires Side 7) & `7..12` Rectangle Audit (Python `0/0/0`):** Proves by exhaustive backtracking search that `7 x 7` CANNOT be tiled by integer squares of side `>= 2` without a `7 x 7` square, and classifies all `21` rectangles `(H, W)` with `7 <= H <= W <= 12` (independently checking `sum s_i^2 == H*W` on every valid tiling!).
