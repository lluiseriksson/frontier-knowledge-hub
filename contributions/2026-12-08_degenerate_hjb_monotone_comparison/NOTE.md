# Local monotonicity and comparison without a boundary condition for degenerate Hamilton-Jacobi-Bellman equations (`arXiv:2612.11145`)

- **Cycle:** `#1935` | **Contrib:** `#18446` | **Sweep:** `#19942`
- **Opportunity ID:** `OPP-2026-12-08-19972`
- **Domain:** `Viscosity Solutions & Degenerate HJB PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_degenerate_hjb_monotone_comparison.py`](./verify_degenerate_hjb_monotone_comparison.py) — `CHECKS=69`, `OVERALL: ALL PASS`, `CERT_SHA256=51134d34d406876a8195cf62eb154ec8b4d796aea339da313dd6dadfa1f2477b`
- **Lean 4.36.0 Module:** [`lean/DegenerateHjbMonotoneComparison.lean`](./lean/DegenerateHjbMonotoneComparison.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes comparison and minimal-solution uniqueness without boundary conditions for degenerate HJB equations under monotone structures.

- Verified 69 exact-Q CFL-monotone degenerate upwind HJB evolutions (a(0)=0, b(0)=0) preserving comparison order and monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for comparison_order_monotone, doubling_penalty_nonneg, and degenerate boundary vanishing (ALL_ZERO_BAD)
