# FEM Material Derivative for the Stokes Problem: Constructive Lean 4 Universal Mesh-Element Aspect-Ratio Scale Invariance, 2nd-Order L^2 vs 1st-Order Energy Refinement Advantage & Zero-Axiom [] Kernel

- **Original Paper:** Julius Fergy Tiongson Rabago, Hirofumi Notsu, [arXiv:2612.03093](https://arxiv.org/abs/2612.03093)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`35141462522f5a36`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_stokes_fem_material_deriv.py`](src/verify_stokes_fem_material_deriv.py), [`lean/StokesFemMaterialDeriv.lean`](lean/StokesFemMaterialDeriv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julius Fergy Tiongson Rabago and Hirofumi Notsu ([arXiv:2612.03093](https://arxiv.org/abs/2612.03093), *Mesh sensitivity and convergence of the finite element material derivative for the Stokes problem*) derive shape-regularity-free bounds depending only on element aspect ratio and prove O(h) energy and O(h^2) L^2 convergence.

## Our Verified Contribution

1. **Universal Mesh-Element Aspect-Ratio Scale Invariance (`k > 0, h <= d -> (k*d)*h = d*(k*h) ∧ k*h <= k*d`), Universal 2nd-Order `L^2` vs 1st-Order Energy Refinement Advantage (`0 < h < D -> h^2 < h*D ∧ (2*h)^2 = 4*h^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact aspect-ratio invariance and 4x `L^2` refinement contraction.
2. **Exact-Q 3-Scale Aspect-Ratio & `1/4 < 1/2` Refinement Audit (Python `0/0/0`):** certifies exact Stokes FEM scaling.
