# Sweep #23651 — Bessel-Function Expansions and Terras decomposition of the Inhomogeneous Epstein Zeta Function with Applications to Lattice Theory (`arXiv:2612.10574`, Cycle #2530)

- **Date:** 2026-12-09
- **Paper:** *Bessel-Function Expansions and Terras decomposition of the Inhomogeneous Epstein Zeta Function with Applications to Lattice Theory*, `arXiv:2612.10574` (`Inhomogeneous Epstein Zeta Function, Lattice Forms & Orthogonal Gram Matrices (math-ph)`)
- **Contribution:** [#21420 — `contributions/2026-12-09_epstein_zeta_lattice_quad/NOTE.md`](../contributions/2026-12-09_epstein_zeta_lattice_quad/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23556` | **Verifier SHA-256:** `f321f7342b5dec9e1b581a9a8017159472f586ed590b477d6f18a3db7e675033`
- **Verification:** **CLEAN PASS** — `python -W error verify_epstein_zeta_lattice_quad.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EpsteinZetaLatticeQuad.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q lattice quadratic shift, rational orthogonal Gram invariance, and integer inner-product checks
- Formalized 20 Init-only Lean 4.36.0 theorems including quad_shift_1d_expand, quad_shift_neg_symm, and orthog_rotation_345_gram_det (ALL_ZERO_BAD)
