# Equivalent conditions for the double of a non-collapsed RCD space along its boundary (`arXiv:2612.11077`)

- **Cycle:** `#1912` | **Contrib:** `#18423` | **Sweep:** `#19919`
- **Opportunity ID:** `OPP-2026-12-08-19949`
- **Domain:** `Metric Measure & RCD Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_rcd_double_boundary_equivalence.py`](./verify_rcd_double_boundary_equivalence.py) — `CHECKS=67`, `OVERALL: ALL PASS`, `CERT_SHA256=2e34764e68c12f4de535996e51c2eaedadcaa33c0ece35c149fdb49dacfc2969`
- **Lean 4.36.0 Module:** [`lean/RcdDoubleBoundaryEquivalence.lean`](./lean/RcdDoubleBoundaryEquivalence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes 1-PI and local finite-perimeter equivalence for doubled ncRCD(K,n) spaces via semilocal Ahlfors n-regularity, codimension-1 boundary trace estimates, and geodesic convexity.

- Verified exact Q Ahlfors double measure bounds r^n / a(R) <= m_hat(B) <= 2 a(2R) r^n, codimension-1 boundary trace exponent matching r^{n-1}, and 1D Poincare affine bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for codimension-1 trace scaling r^{n-1} > 0, doubling power 2^{n+1}, and Poincare dilation bounds (ALL_ZERO_BAD)
