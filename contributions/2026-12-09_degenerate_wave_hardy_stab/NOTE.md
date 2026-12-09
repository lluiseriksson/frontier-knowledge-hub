# Optimal logarithmic stabilization for a weakly degenerate wave equation with boundary feedback (`arXiv:2612.10614`)

- **Cycle:** `#2511` | **Contrib:** `#21016` | **Sweep:** `#23187`
- **Opportunity ID:** `OPP-2026-12-09-22713`
- **Domain:** `Degenerate Hyperbolic PDEs, Hardy Inequalities & Boundary Feedback (math.AP, math.OC)`
- **Python Verifier (`-W error`):** [`verify_degenerate_wave_hardy_stab.py`](./verify_degenerate_wave_hardy_stab.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ed59431926af04aacb00a155b67292c8b340959e56f07b126d0ec36b2fad71b4`
- **Lean 4.36.0 Module:** [`lean/DegenerateWaveHardyStab.lean`](./lean/DegenerateWaveHardyStab.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies degenerate Hardy constant 4/(1-alpha)^2 monotonicity, weighted H^1 Cauchy-Schwarz identity, and boundary-feedback energy dissipation.

- Verified 3 exact-Q degenerate Hardy constant scaling, weighted Sobolev inner-product Cauchy-Schwarz, and boundary energy decay checks
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_inner_cs_identity, hardy_denom_antitone, and weighted_energy_dissipates (ALL_ZERO_BAD)
