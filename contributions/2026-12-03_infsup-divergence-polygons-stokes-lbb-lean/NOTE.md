# Inf-Sup Constant of Divergence on Regular Polygons: Constructive Lean 4 Universal 3-Cell Stokes LBB beta^2 = 1 Identity, Discrete Div-Grad Negative Adjoint & Zero-Axiom [] Fundamental-Mode Kernel

- **Original Paper:** Xuefeng Liu, [arXiv:2612.03840](https://arxiv.org/abs/2612.03840)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc8758eb218b6ad3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_infsup_divergence_polygons.py`](src/verify_infsup_divergence_polygons.py), [`lean/InfSupDivergencePolygons.lean`](lean/InfSupDivergencePolygons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuefeng Liu ([arXiv:2612.03840](https://arxiv.org/abs/2612.03840), *The inf-sup constant of the divergence on regular polygons*) establishes sharp bounds and computations for the Babuška-Brezzi / Stokes divergence inf-sup constant on regular polygons.

## Our Verified Contribution

1. **Universal 3-Cell Stokes LBB Inf-Sup Constant `beta^2 = 1` Identity (`||grad p||^2 - ||p||^2 = 3*(p0+p2)^2 >= 0` on `sum p_i = 0`), Universal Discrete Div-Grad Negative Adjoint & Zero-Axiom `[]` Saturation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the sharp discrete LBB constant `beta^2 = 1` attained at `(1, 0, -1)` and exact integration-by-parts `<div u, p> = -<u, grad p>`.
2. **2D 3x3 MAC-Grid Div-Grad Adjoint, 121-Pair 3-Cell LBB Inf-Sup & Discrete Gauss Divergence Audit (Python `0/0/0`):** certifies exact zero-mean preservation and sharp LBB saturation.
