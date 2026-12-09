# An Optimally Convergent and Locking-Free Multiplier Method for Signorini-Tresca Frictional Contact Based on Strongly Symmetric Staggered Discontinuous Galerkin (`arXiv:2612.10387`)

- **Cycle:** `#2595` | **Contrib:** `#21485` | **Sweep:** `#23716`
- **Opportunity ID:** `OPP-2026-12-09-23621`
- **Domain:** `Numerical Analysis, Frictional Contact & Staggered DG (math.NA, math-ph)`
- **Python Verifier (`-W error`):** [`verify_signorini_tresca_sdg_elastic.py`](./verify_signorini_tresca_sdg_elastic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6ca6eb21e418a83c74fa8a3fe7963a75c11340b143eabb16ae75f3eb2eba5b87`
- **Lean 4.36.0 Module:** [`lean/SignoriniTrescaSdgElastic.lean`](./lean/SignoriniTrescaSdgElastic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact compliance-tensor trace-deviator splitting, traceless deviatoric projection, and Tresca slip threshold scaling.

- Verified 3 exact-Q compliance trace-deviator decomposition, Signorini gap complementarity, and Tresca yield bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dev_trace_zero, bulkModDenom, and signoriniGap bounds (ALL_ZERO_BAD)
