# Sweep #18204 — Positive Bases of the Symmetric Group Algebra (`arXiv:2612.09181`, Cycle #1532)

- **Date:** 2026-12-08
- **Paper:** *Positive bases of the symmetric group algebra*, `arXiv:2612.09181` (`Combinatorics & Representation Theory / Kazhdan-Lusztig Bases (math.CO, math.RT)`)
- **Contribution:** [#17032 — `contributions/2026-12-08_symmetric_group_positive_bases/NOTE.md`](../contributions/2026-12-08_symmetric_group_positive_bases/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18234` | **Lemma ID:** `LEM-2026-12-08-333316891`
- **Verification:** **CLEAN PASS** — python -W error verify_symmetric_group_positive_bases.py -> CHECKS=55/55, OVERALL: ALL PASS; lean -DwarningAsError=true SymmetricGroupPositiveBases.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6bb9a0b966cf800cac78d0ab1075b23ed9005916eda344b81d9077f928ddd2d3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Complete Q[S_3] verification of generator matrices b_s = 1 + s, fixed subspaces of dim n!/2, and bipartite KL W-graph parity
Exact Q[S_4] reproduction of B_{3412}(1+s_1) negativity (-B_{3124}) and exact cancellation via C_{3412} = B_{3412} + B_{1324}
Classification bounds for the S_8 9-dimensional positive-basis cube linking KL and 2-canonical bases across 38 varying elements
