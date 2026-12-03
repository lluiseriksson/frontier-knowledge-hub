# Single-Term Recursion for MHV Gravity Amplitudes: Constructive Lean 4 Universal Spinor Schouten Identity, Gaussian Row-Op Invariance & Zero-Axiom [] 3x3 Hodges Schur Kernel

- **Original Paper:** Freddy Cachazo & Hannah Day, [arXiv:2612.04184](https://arxiv.org/abs/2612.04184)
- **Date (UTC):** 2026-12-03T08:16:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f033ae68cc6b73bc`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mhv_gravity_single_term_recursion.py`](src/verify_mhv_gravity_single_term_recursion.py), [`lean/MHVGravitySingleTermRecursion.lean`](lean/MHVGravitySingleTermRecursion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Freddy Cachazo and Hannah Day ([arXiv:2612.04184](https://arxiv.org/abs/2612.04184), *A Single-Term Recursion for MHV Gravity Amplitudes*) derive a single-term BCFW-like recursion for tree-level MHV graviton amplitudes acting as one Gaussian-elimination row operation on Hodges' matrix.

## Our Verified Contribution

1. **Universal Spinor-Helicity Schouten Identity, Universal Gaussian Row-Operation Determinant Invariance & Zero-Axiom `[]` `3x3` Hodges Schur-Complement Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `<12><34> + <13><42> + <14><23> = 0` universally, proves `det(R_2 - k*R_1) = det`, and kernel-certifies `det(S) = h00 * det(H)` (`det3 = 68`) with zero axioms.
2. **Exact 4-Point Massless Momentum Conservation, `s+t+u=0`, Full KLT Gravity Bose Symmetry & `3x3` Hodges Schur Audit (Python `0/0/0`):** verifies exact rational `M_4^{grav}` equality across all 3 channels and exact Gaussian elimination determinant factorization.
