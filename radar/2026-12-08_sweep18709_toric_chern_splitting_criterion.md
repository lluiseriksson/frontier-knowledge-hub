# Sweep #18709 — Harder-Narasimhan Bogomolov c_2 Splitting Criterion on Toric Varieties (`arXiv:2612.09758`, Cycle #1592)

- **Date:** 2026-12-08
- **Paper:** *A second Chern class splitting criterion for vector bundles on toric varieties*, `arXiv:2612.09758` (`Algebraic Geometry, Toric Varieties & Vector Bundles (math.AG)`)
- **Contribution:** [#17442 — `contributions/2026-12-08_toric_chern_splitting_criterion/NOTE.md`](../contributions/2026-12-08_toric_chern_splitting_criterion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18739` | **Lemma ID:** `LEM-2026-12-08-333316951`
- **Verification:** **CLEAN PASS** — python -W error verify_toric_chern_splitting_criterion.py -> CHECKS=52/52, OVERALL: ALL PASS; lean -DwarningAsError=true ToricChernSplittingCriterion.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `2ad754cf074322d987bd42aeed1aea0ad2fce9a796d5c89f9768b0c881912291`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Z[h1,h2]/(h1^2,h2^2) Chow-ring Whitney verification on P^1 x P^1 proving E = O(1,0) (+) O(0,1) and nef model F = O(1,1) (+) O share c1=(1,1) while c2(E)=1 > 0=c2(F)
Exact verification of Theorem thm:main-theorem decomposition 2*(c2(E) - c2(F)) = sum Delta(Q_j)/q_j + sum (a_i^2 - b_i^2) forcing E ~= F iff equality holds in CH^2(X)
Exact rank 1..5 Bogomolov discriminant nonnegativity 2*q*c2 - (q-1)*c1^2 >= 0 and rank 2..4 nef-ordering dominance checks on smooth toric surfaces
