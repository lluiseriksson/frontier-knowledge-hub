# The conifold gap from the x-y swap: local recursion, the formal quintic, and toric mirrors (`arXiv:2612.09808`)

- **Cycle:** `#2836` | **Contrib:** `#23226` | **Sweep:** `#25737`
- **Opportunity ID:** `OPP-2026-12-10-25642`
- **Domain:** `Algebraic Geometry & Topological Recursion, Conifold Gap & Mirror Curves (math.AG, math-ph)`
- **Python Verifier (`-W error`):** [`verify_conifold_gap_xy_swap.py`](./verify_conifold_gap_xy_swap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=889afafff32021e90e312f726119412b508ef23863d0f6428b5c03b0e931f416`
- **Lean 4.36.0 Module:** [`ConifoldGapXYSwap.lean`](./ConifoldGapXYSwap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Bernoulli conifold gap constants C_g = B_{2g}/(2g*(2g-2)) (C_2=-1/240, C_3=1/1008, C_4=-1/1440, C_5=1/1056), moment-weight selection N | (W - N*chi), graph Euler balance, and double-factorial pairings.

- Verified 3 exact-Q suites covering Akiyama-Tanigawa Bernoulli conifold constants, moment-weight vanishing rule, Euler graph closure, and (2d-1)!! residues
- Formalized 20 Init-only Lean 4.36.0 theorems including moment_vanishing_divisible, euler_chi_positive_torus_1, and odd_double_fact_pos (ALL_ZERO_BAD)
