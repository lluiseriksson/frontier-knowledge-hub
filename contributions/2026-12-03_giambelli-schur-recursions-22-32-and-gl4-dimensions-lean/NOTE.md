# Normalizations & Giambelli Recursions in the Lean Proof of GRH: Constructive Lean 4 Universal (2,2) & (3,2) Giambelli = Jacobi-Trudi Polynomial Identities & Zero-Axiom [] GL_4 Schur Dimensions

- **Original Paper:** Paul-Olivier Dehaye & Marcel Frohlich, [arXiv:2612.04205](https://arxiv.org/abs/2612.04205)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`14668fbd9ad1346b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_giambelli_schur_recursions.py`](src/verify_giambelli_schur_recursions.py), [`lean/GiambelliSchurRecursions.lean`](lean/GiambelliSchurRecursions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paul-Olivier Dehaye and Marcel Frohlich ([arXiv:2612.04205](https://arxiv.org/abs/2612.04205), *Normalizations and recursions in the Lean proof of GRH*) develop Hardy-phase normalizations and Giambelli-identity computational recursions for lower-order terms of Riemann zeta moment conjectures in Lean.

## Our Verified Contribution

1. **Universal `(2, 2)` & `(3, 2)` Giambelli = Jacobi-Trudi Ring Identities + Zero-Axiom `[]` `GL_4` Hook-Content Schur-Dimension Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively over arbitrary ring elements `h_1, h_2, h_3, h_4 : Int`: (a) universal Giambelli = Jacobi-Trudi identity for `(2, 2)`: `(h_2 h_1 - h_3) h_1 - h_2 (h_1^2 - h_2) = h_2^2 - h_1 h_3`; (b) universal Giambelli = Jacobi-Trudi identity for `(3, 2)`: `(h_3 h_1 - h_4) h_1 - h_3 (h_1^2 - h_2) = h_3 h_2 - h_4 h_1`; and (c) **ZERO-AXIOM `[]`** exact verification of `GL_4` Schur dimensions (`s_{(2,2)}(1^4) = 20`, `s_{(3,2)}(1^4) = 60`).
2. **4-Way Schur Cross-Verification (SSYT == Jacobi-Trudi == Dual JT == Giambelli) across 12 Partitions (Python `0/0/0`):** Verifies exact equality of direct Semistandard Young Tableaux enumeration, Jacobi-Trudi, Dual Jacobi-Trudi, Giambelli hook determinants, and Hook-Content formulas on all 12 partitions of weights `1..5`.
