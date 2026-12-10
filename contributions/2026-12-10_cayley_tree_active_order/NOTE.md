# An Intrinsically Active Ordered Phase on a Tree (`arXiv:2612.15477`)

- **Cycle:** `#3369` | **Contrib:** `#26304` | **Sweep:** `#29385`
- **Opportunity ID:** `OPP-2026-12-10-29290`
- **Domain:** `Statistical Mechanics (cond-mat.stat-mech); Disordered Systems and Neural Networks (cond-mat.dis-nn); Cellular Automata and Lattice Gases (nlin.CG)`
- **Python Verifier (`-W error`):** [`verify_cayley_tree_active_order.py`](./verify_cayley_tree_active_order.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a5c00a2a9faeab0d15d96b5cb0bcd2eeb25ddd9bfbf1ea7af7f4548b48360cb9`
- **Lean 4.36.0 Module:** [`CayleyTreeActiveOrder.lean`](./CayleyTreeActiveOrder.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Cayley tree site cardinality identity N_s = 1 + (K+1)*(K^{N_g-1} - 1)/(K - 1) = 22 at K=2, N_g=4, nonreciprocal local field erosion h_i = k_br - r_wt > 0 in regime 1 < R < K (eq:local_field), and timescale hierarchy R^k < K^k.

- Verified 3 exact-Q nonequilibrium statistical-mechanics suites confirming Cayley tree cardinality conservation, nonreciprocal error erosion, and hierarchical timescale scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including parent_error_eroded_when_r_lt_k, stretched_exponent_power_monotone, and aligned_field_magnitude (ALL_ZERO_BAD)
