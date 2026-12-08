# Sweep #18717 — Baggy Elimination Tree Rank & Monotone Bounded-Width ABP Complexity Gaps (`arXiv:2612.09744`, Cycle #1600)

- **Date:** 2026-12-08
- **Paper:** *Monotone Bounded-Width Algebraic Branching Program Complexity of Coloured Graph Isomorphism Polynomials*, `arXiv:2612.09744` (`Algebraic Complexity Theory & Graph Polynomials (cs.CC, math.CO)`)
- **Contribution:** [#17450 — `contributions/2026-12-08_abp_coliso_bounded_width/NOTE.md`](../contributions/2026-12-08_abp_coliso_bounded_width/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18747` | **Lemma ID:** `LEM-2026-12-08-333316959`
- **Verification:** **CLEAN PASS** — python -W error verify_abp_coliso_bounded_width.py -> CHECKS=62/62, OVERALL: ALL PASS; lean -DwarningAsError=true AbpColisoBoundedWidth.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `32d751e3ff776a59f105624368509df1e2f13c2f04626536fb6c38cc51a1b9ef`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive graph-monomial n^h distinction and connected proper edge-subset boundary partial(F) != empty checks across P3, C4, K3, and K1,3
Exact recursive baggy elimination tree (BET) rank evaluation rho(a) in {2, 3, r1+1, max(r1+1, r3+2)} proving 3-child equal-rank jump (r -> r+2) vs dominated ternary invariance (r1+1)
Exact product-depth vs width-2*Delta+1/2*Delta+2 and consecutive width-w/(w+1) blowup exponent gaps n^{r*(Delta+1)} vs n^{Delta+1}
