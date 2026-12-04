# Sweep #5367 — Gaussian Mixture Models on SE(2): A Method for Sparsifying Position-Orientation Data: Constructive Lean 4 Universal GMM-Merge Probability-Mass Conservation proving merging two SE(2) Gaussian components of weights `w1`, `w2` into a single component `w1 + w2` alongside remaining mass `wRest` (`w1 + w2 + wRest = W`) strictly preserves total mixture weight `(w1 + w2) + wRest = W` (`arXiv:2612.05485`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Remco Duits, Finn Sherry, Leanne Vis, Luis Zavala-Mandragon ([arXiv:2612.05485](https://arxiv.org/abs/2612.05485))
- **Contribution:** `contributions/2026-12-04_se2-gmm-sparse-lean` (#5203)
- **Verification:** Python `0/0/0` (`6e508a3034489e4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal GMM-Merge Probability-Mass Conservation proving merging two SE(2) Gaussian components of weights `w1`, `w2` into a single component `w1 + w2` alongside remaining mass `wRest` (`w1 + w2 + wRest = W`) strictly preserves total mixture weight `(w1 + w2) + wRest = W` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SE(2) Position-Orientation GMM Sparsification Component-Reduction & Mass Conservation) (`0/0/0`):** exact arithmetic audit (`6e508a3034489e4b`).
