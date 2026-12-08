# Sweep #18694 — Affine Threshold Optimal Stopping & Dinkelbach Dispatching for Linear Hawkes (`arXiv:2612.09778`, Cycle #1577)

- **Date:** 2026-12-08
- **Paper:** *Optimal dispatching of linear Hawkes processes*, `arXiv:2612.09778` (`Stochastic Control, Point Processes & Optimal Stopping (math.OC, math.PR)`)
- **Contribution:** [#17427 — `contributions/2026-12-08_hawkes_optimal_dispatch_stopping/NOTE.md`](../contributions/2026-12-08_hawkes_optimal_dispatch_stopping/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18724` | **Lemma ID:** `LEM-2026-12-08-333316936`
- **Verification:** **CLEAN PASS** — python -W error verify_hawkes_optimal_dispatch_stopping.py -> CHECKS=1683/1683, OVERALL: ALL PASS; lean -DwarningAsError=true HawkesOptimalDispatchStopping.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `bbf0ef1e50034a4035af0c81a5d0f1a64af25ac11331cbd8392a9acad8d950e9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational verification of gain identity slope r*theta = r*rho + c0 and affine stopping boundary lambda <= theta*n + c1/r across subcritical Hawkes kernels
Exact verification of jump non-increasing monotonicity condition r*h(0) <= r*rho + c0 and repeated-dispatch net liquidation payoff R(z) - K
Exact discrete Dinkelbach ratio root verification across 1683 rational parameter grids grounding optimal periodic vs impulse dispatching thresholds
