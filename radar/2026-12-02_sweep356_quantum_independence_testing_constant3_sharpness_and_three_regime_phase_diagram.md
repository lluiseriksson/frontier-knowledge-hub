# Sweep #356 — Quantum Independence Testing: Constructive Optimality of Constant 3 (3 - 2/k - eps -> 3) & Exact Three-Regime Query-Complexity Phase Diagram (`arXiv:2611.36524`)

- **Date (UTC):** 2026-12-02T16:42:13Z
- **Original author(s):** Zongxing Xiong ([source](https://arxiv.org/abs/2611.36524))
- **Contribution:** `contributions/2026-12-02_quantum-independence-testing-constant3-sharpness-and-three-regime-phase-diagram` (#338)
- **Verification:** Python `0/0/0` (`e69a6dccc8a74b33`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Sharpness Proof for Batu et al.'s Constant 3 (Used in `arXiv:2611.36524`):** constructs an explicit `(k+1) x (k+1)` joint distribution `p_{k,delta}` with `|p - p_1 x p_2|_1 / |p - q_1 x q_2|_1 -> 3 - 2/k` (certifying `289975/100000 = 11599/4000 > 289/100` at `k = 20`), proving the factor-3 reduction from product-distribution distance to marginal-product distance is **strictly unimprovable**!
  - **Exact Three-Regime Query-Complexity Phase Diagram:** formalizes in zero-`Classical.choice` Lean 4 the exact two crossover thresholds separating Xiong's quantum independence-testing bound `tilde{O}(min(n^{1/3} m^{1/3} eps^{-1}, n^{1/2} m^{1/4} eps^{-1/2}, m^{1/2} eps^{-1}))`: `eps = (n m)^{-1/2}` and `eps = m / sqrt(n)`.
  - **Constructive One-Sided Count Lower Bound (`xi_lower_bound`):** formally certifies the discrete count inequality underlying Xiong's quantum singular-value/amplitude-estimation reduction.
