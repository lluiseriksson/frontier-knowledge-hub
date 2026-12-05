# Constrained Equal Awards and Losses Extremize All Schur-Convex Inequality Measures: Constructive Lean 4 Universal Two-Claimant Pigou-Dalton Spread Contraction proving transferring `1 <= t` from richer award `a2` to poorer award `a1` while preserving order `a1 + t <= a2 - t` conserves total estate `(a1 + t) + (a2 - t) = a1 + a2` and strictly shrinks inequality `(a2 - t) - (a1 + t) < a2 - a1`.

- **Original Paper:** Paavani Tewari, Ambuj Tewari, [arXiv:2612.05925](https://arxiv.org/abs/2612.05925)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0947d263f55b25da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cea_cel_schur.py`](src/verify_cea_cel_schur.py), [`lean/CeaCelSchur.lean`](lean/CeaCelSchur.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paavani Tewari, Ambuj Tewari ([arXiv:2612.05925](https://arxiv.org/abs/2612.05925), *Constrained Equal Awards and Losses Extremize All Schur-Convex Inequality Measures*) study Constrained Equal Awards and Losses Extremize All Schur-Convex Inequality Measures.

## Our Verified Contribution

1. **Universal Two-Claimant Pigou-Dalton Spread Contraction proving transferring `1 <= t` from richer award `a2` to poorer award `a1` while preserving order `a1 + t <= a2 - t` conserves total estate `(a1 + t) + (a2 - t) = a1 + a2` and strictly shrinks inequality `(a2 - t) - (a1 + t) < a2 - a1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Claims-Problem Constrained Equal Awards (CEA) Lorenz-Majorization Spread Bound) (Python `0/0/0`, `0947d263f55b25da`):** exact-Q/integer verification.
