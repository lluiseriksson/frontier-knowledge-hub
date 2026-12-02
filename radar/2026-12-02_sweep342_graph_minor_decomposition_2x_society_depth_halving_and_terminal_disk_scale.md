# Sweep #342 — Almost-Linear Graph Minor Decomposition: Exact 2x Society Depth Halving (36q-32 -> 18q+17) & Terminal-Disk Scale Reduction (T=m^{k+B-1}) (`arXiv:2612.02453`)

- **Date (UTC):** 2026-12-02T15:22:42Z
- **Original author(s):** MohammadTaghi Hajiaghayi & Mahdi JafariRaviz ([arXiv:2612.02453](https://arxiv.org/abs/2612.02453))
- **Contribution:** `contributions/2026-12-02_graph-minor-decomposition-2x-society-depth-halving-and-terminal-disk-scale` (#324)
- **Verification:** Python `0/0/0` (`983ad03b6d444c27`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `3` `[propext]`-only + `1` axiom-free)
- **Key verified results:**
  - **Exact `2x` Asymptotic Halving of Theorem `thm:r5s-main` & Lemma `lem:promised-cylinder`:** retaining the exact two-lift sum `3d + 14 = 9u + 35` (instead of weakening to `18u + 4`, which threw away `9u - 31 >= 5` for all $u \ge 4$) immediately sharpens `thm:r5s-main` from `36q - 32` to **`18q + 17`** with zero algorithm changes (`q=4: 112->89`, `q=10: 328->197`, `q=100: 3568->1817`).
  - **Elimination of Factor-2 Overhead in Terminal-Disk Scale `T(p, B)`:** under `9(2u-2)+35` at `u = t/32`, every terminal disk ($t \ge m \ge 128$) satisfies `9t/16 + 17 <= (89/128)t < t <= t_0 = m^{k+B-1}` (exact ratio `89/128` at `t=128`), proving `T*(p, B) = m^{k+B-1}` suffices directly and saves `t_0` cycles in every recursive nest size $s_j$ while preserving the exact Section 13.1 margin `4p^2 + (D+1)n + 11 > 0`.
