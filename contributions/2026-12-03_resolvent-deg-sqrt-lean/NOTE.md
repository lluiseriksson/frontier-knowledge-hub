# The resolvent degree of the general polynomial of degree n is at most n-sqrt(n): Constructive Lean 4 Universal Dominance Over Every Constant-Offset Bound n - c for n >= (c-1)^2 + 2

- **Original Paper:** Zinovy Reichstein, Federico Scavia, [arXiv:2612.01424](https://arxiv.org/abs/2612.01424)
- **Date (UTC):** 2026-12-03T21:00:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e45962b593fad521`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_resolvent_deg_sqrt.py`](src/verify_resolvent_deg_sqrt.py), [`lean/ResolventDegSqrt.lean`](lean/ResolventDegSqrt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zinovy Reichstein, Federico Scavia ([arXiv:2612.01424](https://arxiv.org/abs/2612.01424), *The resolvent degree of the general polynomial of degree n is at most n-sqrt(n)*) prove the general degree-n polynomial has resolvent degree RD(n) <= n - 2 - floor(sqrt(n - 2)) for every n >= 5.

## Our Verified Contribution

1. **Universal Dominance Over Every Constant-Offset Bound n - c for n >= (c-1)^2 + 2 (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Reichstein-Scavia Bound n=5..120 Audit (Python `0/0/0`, `e45962b593fad521`):** exact-Q/integer verification.
