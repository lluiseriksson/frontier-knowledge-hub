# Irreducible rank-two dual-rotation in stationary axisymmetric spacetimes (`arXiv:2612.09326`)

- **Cycle:** `#3004` | **Contrib:** `#24149` | **Sweep:** `#26795`
- **Opportunity ID:** `OPP-2026-12-10-26700`
- **Domain:** `General Relativity & Differential Geometry (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_dual_rotation_spacetime.py`](./verify_dual_rotation_spacetime.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f1d516f4e311bee24f7034578e80a340174d77bf4571e20c0ed330123756db9b`
- **Lean 4.36.0 Module:** [`DualRotationAxisymmetric.lean`](./DualRotationAxisymmetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ernst complex 1-form wedge A_K ^ bar(A_K) eq:Awedge, chiral decomposition polarization sum |B_+|^2 + |B_-|^2 = 2(|B_p|^2 + |B_q|^2) eq:alignment, and alignment wedge identity eq:alignmentwedge.

- Verified 3 exact-Q suites covering 1-form wedge antisymmetry, chiral B_+- polarization identities, and complex phase norm invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_b_diff_norm, alignment_wedge_from_b, and complex_mult_norm_id (ALL_ZERO_BAD)
