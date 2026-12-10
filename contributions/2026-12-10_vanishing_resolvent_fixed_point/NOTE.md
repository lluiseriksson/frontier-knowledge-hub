# Sharp Vanishing-Resolvent Thresholds for Viscosity Equilibrium and Split Fixed-Point Iterations (`arXiv:2612.09454`)

- **Cycle:** `#2948` | **Contrib:** `#24093` | **Sweep:** `#26739`
- **Opportunity ID:** `OPP-2026-12-10-26644`
- **Domain:** `Functional Analysis & Fixed-Point Iterations (math.FA)`
- **Python Verifier (`-W error`):** [`verify_vanishing_resolvent.py`](./verify_vanishing_resolvent.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9323ff158648de149a112584f5d3b2288287d72adc9f01eb976a6d675be113b4`
- **Lean 4.36.0 Module:** [`VanishingResolventFixedPoint.lean`](./VanishingResolventFixedPoint.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies equilibrium resolvent Q_r descent eq:resolvent / eq:resolvent-descent, beta-demicontractive averaged relaxed step eq:relaxed-descent, and outer viscosity Fejer descent recursion eq:outer-descent (lem:outer-descent, thm:main).

- Verified 3 exact-Q suites covering monotone equilibrium resolvent descent, averaged operator dissipation margins, and 5-step viscosity outer descent
- Formalized 20 Init-only Lean 4.36.0 theorems including inner_sq_decomp, resolvent_descent_from_phi, and relaxed_step_identity (ALL_ZERO_BAD)
