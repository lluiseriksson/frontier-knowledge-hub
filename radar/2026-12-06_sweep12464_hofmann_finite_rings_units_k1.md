# Sweep #12464 — Hofmann (arXiv:2506.00266): Determining Unit Groups & K_1 of Finite Rings (`arXiv:2506.00266`, Cycle #1132)

- **Date:** 2026-12-06
- **Paper:** *Determining unit groups and K_1 of finite rings*, `arXiv:2506.00266` (`math.NT`)
- **Contribution:** [#11669 — `contributions/2026-12-06_hofmann_finite_rings_units_k1/NOTE.md`](../contributions/2026-12-06_hofmann_finite_rings_units_k1/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12494` | **Lemma ID:** `LEM-2026-12-06-333316491`
- **Verification:** **CLEAN PASS** — 21 zero-float finite-ring Jacobson extension & F_2[D_8] unit checks pass (SHA-256 `88b21002608118acb1c179f1117810bfc70dae0b612634644747c689734e8e18`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Jacobson extensions and quadratic series quotients across Z/p^4 Z (p=2,3,5), M_2(F_p[eps]/(eps^2)) (p=2,3), and upper-triangular T_3(F_2) commutator containment in 1 + J^2.
Computed exact F_2[D_8] radical nilpotency (j^4 = 0), unit inverse formula 1 + j + j^2 + j^3 across all 128 units, commutator subgroup, and GL_2(F_p) Dieudonne derived subgroups.
Formalized 20 constructive Lean 4.36.0 theorems proving extension order multiplicativity, dual-radical abelianity/inverses, nilpotent degree-4 inversion, and SL_2 elementary transvection determinant preservation.
