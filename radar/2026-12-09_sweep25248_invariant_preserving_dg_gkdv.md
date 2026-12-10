# Sweep #25248 — Optimization-based invariant preservation in high-order discontinuous Galerkin discretizations for the generalized Korteweg-de Vries equation (`arXiv:2612.09886`, Cycle #2792)

- **Date:** 2026-12-09
- **Paper:** *Optimization-based invariant preservation in high-order discontinuous Galerkin discretizations for the generalized Korteweg-de Vries equation*, `arXiv:2612.09886` (`Numerical PDEs & Conservative Schemes, Discontinuous Galerkin KdV (math.NA)`)
- **Contribution:** [#22812 — `contributions/2026-12-09_invariant_preserving_dg_gkdv/NOTE.md`](../contributions/2026-12-09_invariant_preserving_dg_gkdv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25153` | **Verifier SHA-256:** `c01a5bb9072a050c46190107ce6de9511e7abe900961206b12f2b5602c4a1d09`
- **Verification:** **CLEAN PASS** — `python -W error verify_dg_kdv_invariants.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DGKdVInvariantPreserving.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering DG interface bilinear jump-average identity, skew-symmetric midpoint step preservation, and KdV Hamiltonian H=463/5184
- Formalized 20 Init-only Lean 4.36.0 theorems including dg_trace_bilinear_identity, dg_sq_jump_eq, and midpointStepDiff_telescope_3 (ALL_ZERO_BAD)
