# Sweep #28306 — Extremal problems for feasible and weakly feasible parameters in graphs of large minimum degree (`arXiv:2612.08851`, Cycle #3180)

- **Date:** 2026-12-10
- **Paper:** *Extremal problems for feasible and weakly feasible parameters in graphs of large minimum degree*, `arXiv:2612.08851` (`Combinatorics (math.CO)`)
- **Contribution:** [#25435 — `contributions/2026-12-10_feasible_circumference_graphs/NOTE.md`](../contributions/2026-12-10_feasible_circumference_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28211` | **Verifier SHA-256:** `da6e14fda9cb5080de24de4585c87fce456cc928be8d89fcc825a184a4ec0a6e`
- **Verification:** **CLEAN PASS** — `python -W error verify_feasible_circumference_graphs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FeasibleCircumferenceGraphs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact graph-extremal suites confirming W_{n,l,s} edges <= c*(n-1)/2 across s in {d, floor(c/2)}, positive R_s(n, x), and e(W_{10,7,3}) = 24 > 20
- Formalized 20 Init-only Lean 4.36.0 theorems including w_n_k_s_vertex_partition, erdos_gallai_cleared, and isolated_block_nonneg (ALL_ZERO_BAD)
