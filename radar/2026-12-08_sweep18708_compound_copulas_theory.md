# Sweep #18708 — Mean-Uniform-Margin Linking Functions & Reflected Compound Copula Duality (`arXiv:2612.09772`, Cycle #1591)

- **Date:** 2026-12-08
- **Paper:** *Compound copulas: A unifying theory for major dependence model constructions*, `arXiv:2612.09772` (`Multivariate Dependence, Copula Theory & Probability (math.ST, math.PR)`)
- **Contribution:** [#17441 — `contributions/2026-12-08_compound_copulas_theory/NOTE.md`](../contributions/2026-12-08_compound_copulas_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18738` | **Lemma ID:** `LEM-2026-12-08-333316950`
- **Verification:** **CLEAN PASS** — python -W error verify_compound_copulas_theory.py -> CHECKS=321/321, OVERALL: ALL PASS; lean -DwarningAsError=true CompoundCopulasTheory.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6803046b41d2884a9bd0bd1b7fb5550e7981b69be5d4cc9638d22b02ec187243`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q verification of non-square discrete-latent Compound Copulas (d=2, d''=3) satisfying linking monotonicity, boundary laws, and exact Mean Uniform Margin E[H_j(u,U'')] = u
Exhaustive 8x8 grid verification of 2-increasing copula volume nonnegativity (total mass 1), uniform marginals, and Frechet-Hoeffding bounds W(u) <= C^C(u) <= M(u)
Exact verification of Proposition prop:CC:reflect across all 81 rational grid pairs proving survival copula C^C_hat agrees identically with reflected linking formula C'' o C'_hat
