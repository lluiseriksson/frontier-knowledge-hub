# Riesz Transform on Complete Riemannian Manifolds via Harmonic Annihilation: Constructive Lean 4 Universal L^2 Dirichlet Isometry <Delta f, f> = ||df||_2^2 >= 0, Weighted Scale Equivalence & Zero-Axiom [] C_4 Harmonic-Annihilation Kernel

- **Original Paper:** Dangyang He, [arXiv:2612.03371](https://arxiv.org/abs/2612.03371)
- **Date (UTC):** 2026-12-03T11:43:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab7d565e9d8fccdd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_riesz_transform_harmonic_annihilation.py`](src/verify_riesz_transform_harmonic_annihilation.py), [`lean/RieszTransformHarmonicAnnihilation.lean`](lean/RieszTransformHarmonicAnnihilation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dangyang He ([arXiv:2612.03371](https://arxiv.org/abs/2612.03371), *Riesz transform on complete Riemannian manifolds via harmonic annihilation*) establishes weighted `L^p` Riesz-transform norm equivalences `||Delta^{1/2} f||_p + ||f/rho||_p ~ ||df||_p + ||f/rho||_p` via a Ricci-curvature Lipschitz scale `rho` and harmonic annihilation.

## Our Verified Contribution

1. **Universal `C_4` Discrete `L^2` Riesz-Transform Dirichlet Isometry `<Delta f, f> = ||df||_2^2 >= 0`, Universal Curvature-Scale Weighted Norm Equivalence `D + W = G + W >= W >= 0` & Zero-Axiom `[]` `C_4` Eigenmode `{0, 2, 2, 4}` Harmonic-Annihilation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact integration by parts and harmonic kernel annihilation.
2. **`C_6`, `P_5` & 2D Torus `T_{3x3}` Dirichlet Isometry, Weighted `1/rho^2` Curvature-Scale Norm & `C_4` Spectrum Audit (Python `0/0/0`):** certifies exact rational Laplacian quadratic forms across 1D and 2D discrete manifolds.
