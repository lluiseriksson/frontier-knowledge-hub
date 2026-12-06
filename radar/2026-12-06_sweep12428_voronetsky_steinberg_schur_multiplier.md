# Sweep #12428 — Voronetsky (arXiv:2507.04519): Schur Multipliers of Locally Isotropic & Root-Graded Steinberg Groups (`arXiv:2507.04519`, Cycle #1096)

- **Date:** 2026-12-06
- **Paper:** *Locally isotropic Steinberg groups II. Schur multipliers*, `arXiv:2507.04519` (`math.KT`)
- **Contribution:** [#11632 — `contributions/2026-12-06_voronetsky_steinberg_schur_multiplier/NOTE.md`](../contributions/2026-12-06_voronetsky_steinberg_schur_multiplier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12458` | **Lemma ID:** `LEM-2026-12-06-333316455`
- **Verification:** **CLEAN PASS** — 25 zero-float exact-Z root-system checks pass (SHA-256 `f79acff7099497e09da3be2cf7e29f2b37030017ec30781fafa9257cc4041215`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Cartan integrality and Weyl reflection closure across root systems A_l, B_l, D_l (rank >= 3) and H_3->D_6 (60 roots) correspondence.
Confirmed exact exception classification tables for root-graded vs locally isotropic Schur multipliers and char 2,3 annihilation divisors.
Formalized 20 constructive Lean 4.36.0 theorems covering root count monotonicity, B_l-D_l difference 2l, and sphere tangent isotropic rank bounds.
