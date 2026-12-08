# Sweep #19245 — Unimodular Equation Solvability Criterion A_B = Fix(B_p) + Fix(B_q) in Metabelian Groups (`arXiv:2612.10742`, Cycle #1683)

- **Date:** 2026-12-08
- **Paper:** *Classification of metabelian groups via unimodular equations*, `arXiv:2612.10742` (`Combinatorial Group Theory, Metabelian Groups & Module Theory (math.GR)`)
- **Contribution:** [#17854 — `contributions/2026-12-08_metabelian_unimodular_equations/NOTE.md`](../contributions/2026-12-08_metabelian_unimodular_equations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19275` | **Lemma ID:** `LEM-2026-12-08-333317042`
- **Verification:** **CLEAN PASS** — python -W error verify_metabelian_unimodular_equations.py -> CHECKS=28/28, OVERALL: ALL PASS; lean -DwarningAsError=true MetabelianUnimodularEquations.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `91bed777c66a5bf931ae204abc4f91559f9d60bc2c9be480eb8ed9dd61e349b6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational wreath-product metabelian embedding verification iota(a o g) = (iota(a))^g across finite cyclic quotients B = Z/nZ (n=2..6) confirming Lemma ModuleCriterion
Exact Gauss-Jordan verification over Q[C_p x C_q] of Fix(B_p) + Fix(B_q) rank (p+q-1 < pq), Z_p-circulant non-zero-divisor invertibility on p-groups, and explicit F_q[C_2] unimodular annihilators outside Fix(B_2)
Formalized algebraic criterion rank bounds, fixed-submodule closure, and two-prime vs three-prime torsion splits across 20 Lean 4.36.0 theorems
