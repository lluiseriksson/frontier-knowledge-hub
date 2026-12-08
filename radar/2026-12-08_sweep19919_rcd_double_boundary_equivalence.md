# Sweep #19919 — Equivalent conditions for the double of a non-collapsed RCD space along its boundary (`arXiv:2612.11077`, Cycle #1912)

- **Date:** 2026-12-08
- **Paper:** *Equivalent conditions for the double of a non-collapsed RCD space along its boundary*, `arXiv:2612.11077` (`Metric Measure & RCD Geometry (math.DG)`)
- **Contribution:** [#18423 — `contributions/2026-12-08_rcd_double_boundary_equivalence/NOTE.md`](../contributions/2026-12-08_rcd_double_boundary_equivalence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19949` | **Verifier SHA-256:** `2e34764e68c12f4de535996e51c2eaedadcaa33c0ece35c149fdb49dacfc2969`
- **Verification:** **CLEAN PASS** — `python -W error verify_rcd_double_boundary_equivalence.py` -> `CHECKS=67`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RcdDoubleBoundaryEquivalence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Ahlfors double measure bounds r^n / a(R) <= m_hat(B) <= 2 a(2R) r^n, codimension-1 boundary trace exponent matching r^{n-1}, and 1D Poincare affine bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for codimension-1 trace scaling r^{n-1} > 0, doubling power 2^{n+1}, and Poincare dilation bounds (ALL_ZERO_BAD)
