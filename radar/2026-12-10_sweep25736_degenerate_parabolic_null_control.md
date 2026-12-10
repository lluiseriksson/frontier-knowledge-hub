# Sweep #25736 — Null Controllability and Lack of Controllability for a Two-Dimensional Completely Degenerate Parabolic Equation (`arXiv:2612.09809`, Cycle #2835)

- **Date:** 2026-12-10
- **Paper:** *Null Controllability and Lack of Controllability for a Two-Dimensional Completely Degenerate Parabolic Equation*, `arXiv:2612.09809` (`Partial Differential Equations & Control Theory, Degenerate Parabolic Equations (math.AP, math.OC)`)
- **Contribution:** [#23225 — `contributions/2026-12-10_degenerate_parabolic_null_control/NOTE.md`](../contributions/2026-12-10_degenerate_parabolic_null_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25641` | **Verifier SHA-256:** `e55083b551685f049a9ec4db2d8fcede4fc79e2ded831a4bee269e91d6f0cada`
- **Verification:** **CLEAN PASS** — `python -W error verify_degenerate_parabolic_control.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DegenerateParabolicControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Hardy-type degeneracy weights, reflection map bounds across x2=delta, and weighted H^1 inner products
- Formalized 20 Init-only Lean 4.36.0 theorems including reflection_involutive, l2_double_triangle_ineq, and alpha_critical_interval (ALL_ZERO_BAD)
