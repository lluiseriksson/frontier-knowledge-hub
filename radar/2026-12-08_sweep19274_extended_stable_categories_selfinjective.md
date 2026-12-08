# Sweep #19274 — Classification of Indecomposable-Finite m-Extended Module Categories via R_{n,m} (`arXiv:2612.10601`, Cycle #1712)

- **Date:** 2026-12-08
- **Paper:** *Extended stable categories: an application to indecomposable-finiteness of extended module categories of selfinjective algebras*, `arXiv:2612.10601` (`Representation Theory of Algebras & Triangulated Categories (math.RT, math.CT)`)
- **Contribution:** [#17883 — `contributions/2026-12-08_extended_stable_categories_selfinjective/NOTE.md`](../contributions/2026-12-08_extended_stable_categories_selfinjective/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19304` | **Lemma ID:** `LEM-2026-12-08-333317071`
- **Verification:** **CLEAN PASS** — python -W error verify_extended_stable_categories_selfinjective.py -> CHECKS=45/45, OVERALL: ALL PASS; lean -DwarningAsError=true ExtendedStableCategoriesSelfinjective.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `9954c1ad367d08c81596c54000db0e06922eed4d075e005737df2421e34b4594`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact unimodular Cartan & symmetrized Euler form verification for R_{n,m} = k A_n (x) k A_m: positive definiteness (determinants 3,4,3,1) for A_2, D_4, E_6, E_8 and zero-determinant radical vectors for R_{2,5} and R_{3,3}
Verified full classification table for D^{[-m+1,0]}(mod Lambda): A_1..A_4 (m=2), A_1..A_2 (m=3,4), A_1 (m >= 5), plus upper triangular matrix U_m(End(T)) ring laws and char-2 nonstandard mesh identity
Formalized complete indecomposable-finiteness Boolean classification, upper-triangular step m(m+1)/2, char-2 nonstandard cyclic cancellation, and quiver vertex counts across 20 Lean 4.36.0 theorems
