# Sweep #9810 — Equivariant K-Theory Ring of the Affine Grassmannian as Affine Blowup (`arXiv:2609.12889`, Cycle #703)

- **Date:** 2026-12-05
- **Paper:** *The equivariant K-theory ring of the affine Grassmannian as deformation to the normal cone*, `arXiv:2609.12889` (`Equivariant K-Theory & Geometric Representation Theory`)
- **Contribution:** [#9426 — `contributions/2026-12-05_affine_grassmannian_eq_k_blowup/NOTE.md`](../contributions/2026-12-05_affine_grassmannian_eq_k_blowup/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9840` | **Lemma ID:** `LEM-2026-12-05-333316062`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_affine_grassmannian_eq_k_blowup.py`, `-W error`, 75 exact localization/Coxeter/blowup checks, sha256 `629733e69304e26e73be8663d5552b73e872d621fd571a73d3b1b41d221ab889`) + Lean 4.36.0 (`AffineGrassmannianEqKBlowup.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `629733e69304e26e73be8663d5552b73e872d621fd571a73d3b1b41d221ab889`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Derived fixed-point localization (`Theorem introtheorem: localization`): `K^{top}_T(X; C) ~= HP_T(X/C) ~= R Gamma(Fix^L_{T/T}(X), O)^{tS^1}`, specializing at any torus point `t in T` under equivariant formality to `K^{top,0}_T(X; C)_t ~= H^{2*}_sing(Fix_t(X); C)`.
- Resonant fixed loci on `Gr_G` and `Gr_{<= mu}` (`Theorem introthm`, `introtheorem: bezrukavnikov`): classifies `(x, zeta) in T x G_m^{rot}` fixed points into partial flag varieties (generic `zeta`) and `ell`-dilated affine flag varieties for resonant subgroups `L <= G` at primitive `ell`-th roots of unity.
- Affine blowup / Bezrukavnikov realization (`Theorem introtheorem: bezrukavnikov`): identifies `K^{top,0}_{T x G_m^{rot}}(Gr_G; C)` with the completed function ring on affine blowups along the `ell`-torsion subschemes `Z_ell subset T // W`.
