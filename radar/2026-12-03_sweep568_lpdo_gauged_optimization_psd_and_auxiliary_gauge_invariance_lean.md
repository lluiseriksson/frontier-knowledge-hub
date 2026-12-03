# Sweep #568 — Gauged Optimization of Locally Purified Density Operators (GOLDEN): Constructive Lean 4 Universal LPDO PSD Guarantee & Exact Auxiliary Givens Gauge Invariance (`arXiv:2612.01220`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Yilun Yang, Runze Chi, Hao-En Li & Lin Lin ([arXiv:2612.01220](https://arxiv.org/abs/2612.01220))
- **Contribution:** `contributions/2026-12-03_lpdo-gauged-optimization-psd-and-auxiliary-gauge-invariance-lean` (#552)
- **Verification:** Python `0/0/0` (`9a0ec7e97633db7b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal LPDO PSD Guarantee & Auxiliary Givens Gauge Invariance (Lean 4 `2/2`, `0 Classical.choice`):** proves `⟨v, X X^T v⟩ = ‖X^T v‖^2 >= 0` for all `(N, K)` and `(X Q)(X Q)^T = (p^2+q^2)(X X^T)`.
  - **224-Check LPDO PSD & Auxiliary Gauge Audit (`0/0/0`):** verifies 108 PSD checks, 80 Givens gauges, and 36 `3×3` Cayley gauges.
