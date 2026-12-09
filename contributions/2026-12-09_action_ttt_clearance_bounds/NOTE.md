# ActionTTT: Geometry-Grounded Test-Time Training for Driving Action Models (`arXiv:2612.11112`)

- **Cycle:** `#2280` | **Contrib:** `#19626` | **Sweep:** `#21622`
- **Opportunity ID:** `OPP-2026-12-09-21652`
- **Domain:** `Geometry-Grounded Driving Test-Time Training (cs.CV, cs.RO)`
- **Python Verifier (`-W error`):** [`verify_action_ttt_clearance_bounds.py`](./verify_action_ttt_clearance_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a3104674d7a0aba697f7e524deaab213da0ce59d2be961313a3d86ae6ab3520b`
- **Lean 4.36.0 Module:** [`lean/ActionTttClearanceBounds.lean`](./lean/ActionTttClearanceBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies signed obstacle clearance barrier d^2 - r^2 = (d - r)(d + r) and linearized TTT gradient-step descent identity (e - step)^2 - e^2 = step*(step - 2*e).

- Verified 3 exact-Q ActionTTT residual step-descent and collision-clearance barrier checks
- Formalized 20 Init-only Lean 4.36.0 theorems including clearGap_factored, tttLossDelta_factored, and tttLossDelta_strict_dec (ALL_ZERO_BAD)
