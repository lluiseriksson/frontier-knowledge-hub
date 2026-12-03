# Parreau-Widom Constant & Polynomial Critical Escape: Constructive Lean 4 Iterated Critical-Point Recursion, Chebyshev -1 mod d^k Progression & Sharp Dyadic Gap Sum Bound

- **Original Paper:** Turgay Bayraktar, [arXiv:2612.01919](https://arxiv.org/abs/2612.01919)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3adf439a2994b7ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_parreau_widom_escape.py`](src/verify_parreau_widom_escape.py), [`lean/ParreauWidomEscape.lean`](lean/ParreauWidomEscape.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Turgay Bayraktar ([arXiv:2612.01919](https://arxiv.org/abs/2612.01919), *The Parreau-Widom constant and critical escape in polynomial dynamics*) identifies the Parreau–Widom constant with uniform total critical escape bounds, establishes a `∑ 2^{-N_k} < ∞` perturbation gap criterion, and proves Widom-factor growth along degrees `≡ -1 (mod d^k)`.

## Our Verified Contribution

1. **Iterated Critical-Point Decomposition, Chebyshev `-1 mod d^k` Progression & Sharp Dyadic Gap Bound (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) for every degree `d >= 1` and iterate `n`, `d^(n+1) - 1 = d(d^n - 1) + (d - 1)` and `(m d^n - 1) + 1 = m d^n`; and (b) for EVERY finite strictly increasing gap sequence `0 <= N_0 < N_1 < ... < N_{m-1} <= M`, the cleared-denominator dyadic sum satisfies `∑ 2^{M - N_k} + 1 <= 2^{M + 1}` (equivalently `∑ 2^{-N_k} <= 2 - 2^{-M} < 2` unconditionally!).
2. **332-Check Critical-Orbit & Exhaustive Dyadic-Gap Audit (Python `0/0/0`):** Audits 72 critical-orbit/Chebyshev progression checks (`d = 2..9`) and 260 dyadic gap partial sums (including all 255 nonempty subsets of `{0..7}`).
