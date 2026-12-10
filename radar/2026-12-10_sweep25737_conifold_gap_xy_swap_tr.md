# Sweep #25737 — The conifold gap from the x-y swap: local recursion, the formal quintic, and toric mirrors (`arXiv:2612.09808`, Cycle #2836)

- **Date:** 2026-12-10
- **Paper:** *The conifold gap from the x-y swap: local recursion, the formal quintic, and toric mirrors*, `arXiv:2612.09808` (`Algebraic Geometry & Topological Recursion, Conifold Gap & Mirror Curves (math.AG, math-ph)`)
- **Contribution:** [#23226 — `contributions/2026-12-10_conifold_gap_xy_swap_tr/NOTE.md`](../contributions/2026-12-10_conifold_gap_xy_swap_tr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25642` | **Verifier SHA-256:** `889afafff32021e90e312f726119412b508ef23863d0f6428b5c03b0e931f416`
- **Verification:** **CLEAN PASS** — `python -W error verify_conifold_gap_xy_swap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConifoldGapXYSwap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Akiyama-Tanigawa Bernoulli conifold constants, moment-weight vanishing rule, Euler graph closure, and (2d-1)!! residues
- Formalized 20 Init-only Lean 4.36.0 theorems including moment_vanishing_divisible, euler_chi_positive_torus_1, and odd_double_fact_pos (ALL_ZERO_BAD)
