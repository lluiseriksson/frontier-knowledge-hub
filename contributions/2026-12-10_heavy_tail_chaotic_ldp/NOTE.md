# Large Deviations for Heavy Tailed Observations along chaotic orbits (`arXiv:2612.08460`)

- **Cycle:** `#3302` | **Contrib:** `#25887` | **Sweep:** `#28873`
- **Opportunity ID:** `OPP-2026-12-10-28778`
- **Domain:** `Dynamical Systems / Probability (math.DS; math.PR)`
- **Python Verifier (`-W error`):** [`verify_heavy_tail_chaotic_ldp.py`](./verify_heavy_tail_chaotic_ldp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5c6a1e6760f452634b6e6c5b895a5a5eb08b5066e380f91e0f89ca6f38f56198`
- **Lean 4.36.0 Module:** [`HeavyTailChaoticLdp.lean`](./HeavyTailChaoticLdp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Pareto regular variation homogeneity u^{-alpha} y^{-alpha} = (uy)^{-alpha} (lem:Y0, rv-x0), block & limit deviation triangle bounds across 3 asymptotic regimes (prop:block, cor:useful-limits), and chaotic orbit exit-window intersection telescoping (eq:W-def).

- Verified 3 exact-Q heavy-tailed dynamical systems suites confirming Pareto regular-variation scaling, block/limit inequalities across 3 regimes, and exit-window splits
- Formalized 20 Init-only Lean 4.36.0 theorems including pareto_cube_monotone, block_error_bound_scaled, and window_length_split (ALL_ZERO_BAD)
