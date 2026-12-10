# fast_sddp: A Fast and Reliable Open-Source SDDP Library for Markovian Stochastic Programs (`arXiv:2612.08576`)

- **Cycle:** `#3266` | **Contrib:** `#25521` | **Sweep:** `#28392`
- **Opportunity ID:** `OPP-2026-12-10-28297`
- **Domain:** `Optimization / Mathematical Software (math.OC; cs.MS)`
- **Python Verifier (`-W error`):** [`verify_fast_sddp_stochastic_dp.py`](./verify_fast_sddp_stochastic_dp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=44518aae320607f3987cca4437136832db925ba19d46bc03e9e720458b290588`
- **Lean 4.36.0 Module:** [`FastSddpStochasticDp.lean`](./FastSddpStochasticDp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SDDP concave tangent cut upper envelope V_bar(x) >= V(x) with gap 1/4 at x=3/2 (eq:cuts, eq:new_cut), exact path surrogate telescoping sum z = 10 (lem:telescope), and Markovian expected continuation value V_post = 13 (eq:post_decision).

- Verified 3 exact-Q multistage SDDP suites confirming quadratic concavity tangent upper bounds, path telescoping surrogate identity, and expected continuation weights
- Formalized 20 Init-only Lean 4.36.0 theorems including concave_tangent_upper_bound, telescoping_path_sum, and cut_envelope_dominates (ALL_ZERO_BAD)
