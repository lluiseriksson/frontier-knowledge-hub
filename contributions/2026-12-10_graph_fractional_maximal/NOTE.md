# Variational Estimates for the Uncentered Fractional Maximal Operator on Finite Graphs (`arXiv:2612.08900`)

- **Cycle:** `#3159` | **Contrib:** `#25414` | **Sweep:** `#28285`
- **Opportunity ID:** `OPP-2026-12-10-28190`
- **Domain:** `Classical Analysis / Combinatorics / Functional Analysis (math.CA; math.CO; math.FA)`
- **Python Verifier (`-W error`):** [`verify_graph_fractional_maximal.py`](./verify_graph_fractional_maximal.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2ff65c66aef6076f04782056a05d05e58549911cbd92a63e598ebf2a74cb1047`
- **Lean 4.36.0 Module:** [`GraphFractionalMaximal.lean`](./GraphFractionalMaximal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete graph coarea identity Var_1(h) = sum dt*|d{h > t}| lem 2-2, sharp K_4 fractional maximal ratio 1 - 4^{-1/2} = 1/2 equ 1-1, and diameter-weighted oscillation bound osc <= diam * Var_inf lem 2-1.

- Verified 3 exact-Q graph-variation suites confirming P_4/K_4 coarea identities, sharp K_4 uncentered maximal quotient 1/2, and path oscillation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including path4_oscillation_le_var1, coarea_slice_nonneg, and variational_quotient_bound (ALL_ZERO_BAD)
