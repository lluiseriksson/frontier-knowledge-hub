# Sweep #14822 — Length Sets over C_3^3 (`arXiv:2611.21699`, Cycle #1265)

- **Date:** 2026-12-07
- **Paper:** *The system of length sets of transfer Krull monoids over C_3 (+) C_3 (+) C_3*, `arXiv:2611.21699` (`math.NT`)
- **Contribution:** [#13859 — `contributions/2026-12-07_geroldinger_hackl_zhong_c3_cube_length_sets/NOTE.md`](../contributions/2026-12-07_geroldinger_hackl_zhong_c3_cube_length_sets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14852` | **Lemma ID:** `LEM-2026-12-07-333316624`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`27/27` exact DP length-set & disjointness checks over B(C_3^3), SHA-256 `4a1af9fe...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `4a1af9fe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact multiset-DP factorization length sets in B(C_3^3) hitting L_1 ({1}), L_2 ({2,3}), L_3 ({2,4}), and L_4 (U7*(-U7) = {2,3,4,5,7}), all obeying Delta subset {1,2} and elasticity <= 7/2.
Confirmed pairwise disjointness of the five structural Theorem 1.1 families L_1..L_5 for all min(L) <= 12.
Formalized 20 zero-axiom Lean 4.36.0 theorems for D(C_3^r) = 2r+1 step induction, zsf6, atomU7 zero-sum, and pair inversion in C_3^3.
