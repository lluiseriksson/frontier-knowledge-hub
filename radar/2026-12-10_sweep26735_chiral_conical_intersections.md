# Sweep #26735 — Density of zero-energy conical intersections in chiral random-matrix fields (`arXiv:2612.09462`, Cycle #2944)

- **Date:** 2026-12-10
- **Paper:** *Density of zero-energy conical intersections in chiral random-matrix fields*, `arXiv:2612.09462` (`Mathematical Physics & Random Matrix Theory (math-ph)`)
- **Contribution:** [#24089 — `contributions/2026-12-10_chiral_conical_intersections/NOTE.md`](../contributions/2026-12-10_chiral_conical_intersections/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26640` | **Verifier SHA-256:** `ee0232029c93d4143a5e58b398029ea14cb57fd2877c12891a7e73ac723e6458`
- **Verification:** **CLEAN PASS** — `python -W error verify_chiral_conical.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChiralConicalIntersections.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/Gaussian-integer suites covering 4x4 AIII anticommutation, Hermitian/U(1) kernel covariance, and chiral +/-lambda spectral pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including chiral_anticomm_zero, phase_covariant_inner_prod, and det_zero_iff_col_proportional_2x2 (ALL_ZERO_BAD)
