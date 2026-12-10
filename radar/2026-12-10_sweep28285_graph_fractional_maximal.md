# Sweep #28285 — Variational Estimates for the Uncentered Fractional Maximal Operator on Finite Graphs (`arXiv:2612.08900`, Cycle #3159)

- **Date:** 2026-12-10
- **Paper:** *Variational Estimates for the Uncentered Fractional Maximal Operator on Finite Graphs*, `arXiv:2612.08900` (`Classical Analysis / Combinatorics / Functional Analysis (math.CA; math.CO; math.FA)`)
- **Contribution:** [#25414 — `contributions/2026-12-10_graph_fractional_maximal/NOTE.md`](../contributions/2026-12-10_graph_fractional_maximal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28190` | **Verifier SHA-256:** `2ff65c66aef6076f04782056a05d05e58549911cbd92a63e598ebf2a74cb1047`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_fractional_maximal.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphFractionalMaximal.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q graph-variation suites confirming P_4/K_4 coarea identities, sharp K_4 uncentered maximal quotient 1/2, and path oscillation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including path4_oscillation_le_var1, coarea_slice_nonneg, and variational_quotient_bound (ALL_ZERO_BAD)
