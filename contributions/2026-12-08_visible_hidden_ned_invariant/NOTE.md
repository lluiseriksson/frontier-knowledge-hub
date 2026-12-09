# Exact magnetically charged black holes in visible-hidden nonlinear electrodynamics with curvature couplings (`arXiv:2612.11131`)

- **Cycle:** `#2275` | **Contrib:** `#19211` | **Sweep:** `#21172`
- **Opportunity ID:** `OPP-2026-12-08-21202`
- **Domain:** `Nonlinear Electrodynamics & Magnetically Charged Black Holes (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_visible_hidden_ned_invariant.py`](./verify_visible_hidden_ned_invariant.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1643e3d3c90998d63202239ca5048d78261a8c0032cc28947f77fa019b715ad6`
- **Lean 4.36.0 Module:** [`lean/VisibleHiddenNedInvariant.lean`](./lean/VisibleHiddenNedInvariant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies visible-hidden NED coupled quadratic invariant completeness 4*(u^2 + v^2 + alpha*u*v) = (2u + alpha*v)^2 + (4 - alpha^2)*v^2 and positivity for |alpha| <= 2.

- Verified 3 exact-Q coupled electromagnetic duality invariant regimes confirming positivity across |alpha| <= 2
- Formalized 20 Init-only Lean 4.36.0 theorems including coupledW_complete_square, coupledW_alpha_neg_two, and coupledW_symm (ALL_ZERO_BAD)
