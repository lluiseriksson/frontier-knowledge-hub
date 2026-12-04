# Sweep #2807 — State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots: Constructive Lean 4 Universal linkage-transmission sim-to-real torque gap identity proving `j_real * tau - j_sim * tau = (j_real - j_sim) * tau`, vanishing identically whenever linkage Jacobian modeling matches (`j_real = j_sim`) (`arXiv:2612.03166`)

- **Date (UTC):** 2026-12-04T02:34:50Z
- **Original author(s):** Kenya Mori, Shoichi Matsuda, Taiki Ishigaki, Mehdi Benallegue, Marwan Hamze, Soh Yukizaki ([arXiv:2612.03166](https://arxiv.org/abs/2612.03166))
- **Contribution:** `contributions/2026-12-03_humanoid-link-torque-lean` (#2732)
- **Verification:** Python `0/0/0` (`4599f28c0a02136f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal linkage-transmission sim-to-real torque gap identity proving `j_real * tau - j_sim * tau = (j_real - j_sim) * tau`, vanishing identically whenever linkage Jacobian modeling matches (`j_real = j_sim`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Humanoid Leg-Linkage State-Dependent Joint-Torque Discrepancy Identity) (`0/0/0`):** exact arithmetic audit (`4599f28c0a02136f`).
