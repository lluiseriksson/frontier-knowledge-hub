# Geometry-Independent Maubach--Traxler Bisections: Constructive Lean 4 Universal k-Generation Simplex-Bisection Total-Volume Conservation 2^k * vol(k) = vol(0), Strict Exponential Refinement Growth & Zero-Axiom [] Kernel

- **Original Paper:** Lars Diening, Johannes Storn, [arXiv:2612.03622](https://arxiv.org/abs/2612.03622)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7e6720429e715e0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_maubach_traxler_bisect.py`](src/verify_maubach_traxler_bisect.py), [`lean/MaubachTraxlerBisect.lean`](lean/MaubachTraxlerBisect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lars Diening and Johannes Storn ([arXiv:2612.03622](https://arxiv.org/abs/2612.03622), *Geometry-independent closure estimates for Maubach--Traxler bisections*) prove n-dimensional bisection closure estimates independent of shape regularity or quasi-uniformity.

## Our Verified Contribution

1. **Universal `k`-Generation Bisection Volume Conservation (`(∀ k, 2*vol(k+1) = vol(k)) -> ∀ k, 2^k * vol(k) = vol(0)`), Strict Exponential Growth (`1 <= 2^k < 2^(k+1)`) & Zero-Axiom `[]` 6-Generation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact multi-generation mesh-volume invariance.
2. **Exact-Q 7-Generation Bisection Volume Conservation Audit (Python `0/0/0`):** certifies exact rational bisection volume.
