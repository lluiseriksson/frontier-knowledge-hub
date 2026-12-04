# Sweep #4173 — Barrier-Balanced Schemes for Invariant-Domain Stochastic Differential Equations: Constructive Lean 4 Universal invariant-domain preservation proving any non-negative weighted update of two states in `[lo, hi]` (`lo <= x1`, `x1 <= hi`, `lo <= x2`, `x2 <= hi`) stays strictly inside the scaled invariant box (`(w1 + w2) * lo <= w1 * x1 + w2 * x2` and `w1 * x1 + w2 * x2 <= (w1 + w2) * hi`) (`arXiv:2612.01245`)

- **Date (UTC):** 2026-12-04T09:45:30Z
- **Original author(s):** Yongyuan Qiao, Wanrong Cao ([arXiv:2612.01245](https://arxiv.org/abs/2612.01245))
- **Contribution:** `contributions/2026-12-04_sde-inv-domain-bar-lean` (#4073)
- **Verification:** Python `0/0/0` (`2397e9076ade429c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal invariant-domain preservation proving any non-negative weighted update of two states in `[lo, hi]` (`lo <= x1`, `x1 <= hi`, `lo <= x2`, `x2 <= hi`) stays strictly inside the scaled invariant box (`(w1 + w2) * lo <= w1 * x1 + w2 * x2` and `w1 * x1 + w2 * x2 <= (w1 + w2) * hi`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Barrier-Balanced Invariant-Domain SDE Convex-Interval Preservation) (`0/0/0`):** exact arithmetic audit (`2397e9076ade429c`).
