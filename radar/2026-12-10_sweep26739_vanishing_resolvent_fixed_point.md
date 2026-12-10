# Sweep #26739 — Sharp Vanishing-Resolvent Thresholds for Viscosity Equilibrium and Split Fixed-Point Iterations (`arXiv:2612.09454`, Cycle #2948)

- **Date:** 2026-12-10
- **Paper:** *Sharp Vanishing-Resolvent Thresholds for Viscosity Equilibrium and Split Fixed-Point Iterations*, `arXiv:2612.09454` (`Functional Analysis & Fixed-Point Iterations (math.FA)`)
- **Contribution:** [#24093 — `contributions/2026-12-10_vanishing_resolvent_fixed_point/NOTE.md`](../contributions/2026-12-10_vanishing_resolvent_fixed_point/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26644` | **Verifier SHA-256:** `9323ff158648de149a112584f5d3b2288287d72adc9f01eb976a6d675be113b4`
- **Verification:** **CLEAN PASS** — `python -W error verify_vanishing_resolvent.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VanishingResolventFixedPoint.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering monotone equilibrium resolvent descent, averaged operator dissipation margins, and 5-step viscosity outer descent
- Formalized 20 Init-only Lean 4.36.0 theorems including inner_sq_decomp, resolvent_descent_from_phi, and relaxed_step_identity (ALL_ZERO_BAD)
