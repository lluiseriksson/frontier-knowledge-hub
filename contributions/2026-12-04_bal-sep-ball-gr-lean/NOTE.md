# Optimal Balanced Separators for Mixed Ball and Sphere Graphs: Constructive Lean 4 Universal 2/3-Balanced Separator Duality proving that if `a + b + s = n` with both sides bounded `3 * a <= 2 * n` and `3 * b <= 2 * n`, then the complement of either side retains at least one third of vertices `n <= 3 * (b + s) ∧ n <= 3 * (a + s)`

- **Original Paper:** Jack Spalding-Jamieson, Frederick Stock, [arXiv:2612.05392](https://arxiv.org/abs/2612.05392)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17c3083d471dcde4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bal_sep_ball_gr.py`](src/verify_bal_sep_ball_gr.py), [`lean/BalSepBallGr.lean`](lean/BalSepBallGr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jack Spalding-Jamieson, Frederick Stock ([arXiv:2612.05392](https://arxiv.org/abs/2612.05392), *Optimal Balanced Separators for Mixed Ball and Sphere Graphs*) study Optimal Balanced Separators for Mixed Ball and Sphere Graphs.

## Our Verified Contribution

1. **Universal 2/3-Balanced Separator Duality proving that if `a + b + s = n` with both sides bounded `3 * a <= 2 * n` and `3 * b <= 2 * n`, then the complement of either side retains at least one third of vertices `n <= 3 * (b + s) ∧ n <= 3 * (a + s)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Balanced Separator 2/3-Split Lower-Bound Guarantee for Ball-and-Sphere Graphs) (Python `0/0/0`, `17c3083d471dcde4`):** exact-Q/integer verification.
