# Sweep #13877 — Santiago (arXiv:2502.11839): Plus Construction for Subrings of the Rationals (`arXiv:2502.11839`, Cycle #1210)

- **Date:** 2026-12-06
- **Paper:** *The plus construction with respect to subrings of the rationals*, `arXiv:2502.11839` (`math.AT`)
- **Contribution:** [#12964 — `contributions/2026-12-06_santiago_plus_construction_subrings_rationals/NOTE.md`](../contributions/2026-12-06_santiago_plus_construction_subrings_rationals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13907` | **Lemma ID:** `LEM-2026-12-06-333316569`
- **Verification:** **CLEAN PASS** — verify_santiago_plus_construction_subrings_rationals.py PASS 2214/2214 + SantiagoPlusSubringsRationals.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `e437047248b9da51db1c125e5a3185c93a54f467922f362cc608c15752d76e12`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked Z[J^{-1}] prime-inversion annihilation and surviving torsion partition across all subsets of {2,3,5,7,11} and orders 1..69.
Verified maximal perfect radical S_Gamma(S_5) = A_5 (order 60, quotient C_2) vs 3-step derived series termination on solvable S_4 (order 24 -> 12 -> 4 -> 1).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving J-prime invertibility closure, quotient order divisibility, and acyclicity Euler/torsion identities.
