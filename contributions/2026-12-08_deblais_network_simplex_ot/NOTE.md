# deblais: A Network Simplex for Exact Optimal Transport in Linear Memory (`arXiv:2612.10976`)

- **Cycle:** `#1959` | **Contrib:** `#18470` | **Sweep:** `#19966`
- **Opportunity ID:** `OPP-2026-12-08-19996`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_deblais_network_simplex_ot.py`](./verify_deblais_network_simplex_ot.py) — `CHECKS=65`, `OVERALL: ALL PASS`, `CERT_SHA256=5d84ef29c7f8813a83beba98cd366dc4538f2c81dfb93bb23c254096b4d11d7d`
- **Lean 4.36.0 Module:** [`lean/DeblaisNetworkSimplexOt.lean`](./lean/DeblaisNetworkSimplexOt.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Computes exact discrete Kantorovich OT in linear O(n+m) basis memory via spanning-tree simplex potentials, translation-centered quadratic costs, and box reduced-cost lower bounds.

- Verified 65 exact-Q network-simplex primal-dual solutions, complementary slackness, centering identity c = c' + s_i + t_j, and box reduced-cost bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including dual_potential_shift_preserves_rc, centering_sq_expansion, and box_pruning_monotone (ALL_ZERO_BAD)
