# Parametrized m-dimensional sectional category and their related invariants (`arXiv:2612.10510`)

- **Cycle:** `#2552` | **Contrib:** `#21442` | **Sweep:** `#23673`
- **Opportunity ID:** `OPP-2026-12-09-23578`
- **Domain:** `Algebraic Topology, Parametrized Sectional Category & Fibrations (math.AT)`
- **Python Verifier (`-W error`):** [`verify_parametrized_sectional_cat.py`](./verify_parametrized_sectional_cat.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9fa64ad7ec779cdd77701d6e7e7d08ba3c735e15027decf9d45ccc1d58d32f08`
- **Lean 4.36.0 Module:** [`lean/ParametrizedSectionalCat.lean`](./lean/ParametrizedSectionalCat.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cohomology nilpotency sandwich cup_B+1 <= sct^B_m <= sct^B_1 <= dim+1, fibrewise homotopy invariance, and wedge Euler characteristic.

- Verified 3 exact-Q sectional category sandwich inequalities, homotopy pullback cover invariance, and fibrewise wedge Euler formula checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sec_cat_homotopy_eq, sec_cat_sandwich, and wedge_euler_comm (ALL_ZERO_BAD)
