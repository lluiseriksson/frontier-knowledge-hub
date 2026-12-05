# Equivariant `K`-Theory Ring of the Affine Grassmannian as Deformation to Normal Cone (arXiv:2609.12889)

- **Author:** Jakub Löwit (ISTA)
- **Core Results:**
  - **Derived Fixed-Point Localization (`Theorem introtheorem: localization`):** Identifies `K^{top}_T(X; C) ~= HP_T(X / C) ~= R Gamma(Fix^L_{T/T}(X), O)^{tS^1}`, specializing at any torus point `t in T` under equivariant formality to `K^{top, 0}_T(X; C)_t ~= H^{2*}_sing(Fix_t(X); C)`.
  - **Bezrukavnikov Conjecture & Resonant Fixed Points (`Theorem introthm`, `introtheorem: bezrukavnikov`):** Classifies `(x, zeta) in T x G_m^{rot}` fixed points on `Gr_G` and `Gr_{<= mu}` as unions of partial flag varieties (generic `zeta`) or `ell`-dilated affine flag varieties for a resonant subgroup `L <= G` (`zeta` primitive `ell`-th root of unity), and proves `K^{top,0}_{T x G_m^{rot}}(Gr_G; C)` equals the completed ring of functions on affine blowups along the `ell`-torsion subschemes `Z_ell subset T // W`.
- **Verification:** `verify_affine_grassmannian_eq_k_blowup.py` + `AffineGrassmannianEqKBlowup.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
