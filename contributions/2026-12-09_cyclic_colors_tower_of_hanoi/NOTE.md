# Cyclic-Colors Tower of Hanoi (`arXiv:2612.09902`)

- **Cycle:** `#2783` | **Contrib:** `#22803` | **Sweep:** `#25239`
- **Opportunity ID:** `OPP-2026-12-09-25144`
- **Domain:** `Combinatorics & Graph Algorithms, Cyclic-Colors Tower of Hanoi (math.CO)`
- **Python Verifier (`-W error`):** [`verify_cyclic_hanoi.py`](./verify_cyclic_hanoi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=88c4384c93c11670c922d977fa12a314acae121b2a519f7ae04a1e8733ebf8bc`
- **Lean 4.36.0 Module:** [`lean/CyclicColorsHanoi.lean`](./lean/CyclicColorsHanoi.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coupled cyclic Hanoi recurrences (x_n=[0,2,4,12,32,88]), exact 3^n BFS shortest paths ([1,5,15] / [2,7,21]), and 2^{floor((n+1)/2)} divisibility.

- Verified 3 exact combinatorial suites covering coupled recurrences x_{n+1}=2(x_n+x_{n-1}) & D_n, exhaustive 3^n state-space BFS distances [1,5,15], and 2-adic divisibility
- Formalized 20 Init-only Lean 4.36.0 theorems including cyclicD_from_rec_0N2, cyclicD_plus_half_eq_xnp1_sub1, and hanoiStdStep_strictMono (ALL_ZERO_BAD)
