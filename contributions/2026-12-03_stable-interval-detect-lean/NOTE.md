# Sequential Detection of Stable Intervals & Relevant Changes: Constructive Lean 4 Universal Tolerance-Band Diameter Bound (|x - y| <= 2*tol), Relevant-Change Strict Separation & Zero-Axiom [] Kernel

- **Original Paper:** Florian Heinrichs, [arXiv:2612.01962](https://arxiv.org/abs/2612.01962)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`179ecdf0e4b85706`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_stable_interval_detect.py`](src/verify_stable_interval_detect.py), [`lean/StableIntervalDetect.lean`](lean/StableIntervalDetect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Florian Heinrichs ([arXiv:2612.01962](https://arxiv.org/abs/2612.01962), *Sequential Detection of Stable Intervals and Relevant Changes in Nonstationary Time Series*) develops sequential tests that certify a first stable interval within a tolerance band before monitoring for relevant changes.

## Our Verified Contribution

1. **Universal Tolerance-Band Diameter Bound (`mu - tol <= x, y <= mu + tol -> -(2*tol) <= x - y <= 2*tol`), Relevant-Change Strict Separation (`mu + tol + margin <= z -> margin <= z - x ∧ x < z`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact stability-band geometry.
2. **Exact-Q 5-Point Stability-Band (`25/25` pairs) & Change-Point Audit (Python `0/0/0`):** checks `|x - y| <= 2*tol` and strict change violation.
