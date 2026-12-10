# Coarse complexity hides long-lived memory in confined non-commutative random walks (`arXiv:2612.09719`)

- **Cycle:** `#2842` | **Contrib:** `#23232` | **Sweep:** `#25743`
- **Opportunity ID:** `OPP-2026-12-10-25648`
- **Domain:** `Statistical Mechanics & Agent Memory Dynamics, Non-Commutative Random Walks (cs.LG, cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_coarse_memory_walks.py`](./verify_coarse_memory_walks.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=32dde33b1ae2e93b9bafad306cd6edb46d7d5f57d9e3ef23e709d7ae1a1204c7`
- **Lean 4.36.0 Module:** [`CoarseMemoryRandomWalks.lean`](./CoarseMemoryRandomWalks.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exponential tree level multiplicities N_l, detailed-balance flux invariance, exact Cheeger bottleneck B_M=126 & spectral gap product g_full*t_rel <= 4, and Markov lumping Pythagoras.

- Verified 3 exact-Q suites covering tree level sizes, detailed balance under outward bias r=2 (B_M=126), orthogonal lumping error, and coarse gap speedup 63/4
- Formalized 20 Init-only Lean 4.36.0 theorems including cheeger_relaxation_product_bound, coarse_hides_full_gap, and pythag_error_ge_left (ALL_ZERO_BAD)
