# Extremal problems for feasible and weakly feasible parameters in graphs of large minimum degree (`arXiv:2612.08851`)

- **Cycle:** `#3180` | **Contrib:** `#25435` | **Sweep:** `#28306`
- **Opportunity ID:** `OPP-2026-12-10-28211`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_feasible_circumference_graphs.py`](./verify_feasible_circumference_graphs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=da6e14fda9cb5080de24de4585c87fce456cc928be8d89fcc825a184a4ec0a6e`
- **Lean 4.36.0 Module:** [`FeasibleCircumferenceGraphs.lean`](./FeasibleCircumferenceGraphs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies split-extremal graph W_{n,l,s} vertex partition & Erdos-Gallai circumference edge bound thm1/eq1/eq6, A_alpha spectral polynomial R_s(n, x) eq5, and extremal comparison thm2/thm3.

- Verified 3 exact graph-extremal suites confirming W_{n,l,s} edges <= c*(n-1)/2 across s in {d, floor(c/2)}, positive R_s(n, x), and e(W_{10,7,3}) = 24 > 20
- Formalized 20 Init-only Lean 4.36.0 theorems including w_n_k_s_vertex_partition, erdos_gallai_cleared, and isolated_block_nonneg (ALL_ZERO_BAD)
