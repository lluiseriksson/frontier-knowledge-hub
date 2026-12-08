# Sweep #18675 — Analytic Kida Formula for Iwasawa Invariants of Even K-Groups (`arXiv:2612.09806`, Cycle #1558)

- **Date:** 2026-12-08
- **Paper:** *An analogue of Kida's formula for even K-groups*, `arXiv:2612.09806` (`Number Theory & Algebraic K-Theory / Iwasawa Theory (math.NT, math.KT)`)
- **Contribution:** [#17408 — `contributions/2026-12-08_kida_formula_even_k_groups/NOTE.md`](../contributions/2026-12-08_kida_formula_even_k_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18705` | **Lemma ID:** `LEM-2026-12-08-333316917`
- **Verification:** **CLEAN PASS** — python -W error verify_kida_formula_even_k_groups.py -> CHECKS=167/167, OVERALL: ALL PASS; lean -DwarningAsError=true KidaFormulaEvenKGroups.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6e3dc3aa72bfef0c3d95b10bbd372e28b463f1fcaaa3f2686d4ef1f21587ebbd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of even K-group Kida formula lambda_m(E) = p*lambda_m(F) + (p-1)*(s(E/F) - delta_m(F)) generalizing p=2 to all odd primes p > 2
Exact verification on cyclic quintic fields E_11, E_101 (lambda_2 = 4, 20 via v_5(q-1) cyclotomic splitting) and nonabelian S_3 fixed-point tower over F=Q(sqrt(6)) at p=3
Exact Clausen-von Staudt Bernoulli valuation verification at s = 1 - m grounding Deligne-Ribet p-adic L-function and Quillen-Lichtenbaum descent
