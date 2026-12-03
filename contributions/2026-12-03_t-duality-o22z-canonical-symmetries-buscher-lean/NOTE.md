# T-Duality & Canonical Symmetries of String Backgrounds: Constructive Lean 4 Universal Buscher & B-Field Shift O(2,2) Courant Invariance + Zero-Axiom [] O(2,2;Z) Generator Kernel

- **Original Paper:** Anna Cusenza, [arXiv:2612.04214](https://arxiv.org/abs/2612.04214)
- **Date (UTC):** 2026-12-03T09:22:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f9c5baf08f20c4d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_t_duality_odd_canonical_symmetries.py`](src/verify_t_duality_odd_canonical_symmetries.py), [`lean/TDualityOddCanonicalSymmetries.lean`](lean/TDualityOddCanonicalSymmetries.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anna Cusenza ([arXiv:2612.04214](https://arxiv.org/abs/2612.04214), *T-duality and the canonical symmetries of string backgrounds*) studies T-duality and `O(d,d)` canonical symmetries of string sigma-model backgrounds.

## Our Verified Contribution

1. **Universal Buscher Courant-Pairing Invariance, Universal Skew `B`-Field Shift `O(2,2)` Invariance & Zero-Axiom `[]` `O(2,2;Z)` Generator Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that Buscher swaps and arbitrary skew-symmetric `B`-field shifts preserve the split-signature Courant pairing identically, and certifies `M^T eta M = eta` for `GL(2,Z)` and factorized Buscher `T_1` with zero axioms.
2. **Exact `O(2,2;Z)` Group Closure, `T_1^2 = I_4` & Generalized Metric `H(G) -> T_1^T H T_1` (`R=4 -> 1/4`) Audit (Python `0/0/0`):** verifies `H eta H = eta` and exact Buscher radius inversion.
