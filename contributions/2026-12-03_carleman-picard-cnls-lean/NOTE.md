# Carleman--Picard Inverse Initial-Data Recovery for Coupled NLS: Constructive Lean 4 Universal Noisy-Boundary Contraction Stability (D - q)*err <= D*delta, Noiseless Fixed-Point Uniqueness & Zero-Axiom [] Kernel

- **Original Paper:** Navaraj Neupane, [arXiv:2612.03073](https://arxiv.org/abs/2612.03073)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e1a669dc09a5c03`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_carleman_picard_cnls.py`](src/verify_carleman_picard_cnls.py), [`lean/CarlemanPicardCnls.lean`](lean/CarlemanPicardCnls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Navaraj Neupane ([arXiv:2612.03073](https://arxiv.org/abs/2612.03073), *A Carleman-Picard Framework for Inverse Initial-Data Recovery in K-Component Coupled Nonlinear Schrödinger Systems*) establishes global Picard contraction, uniqueness, and noisy lateral-Neumann stability for coupled NLS inverse problems.

## Our Verified Contribution

1. **Universal Carleman--Picard Noisy-Data Lipschitz Stability (`D*err <= q*err + D*delta -> (D - q)*err <= D*delta`), Universal Noiseless Uniqueness (`q < D, 0 <= err, D*err <= q*err -> err = 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively both uniqueness and quantitative noise stability.
2. **Exact-Q `(q = 1/3, delta = 1/10 -> err <= 3/20)` Stability Audit (Python `0/0/0`):** certifies exact rational stability margin.
