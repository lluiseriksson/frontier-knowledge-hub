# When does turbulence strictly help a feeble fish? (`arXiv:2612.10915`)

- **Cycle:** `#1941` | **Contrib:** `#18452` | **Sweep:** `#19948`
- **Opportunity ID:** `OPP-2026-12-08-19978`
- **Domain:** `Metric Geometry & Control in Flows (math.MG)`
- **Python Verifier (`-W error`):** [`verify_turbulence_feeble_fish_reachability.py`](./verify_turbulence_feeble_fish_reachability.py) — `CHECKS=72`, `OVERALL: ALL PASS`, `CERT_SHA256=ea3fb1d89f0bd81a215290c635ddd9e76d726e9daab51c59009135174b624261`
- **Lean 4.36.0 Module:** [`lean/TurbulenceFeebleFishReachability.lean`](./lean/TurbulenceFeebleFishReachability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes strict swimming enhancement a_* = 1/r <= (1+kappa)^{-1} in divergence-free periodic flows via moving hyperplane barriers and Hamilton-Jacobi cell geometry H_bar(P) > |P|.

- Verified 72 exact-Q periodic shear reachability gains, moving-hyperplane barrier steps x.e + t >= b, and divergence-free zero-mean flux balances
- Formalized 20 Init-only Lean 4.36.0 theorems proving barrier_nondecreasing_step, enhancement_cross_bound, and zero-mean shear symmetries (ALL_ZERO_BAD)
