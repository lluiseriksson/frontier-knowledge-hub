# Sweep #18671 — Minimum-Time Impulsive Control Under Delayed State Caps (`arXiv:2612.09216`, Cycle #1554)

- **Date:** 2026-12-08
- **Paper:** *Reform Timing under Political Stress: Feasibility, Stages and Speed*, `arXiv:2612.09216` (`Optimization & Control / State-Constrained Impulsive Optimal Control (math.OC)`)
- **Contribution:** [#17404 — `contributions/2026-12-08_impulsive_reform_time_control/NOTE.md`](../contributions/2026-12-08_impulsive_reform_time_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18701` | **Lemma ID:** `LEM-2026-12-08-333316913`
- **Verification:** **CLEAN PASS** — python -W error verify_impulsive_reform_time_control.py -> CHECKS=39/39, OVERALL: ALL PASS; lean -DwarningAsError=true ImpulsiveReformTimeControl.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `5ce3a2b0cc89fe8421730d5e606aa19be701fa8d9bb5455d82b9a1cc417579af`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact dimensionless invariant verification kappa = (a/rho)/b and rate-cap completion bound w/U = rho*Q/U_phys
Exact conservation of W(t) + y(t) across instantaneous measure atoms (W, y) -> (W - q, y + q) preserving 0 <= y <= y0 + (1 + kappa)*w
Exact algebraic proof of Proposition 1 showing positive final atom q > 0 forces x(T) < 0 so the final active cap maximum occurs strictly during recovery with x'' < 0
