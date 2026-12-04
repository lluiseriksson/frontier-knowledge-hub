# Sweep #4137 — NOVATE: Closed-Loop Rate--Distortion Optimization for Training-Free Video Token Compression: Constructive Lean 4 Universal rate-distortion Pareto dominance proving any compressed video token schedule with lower distortion (`d1 <= d2`) and strictly lower token rate (`r1 < r2`) at positive Lagrange multiplier (`1 <= lam`) strictly beats baseline RD cost (`d1 + lam * r1 < d2 + lam * r2`) (`arXiv:2612.01353`)

- **Date (UTC):** 2026-12-04T09:45:21Z
- **Original author(s):** Haoyu Tong, Xintong Lu, Xiangpeng Li, Deqiang Ouyang, Ying Xu ([arXiv:2612.01353](https://arxiv.org/abs/2612.01353))
- **Contribution:** `contributions/2026-12-04_novate-rd-vid-tok-lean` (#4037)
- **Verification:** Python `0/0/0` (`00fa2a0cb69f710c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rate-distortion Pareto dominance proving any compressed video token schedule with lower distortion (`d1 <= d2`) and strictly lower token rate (`r1 < r2`) at positive Lagrange multiplier (`1 <= lam`) strictly beats baseline RD cost (`d1 + lam * r1 < d2 + lam * r2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NOVATE Closed-Loop Rate-Distortion Lagrangian Pareto Dominance) (`0/0/0`):** exact arithmetic audit (`00fa2a0cb69f710c`).
