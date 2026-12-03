# Diffuse-Interface DG for Two-Way Coupled Rigid Bodies: Constructive Lean 4 Universal Zhang--Shu Positivity-Preserving Limiter Soundness, Volume-Fraction Partition Invariance & Zero-Axiom [] Kernel

- **Original Paper:** Jielin Yang, Guosheng Fu, [arXiv:2612.02913](https://arxiv.org/abs/2612.02913)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3ac166903cfb003`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_diffuse_dg_zhang_shu.py`](src/verify_diffuse_dg_zhang_shu.py), [`lean/DiffuseDgZhangShu.lean`](lean/DiffuseDgZhangShu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jielin Yang and Guosheng Fu ([arXiv:2612.02913](https://arxiv.org/abs/2612.02913), *A structure-preserving diffuse-interface discontinuous Galerkin method for two-way coupled rigid bodies in compressible inviscid flow*) pair analytic volume-fraction reconstruction with volume-weighted Zhang--Shu limiters for exact positivity preservation.

## Our Verified Contribution

1. **Universal Zhang--Shu Positivity-Preserving Limiter Theorem (`theta*(uBar - uNode) <= D*uBar -> 0 <= theta*uNode + (D - theta)*uBar`), Universal Two-Phase Volume-Fraction Partition Invariance & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact positivity preservation under scaling.
2. **Exact-Q Zhang--Shu Critical Threshold (`theta* = 5/8`) & Safe Limiter Audit (Python `0/0/0`):** verifies exact positivity.
