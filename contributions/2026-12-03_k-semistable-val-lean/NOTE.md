# On the geometry of K-semistable manifolds: Constructive Lean 4 Universal Fujita-Li Valuative K-Semistability Equivalence (beta >= 0 <-> delta >= 1) & P^n Strict K-Stability

- **Original Paper:** Gang Tian, Kewei Zhang, [arXiv:2612.01921](https://arxiv.org/abs/2612.01921)
- **Date (UTC):** 2026-12-03T21:00:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8930ad83fb36d7a1`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_k_semistable_val.py`](src/verify_k_semistable_val.py), [`lean/KSemistableVal.lean`](lean/KSemistableVal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gang Tian, Kewei Zhang ([arXiv:2612.01921](https://arxiv.org/abs/2612.01921), *On the geometry of K-semistable manifolds*) study the geometry and optimal degenerations of K-semistable algebraic manifolds and canonical Kahler-Einstein metrics.

## Our Verified Contribution

1. **Universal Fujita-Li Valuative K-Semistability Equivalence (beta >= 0 <-> delta >= 1) & P^n Strict K-Stability (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q P^n Hyperplane Log-Discrepancy & Beta-Invariant Audit (Python `0/0/0`, `8930ad83fb36d7a1`):** exact-Q/integer verification.
