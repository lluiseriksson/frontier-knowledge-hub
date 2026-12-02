# Sweep #185 (2026-12-02): Fractional-Ratio Odd-$m$ Construction for Randomized Online Scheduling (`arXiv:2611.38209`, Extending Sweep #183)

- **Paper:** Jianan Lin, *"An Improved Lower Bound for Randomized Online Scheduling"*, `arXiv:2611.38209` (`cs.DS`, 2026) — extending Sweep #183 (`b93e287`).
- **Contribution:** `#176` — [`contributions/2026-12-02_randomized_scheduling_lb_sharp/NOTE.md`](../contributions/2026-12-02_randomized_scheduling_lb_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-209` · **Lemma ID:** `LEM-2026-12-02-176`
- **Status:** COMPLETED & VERIFIED (`python -W error` `OVERALL: ALL PASS`, SHA-256 `26ee2f21076cd60b8294ebd93626f176e968f37a5f76793ea84b34ba223007c5`; Lean 4.36.0 `10/10` theorems, `2/10` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.78s`).

## Key New Results Extending Sweep #183
1. **New Fractional-Ratio Odd-$m$ Two-Batch Construction (`W_r = (m/h)u_r`, `k_r = h+r`, `u_r = m/(h+1-r)`):** Eliminates the wasted `u_r` of offline capacity on odd $m = 2h + 1$, proves the sharp disjoint-block load inequality `ell_r + ell_{h+r} <= u_r` (`odd_load_pair_le_u`) and full 5-case makespan bound `C_0 + C_1 >= (2 + m/h)u_r + ell_r + ell_{h+r}` (`odd_two_batch_makespan_sum`), strictly dominating Lin/Sweep #183 on all `49/49` odd `m in [5, 101]`.
2. **Halves the Odd-$m$ Threshold Against `sigma_m` (`31 -> 15`, Universal `30 -> 14`):** Closes the odd-`m` gap `{15, 17, 19, 21, 23, 25, 27, 29}` where Lin's integer-ratio `2u_r` construction failed.
3. **Cuts the Universal Threshold to Break `e/(e-1)` (`364 -> 338`, Odd `365 -> 339`):** Exact-`Q` verification across `[339, 599]` + signed-cancellation analytic tail (`0.7348/m` for `m >= 600`; `0.5845/m` for `m >= 500,000`).
