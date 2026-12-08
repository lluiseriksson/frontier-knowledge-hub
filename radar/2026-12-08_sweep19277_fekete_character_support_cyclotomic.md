# Sweep #19277 — Fekete Polynomial Cyclotomic Divisibility & Mod-63 Non-Equidistribution (`arXiv:2612.10414`, Cycle #1715)

- **Date:** 2026-12-08
- **Paper:** *Character supports of Fekete vectors and criteria for cyclotomic divisibility in Fekete polynomials*, `arXiv:2612.10414` (`Algebraic Number Theory, Cyclotomic Polynomials & Galois Modules (math.NT)`)
- **Contribution:** [#17886 — `contributions/2026-12-08_fekete_character_support_cyclotomic/NOTE.md`](../contributions/2026-12-08_fekete_character_support_cyclotomic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19307` | **Lemma ID:** `LEM-2026-12-08-333317074`
- **Verification:** **CLEAN PASS** — python -W error verify_fekete_character_support_cyclotomic.py -> CHECKS=86/86, OVERALL: ALL PASS; lean -DwarningAsError=true FeketeCharacterSupportCyclotomic.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `9a4a6fa4fa75570bfd966e91049aae39ba2c0a483c6c32614340024fa261f56c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Mobius divisor-sum verification of Example 6.1 certificate n = 3*37*67*151 = 1,122,987: 18 admissible classes mod 63 have count 16972 and 24 have 16971, confirming Phi_63 | F_n while Phi_21 nmid F_n
Exact integer-polynomial divisibility verification of F_6(x) = x * Phi_8(x), F_35(x) divisibility criterion gcd(p+q, pq+1), and the 4 order-3 subgroups partitioning U_63[3]
Formalized mod-63 non-equidistribution totient preservation, subgroup L_0..L_3 order-3 closure, admissible sum identity, and F_6 factorization across 20 Lean 4.36.0 theorems
