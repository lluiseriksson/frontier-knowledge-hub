# The Twin Conjugate Gradient Method for Multiple Right-hand Sides: Constructive Lean 4 Universal Multi-RHS Iteration Dominance proving per-RHS Twin-CG cost `kTwin < kSep` across `m >= 1` right-hand sides strictly reduces aggregate matvecs `m * kTwin < m * kSep`

- **Original Paper:** Nikki Herre, Ronald B. Morgan, Ishara Saparamadu, Abby Williams, [arXiv:2612.00381](https://arxiv.org/abs/2612.00381)
- **Date (UTC):** 2026-12-04T12:06:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e29c47fe78c2e0a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_twin_cg_multirhs.py`](src/verify_twin_cg_multirhs.py), [`lean/TwinCgMultirhs.lean`](lean/TwinCgMultirhs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikki Herre, Ronald B. Morgan, Ishara Saparamadu, Abby Williams ([arXiv:2612.00381](https://arxiv.org/abs/2612.00381), *The Twin Conjugate Gradient Method for Multiple Right-hand Sides*) study The Twin Conjugate Gradient Method for Multiple Right-hand Sides.

## Our Verified Contribution

1. **Universal Multi-RHS Iteration Dominance proving per-RHS Twin-CG cost `kTwin < kSep` across `m >= 1` right-hand sides strictly reduces aggregate matvecs `m * kTwin < m * kSep` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Twin Conjugate Gradient Multi-RHS Matvec Savings Bound) (Python `0/0/0`, `e29c47fe78c2e0a1`):** exact-Q/integer verification.
