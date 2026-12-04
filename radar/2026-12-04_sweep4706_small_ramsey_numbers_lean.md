# Sweep #4706 — Small Ramsey Numbers in Lean & Constructive `0-Classical.choice` Kernel Witnesses (`arXiv:2612.04412`, Cycle #332)

- **Date:** 2026-12-04
- **Author & Paper:** Mayank Kejriwal, *Small Ramsey numbers in Lean*, `arXiv:2612.04412` (`math.LO`, `math.CO`)
- **Contribution:** [#4604 — `contributions/2026-12-04_small_ramsey_numbers_lean/NOTE.md`](../contributions/2026-12-04_small_ramsey_numbers_lean/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4731` | **Lemma ID:** `LEM-2026-12-04-333315692`
- **Verification:** **CLEAN PASS** — pure-integer bitmask & DP verifier `OVERALL: ALL PASS` (SHA-256 `8ad788fe03ece9f5021f9fd01c72f95d8570166a83cef000a2c97cc32571360f`) + 20-theorem zero-dep **Mathlib-free** constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Mathlib-Free, `0-Classical.choice` Bitmask `noClique` Soundness & Kernel Witnesses (`thm:sound`, `T1`–`T6`):** Upgraded Kejriwal's `{propext, Classical.choice, Quot.sound}` witness checker to a standalone constructive `0 Classical.choice` inductive soundness proof (`T1_noClique_sound`) and kernel-verified `C_5` (`R(3,3)>=6`), `Z_8(1,4)` (`R(3,4)>=9`), `Z_13(1,5)` (`R(3,5)>=14`), `Paley_17` (`R(4,4)>=18`), and an explicit 17-vertex 40-edge `(3,6)`-graph (`R(3,6)>=18`).
2. **Graver–Yackel `GY_step` DP Ladder Reproduced (`lem:step`, `T15`–`T19`):** Reproduced exact upper bounds `R(3,4)<=9`, `R(3,5)<=14`, `R(3,6)<=19`, `R(3,7)<=24`, `R(3,8)<=30`, `R(3,9)<=37`, `R(3,10)<=45` and `e(3,6,17)>=38` (vs true `40`), plus constructive list-sum `GY_step` induction in Lean (`T17`).
3. **`R(3,6)=18`, `R(3,7)=23` Counting Barrier & `R(7,16)>=633` (`Prop prop:r37`, `Thm thm:r37cond`, `Cor cor:r716`, `T7`–`T14`):** Verified Cariolaro step counts, `a in {0, 2}` counting limit (`40a + 32(23-a) <= 759 - a/2`), `(6,6,4)` link solution -> `828 mod 8 = 4 != 0`, and `R(7,16)>=633`, `R(7,14)>=553`, `R(7,15)>=589`, `649`.
