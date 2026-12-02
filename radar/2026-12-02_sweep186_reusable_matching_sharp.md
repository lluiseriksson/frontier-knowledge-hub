# Sweep #186 (2026-12-02): Online Matching with Unit-Capacity Reusable Resources (`arXiv:2611.40846`)

- **Paper:** Yilin Cheng, *"Achieving $1-1/e$ in Online Matching with Unit-Capacity Reusable Resources"*, `arXiv:2611.40846` (`cs.DS`, 2026).
- **Contribution:** `#177` — [`contributions/2026-12-02_reusable_matching_sharp/NOTE.md`](../contributions/2026-12-02_reusable_matching_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-210` · **Lemma ID:** `LEM-2026-12-02-177`
- **Status:** COMPLETED & VERIFIED (`python -W error` `OVERALL: ALL PASS`, SHA-256 `3160c6075ad5ae76a3df2ae27006c63cc7c939100041d569c13cd0bc45a13fc6`; Lean 4.36.0 `11/11` theorems, `1/11` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.77s` — **607/607 unbroken zero-`Classical.choice` streak!**).

## Key Unconditional Sharpenings Delivered
1. **General-Weight Strict Gain Boosted `31.58x` (Thm 2) & `43.84x` (Lem 6):** Full-Poisson early-use cancellation + exact baseline-deficit cancellation (`S(b)/(-ln(1-b)) <= c + alpha`) lifts `2^(-21)/H^2` to `>= 15/(10^6 H^2) > 1/(66,397 H^2)` and Lemma 6 to `>= 209/(10^7 (1+kappa)^2)`.
2. **Unweighted OBMRR Strict Gain Boosted `879.37x` (Thm 2) & `1,444.95x` (Lem 6):** Decoupling `D = e` and `C_cred = e(H+1)` from `ell` (`ell = 1/50`) lifts `2^(-21)/d^2` to `>= 419/(10^6 d^2) > 1/(2,385 d^2)` (`+9.78` bits) and Lemma 6 to `>= 635/(10^6 (1+kappa)^2)` (`+10.50` bits)!
3. **Exact Discrete Harmonic Upper Bound `U(d)` (`d >= 2`):** Matches Thm 3 at `d=2` (`U(2) = 3/4` vs `0.948`), gives `U(3) = 13/18`, `U(4) = 17/24`, `U(5) = 103/150`, cutting excess over `1-1/e` by `2.05x–2.68x` (`2.0x` asymptotically).
4. **Sharp Finite-Grid Convergence Sandwich:** `1/(2e(m+1)+e) < (1-1/e) - (1-(m/(m+1))^m) < 1/(2em)` certified for `m = 1..100`.
