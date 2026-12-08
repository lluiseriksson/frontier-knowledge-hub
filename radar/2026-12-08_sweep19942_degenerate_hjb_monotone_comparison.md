# Sweep #19942 — Local monotonicity and comparison without a boundary condition for degenerate Hamilton-Jacobi-Bellman equations (`arXiv:2612.11145`, Cycle #1935)

- **Date:** 2026-12-08
- **Paper:** *Local monotonicity and comparison without a boundary condition for degenerate Hamilton-Jacobi-Bellman equations*, `arXiv:2612.11145` (`Viscosity Solutions & Degenerate HJB PDEs (math.AP)`)
- **Contribution:** [#18446 — `contributions/2026-12-08_degenerate_hjb_monotone_comparison/NOTE.md`](../contributions/2026-12-08_degenerate_hjb_monotone_comparison/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19972` | **Verifier SHA-256:** `51134d34d406876a8195cf62eb154ec8b4d796aea339da313dd6dadfa1f2477b`
- **Verification:** **CLEAN PASS** — `python -W error verify_degenerate_hjb_monotone_comparison.py` -> `CHECKS=69`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DegenerateHjbMonotoneComparison.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 69 exact-Q CFL-monotone degenerate upwind HJB evolutions (a(0)=0, b(0)=0) preserving comparison order and monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for comparison_order_monotone, doubling_penalty_nonneg, and degenerate boundary vanishing (ALL_ZERO_BAD)
