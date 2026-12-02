# Sweep #336 — Dimension-Free l_2^2-Sampling Eigenvalue Estimation: 2x Row-Sum Double-Counting Elimination & 5.517x Outer-Eigenvalue Sharpening (160L -> 29L / 51L) (`arXiv:2612.02178`)

- **Date (UTC):** 2026-12-02T14:41:24Z
- **Original author(s):** Nicolas Menand, Erik Waingarten & David P. Woodruff ([arXiv:2612.02178](https://arxiv.org/abs/2612.02178))
- **Contribution:** `contributions/2026-12-02_eigenvalue-sampling-outer-bound-5p5x-sharpening-160L-to-29L` (#317)
- **Verification:** Python `0/0/0` (`0c34193535f567c1`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Elimination of $2\times$ Row-Sum Double-Counting (`upper.tex` line 60):** proves universally in Lean 4 (`two_sided_geom_sum_no_double_count`: $(u-1)+(v-1) \le uv - 1$) and certifies in exact $\mathbb{Q}(\sqrt{2})$ (`91` row checks) that $\max_{k\ge 2} \sum_{i\ne k} 2L\sqrt{2}^{|k-i|} < 2(\sqrt{2}+1)\sqrt{\lambda_1 L} < 4.83\sqrt{\lambda_1 L}$ (cutting $10\sqrt{\lambda_1 L}$ by more than half).
  - **Exact $5.517\times$ Sharpening of Lemmas `lem:outer-top-ub` & `lem:outer-ub` (`160 L -> 29 L`):** splitting at exact integer square $\lambda_1 \ge 289 L = 17^2 L$ (replacing $1600 L$) with Pell convergent $\sqrt{2} < 17/12$ ($288 < 289$) and shifted quadratic $22 t^2 - 522 t + 2916 = 22(t-17)^2 + 226(t-17) + 400 \ge 400 > 0$ (Lean 4 `shifted_quadratic_t17_pos`) sharpens the upper bound from `160 L` down to **`29 L`**.
  - **Immediate $3.137\times$ Sharpening of Lemma `lem:outer-A'` (`160 L -> 51 L`):** shifts the bottleneck completely to `[SW25]`'s `51 L` lower bound, cutting the outer-eigenvalue sample constant by $> 9.84\times$.
