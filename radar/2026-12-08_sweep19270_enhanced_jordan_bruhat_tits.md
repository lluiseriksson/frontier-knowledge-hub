# Sweep #19270 — Bruhat-Tits Component Group Extensions, Clifford Spinors & Depth-Zero Hecke Algebras (`arXiv:2612.10639`, Cycle #1708)

- **Date:** 2026-12-08
- **Paper:** *Enhanced Jordan Decomposition for Bruhat-Tits Quotients and Affine Hecke Algebras at Depth Zero*, `arXiv:2612.10639` (`p-adic Reductive Groups, Bruhat-Tits Theory & Hecke Algebras (math.RT, math.NT)`)
- **Contribution:** [#17879 — `contributions/2026-12-08_enhanced_jordan_bruhat_tits/NOTE.md`](../contributions/2026-12-08_enhanced_jordan_bruhat_tits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19300` | **Lemma ID:** `LEM-2026-12-08-333317067`
- **Verification:** **CLEAN PASS** — python -W error verify_enhanced_jordan_bruhat_tits.py -> CHECKS=37/37, OVERALL: ALL PASS; lean -DwarningAsError=true EnhancedJordanBruhatTits.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `72a37559803fc8ff07d2e915b189a54129577f844c4ca20227ae899f795695d1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational matrix verification of depth-zero Iwahori-Hecke quadratic relation (T_s - q)(T_s + 1) = 0, explicit inverse T_s^{-1} = q^{-1} T_s - (1 - q^{-1}), S_3/S_4 braid relations, and type-A_{n-1} basis counts n!
Exact verification in char p >= 5 (p=5,7,11) of Bruhat-Tits parahoric quotient G_x/G_x^+ component extensions 1 -> Z^ -> Omega~ -> Omega -> 1, SL_2/PSL_2 order ratios, and Clifford projective stabilizer multiplicities
Formalized Hecke quadratic polynomial factorizations, inverse check relations, char p >= 5 prime exclusions, and Weyl/Clifford orbit arithmetic across 20 Lean 4.36.0 theorems
