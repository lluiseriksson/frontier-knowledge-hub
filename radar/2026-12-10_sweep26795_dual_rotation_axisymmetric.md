# Sweep #26795 — Irreducible rank-two dual-rotation in stationary axisymmetric spacetimes (`arXiv:2612.09326`, Cycle #3004)

- **Date:** 2026-12-10
- **Paper:** *Irreducible rank-two dual-rotation in stationary axisymmetric spacetimes*, `arXiv:2612.09326` (`General Relativity & Differential Geometry (gr-qc)`)
- **Contribution:** [#24149 — `contributions/2026-12-10_dual_rotation_axisymmetric/NOTE.md`](../contributions/2026-12-10_dual_rotation_axisymmetric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26700` | **Verifier SHA-256:** `f1d516f4e311bee24f7034578e80a340174d77bf4571e20c0ed330123756db9b`
- **Verification:** **CLEAN PASS** — `python -W error verify_dual_rotation_spacetime.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DualRotationAxisymmetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 1-form wedge antisymmetry, chiral B_+- polarization identities, and complex phase norm invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_b_diff_norm, alignment_wedge_from_b, and complex_mult_norm_id (ALL_ZERO_BAD)
