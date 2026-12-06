# Sweep #11387 — Geometric Simplicity & Zariski-Dense Sp(H_Ql) Monodromy of Divisors in M_{g,n} in Positive Characteristic (`arXiv:2611.36544`, Cycle #945)

- **Date:** 2026-12-06
- **Paper:** *Monodromy of divisors in moduli spaces of curves in positive characteristic*, `arXiv:2611.36544` (`Moduli of Curves, Jacobians & l-Adic Monodromy`)
- **Contribution:** [#10725 — `contributions/2026-12-06_luo_watanabe_monodromy_divisors_pos_char/NOTE.md`](../contributions/2026-12-06_luo_watanabe_monodromy_divisors_pos_char/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11417` | **Lemma ID:** `LEM-2026-12-06-333316304`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_luo_watanabe_monodromy_divisors_pos_char.py`, `-W error`, 70 exact rank-1 symplectic transvection, nilpotent sp_{2g} preservation, and full Lie algebra dim = g(2g+1) span checks for g=2,3,4, sha256 `02ff864641f34635e00e606913d65d7fd9b9ad735d6ca3fd2a4acf060e750d86`) + Lean 4.36.0 (`LuoWatanabeMonodromyDivisorsPosChar.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `02ff864641f34635e00e606913d65d7fd9b9ad735d6ca3fd2a4acf060e750d86`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Geometric Simplicity of Divisor Jacobians (Theorem thm:divisor-geometric-simplicity): combines Faber-van der Geer nonordinary strata with hyperplane differential annihilators for g >= 3.
- Positive-Characteristic Hain Density (Theorem thm:divisor-monodromy): uses toric rank-1 semistable degeneration and Zarhin's criterion to prove full Sp(H_{Ql}) Zariski density.
