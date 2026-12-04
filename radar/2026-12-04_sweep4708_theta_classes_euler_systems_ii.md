# Sweep #4708 — Theta Classes on Modular Curves & Euler Systems II: Rank-Zero `p`-adic Gross-Zagier (`arXiv:2612.04472`, Cycle #334)

- **Date:** 2026-12-04
- **Authors & Paper:** Ashay Burungale & Marco Sangiovanni Vincentelli, *Theta classes on modular curves and Euler systems II: A rank-zero p-adic Gross-Zagier formula and applications*, `arXiv:2612.04472` (`math.NT`)
- **Contribution:** [#4606 — `contributions/2026-12-04_theta_classes_euler_systems_ii/NOTE.md`](../contributions/2026-12-04_theta_classes_euler_systems_ii/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4733` | **Lemma ID:** `LEM-2026-12-04-333315694`
- **Verification:** **CLEAN PASS** — pure-integer Gaussian & critical-ERL verifier `OVERALL: ALL PASS` (SHA-256 `24054352058b578271f9cd3daef27ca25835091280aa91e37465868eb27442fa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Split-Prime `U_p`-Ordinarity in `Z[i]` (`p = 5 = (2+i)(2-i)`, `T1`–`T5`, `T19`):** Verified exact partial theta `q`-expansion `{c}theta_{n p^r}` through `q^{400}` across multiple conductor ideals and `r in {1, 2}`, confirming `U_5({c}theta_{n p^r}) == {c pbar}theta_{n p^r}`, plus Gaussian norm multiplicativity (`T2`) and conjugation (`T19`) in Lean 4.
2. **Rankin–Selberg Weight & Critical-Strip Duality (`Thm thmIntroCriticalERL`, `Cor corCriticalNonVanishing`, `T6`–`T14`, `T17`–`T18`):** Verified weight balance `(k-1-j) + (j+1) = k`, functional reflection `s -> k - j - s` exchanging `s = k-1-j` and `s = 1`, Jacquet–Shalika boundary `j <= k - 3`, and mixed-moment twist weights.
3. **Kato Siegel-Unit Zero-Sum Cancellation (`Rmk rmqKatoVariant(v)`, `T15`–`T16`):** Proved symbolically for arbitrary weight lists `(b_x, f_x)` with `sum b_x = 0` that `- sum b_x (D^2 f_x - C) = - D^2 sum b_x f_x`, alongside `det([1+Mp^s, p^s; Mp^s, 1]) == 1 (mod M p^s)` (`T13`).
