# Create, Duplicate, or Be Eaten: Random-Walk Learning vs. the Pac-Man Attack (`arXiv:2612.10715`)

- **Cycle:** `#2462` | **Contrib:** `#20967` | **Sweep:** `#23138`
- **Opportunity ID:** `OPP-2026-12-09-22664`
- **Domain:** `Decentralized Random-Walk SGD Staleness & Communication (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_random_walk_staleness_comm.py`](./verify_random_walk_staleness_comm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=350ac89436cdf2524f3261205b5d24a1f7377edcab3719b5cdbf7177099a4809`
- **Lean 4.36.0 Module:** [`lean/RandomWalkStalenessComm.lean`](./lean/RandomWalkStalenessComm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stationary gradient convex hull enclosure, gradient staleness S_u(t) = t - a_u(t) bounds, and linear communication cost duplication scaling.

- Verified 3 exact-Q stationary walk expectation enclosure, batch staleness averaging, and RW-SGD descent gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including stationary_convex_upper, rw_sgd_step_descent, and comm_cost_duplication_double (ALL_ZERO_BAD)
