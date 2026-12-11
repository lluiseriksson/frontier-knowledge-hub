# Cost-Aware Distributionally Robust Optimization (`arXiv:2612.17093`)

- **Cycle:** `#3615` | **Contrib:** `#28080` | **Sweep:** `#31411`
- **Opportunity ID:** `OPP-2026-12-11-30426`
- **Domain:** `Optimization and Control (math.OC); Machine Learning (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_cadro_fsd_dro_sublevels.py`](./verify_cadro_fsd_dro_sublevels.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7a6f117211c7032c2a407a99fdf287bf1df7a16a55d8bb829cefdaf87d41c397`
- **Lean 4.36.0 Module:** [`CadroFsdDroSublevels.lean`](./CadroFsdDroSublevels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CADRO first-order stochastic dominance (FSD) sublevel DRO bounds (eq:cost-ineq, prop:sublevel-reformulation, prop:calibration-ks): exact nested sublevel telescoping r_{N+1} - sum (r_{i+1}-r_i)*1_{Xi_i} = r_k, KS simplex weights sum w_i = 1, and worst-case dominance over SAA.

- Verified 3 exact-Q DRO suites confirming sublevel indicator telescoping, KS distribution-free weight simplex, and exact SAA <= CADRO dominance
- Formalized 20 Init-only Lean 4.36.0 theorems including sublevel_telescope_three, ks_weights_telescope, and dual_epigraph_weak_duality (ALL_ZERO_BAD)
