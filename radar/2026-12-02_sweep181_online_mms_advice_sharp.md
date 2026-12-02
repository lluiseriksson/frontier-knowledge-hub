# Sweep #181 (2026-12-02): Online Maximin-Share Allocation with MMS Advice (`arXiv:2611.40073`)

- **Paper:** Asnat Berlin, Alon Eden & Yaara Feldman, *"Online Maximin-Share Allocation with MMS Advice"*, `arXiv:2611.40073` (`cs.GT`, 2026).
- **Contribution:** `#174` — [`contributions/2026-12-02_online_mms_advice_sharp/NOTE.md`](../contributions/2026-12-02_online_mms_advice_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-205` · **Lemma ID:** `LEM-2026-12-02-174`
- **Status:** COMPLETED & VERIFIED (`python -W error` `OVERALL: ALL PASS`, SHA-256 `704b15894bce5b0bd486f3202786e5e18ee0e785d922581032161ffae24280df`; Lean 4.36.0 `11/11` theorems, `3/11` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.16s`).

## Key Unconditional Sharpenings Delivered
1. **3-Batch Identical-Valuation Impossibility Shattered (`12/19` for `n >= 38` -> `8/13` for ALL `n >= 4`):** Closes **`7/26 = 26.92%`** of the remaining gap `[4/7, 12/19]` and cuts the agent threshold **`9.5x`** (`38 -> 4`), with an elementary 2-line mod-4 divisibility proof for Case 2(a) (`3*16 = 48 > 44`), exhaustive verification of all `2,618` 4-agent game-tree leaves, and optimality across uniform-batch templates (`M <= 24`).
2. **Exact Partial-Fraction Two-Sided Sandwich for `alpha_t` (Lemma 3.1):** Monotone contraction `g_t(c) = H_t - sum 1/(h*(1+c*h))` tightens Lemma 3.1's interval width **`1.935x–14.38x`** (1-step) and **`3.727x–209.44x`** (2-step) across `t = 2..50`.
3. **Calculus-Optimal `n' = floor(4*k_tilde/(ln k_tilde)^5)` in Theorem 3.6 (`thm:batched-bound`):** Activates **`>190x` earlier** (`<= 350,000` vs `> 68,000,000`), tightens the finite bound **`>= 3.043x`** at `k_tilde = 10^8`, and cuts the leading asymptotic excess constant **`6 -> 5`** (provably optimal for the proof's bound).
4. **Exact `3/5 > 4/7` Barrier (`5a >= 3M`) for 2-Item `B_2` 5-Batch Trees:** Explains algebraically why Lemma 4.8 needs 6 batches to hit `4/7`.
