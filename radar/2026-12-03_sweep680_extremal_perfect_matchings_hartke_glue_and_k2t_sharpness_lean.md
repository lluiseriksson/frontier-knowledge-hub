# Sweep #680 — Extremal Graphs with a Given Number of Perfect Matchings (Hartke-Stolee-West-Yancey Conjecture): Constructive Lean 4 Exact Block-Glue Bijection, Strict Monotonicity of L & All-t K_{2t} Sharpness (`arXiv:2612.03436`)

- **Date (UTC):** 2026-12-03T05:43:57Z
- **Original author(s):** Fuliang Lu & Zixuan Yang ([arXiv:2612.03436](https://arxiv.org/abs/2612.03436))
- **Contribution:** `contributions/2026-12-03_extremal-perfect-matchings-hartke-glue-and-k2t-sharpness-lean` (#662)
- **Verification:** Python `0/0/0` (`2b145dd08f414f52`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Block-Glue Bijection, Strict Monotonicity of `L` & All-`t` `K_{2t}` Sharpness (Lean 4 `3/3`, `0 Classical.choice`):** proves `C(t+1,1) = C(t,2t)+1`, `L(t+1,1) = L(t,2t) + (2t-1)!!`, and `e(K_{2t}) - t^2 = C(t,1)` for all `t >= 1`.
  - **Bitmask Perfect-Matching & 110-Index Audit (`0/0/0`):** checks `C = 0..109`, `K_{2t}` (`t=1..15`), and 20 explicit graphs including sharp `K_{3,3} + K_3` (`c=3, Phi=6=L(3)`).
