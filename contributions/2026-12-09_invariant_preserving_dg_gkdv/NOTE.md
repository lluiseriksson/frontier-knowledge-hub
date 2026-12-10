# Optimization-based invariant preservation in high-order discontinuous Galerkin discretizations for the generalized Korteweg-de Vries equation (`arXiv:2612.09886`)

- **Cycle:** `#2792` | **Contrib:** `#22812` | **Sweep:** `#25248`
- **Opportunity ID:** `OPP-2026-12-09-25153`
- **Domain:** `Numerical PDEs & Conservative Schemes, Discontinuous Galerkin KdV (math.NA)`
- **Python Verifier (`-W error`):** [`verify_dg_kdv_invariants.py`](./verify_dg_kdv_invariants.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c01a5bb9072a050c46190107ce6de9511e7abe900961206b12f2b5602c4a1d09`
- **Lean 4.36.0 Module:** [`lean/DGKdVInvariantPreserving.lean`](./lean/DGKdVInvariantPreserving.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DG trace jump-average conservation (u^- v^- - u^+ v^+ = -({u}[v]+{v}[u])), skew midpoint energy preservation (diff=1/900), and KdV Hamiltonian (463/5184).

- Verified 3 exact-Q suites covering DG interface bilinear jump-average identity, skew-symmetric midpoint step preservation, and KdV Hamiltonian H=463/5184
- Formalized 20 Init-only Lean 4.36.0 theorems including dg_trace_bilinear_identity, dg_sq_jump_eq, and midpointStepDiff_telescope_3 (ALL_ZERO_BAD)
