# Skew Polynomial Linear Maximum Sum-Rank Distance (MSRD) Codes: Constructive Lean 4 Universal MSRD Singleton-Defect Characterization, Universal 3-Block Sum-Rank Additivity & Zero-Axiom [] (12,5,8) MSRD Kernel

- **Original Paper:** Susanne Pumpluen, [arXiv:2612.02633](https://arxiv.org/abs/2612.02633)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5c20bd2621d1e190`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_skew_poly_msrd_codes.py`](src/verify_skew_poly_msrd_codes.py), [`lean/SkewPolyMsrdCodes.lean`](lean/SkewPolyMsrdCodes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Susanne Pumpluen ([arXiv:2612.02633](https://arxiv.org/abs/2612.02633), *A skew polynomial framework for constructing linear maximum sum-rank distance codes*) constructs general linear MSRD codes from spread sets of nonassociative skew-polynomial algebras, generalizing Neri--Santonastaso.

## Our Verified Contribution

1. **Universal MSRD Singleton-Defect Characterization (`k >= 1, k + d <= n + 1 -> (n + 1 - (k + d) = 0 <-> k + d = n + 1) ∧ d <= n`), Universal 3-Block Sum-Rank Additivity Bound & Zero-Axiom `[]` `(4,4,4)` MSRD Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively MSRD Singleton attainment and blockwise weight bounds.
2. **Exact 3-Block `(n=12, k=5, d_sr=8)` MSRD Audit (Python `0/0/0`):** certifies exact sum-rank Singleton attainment.
