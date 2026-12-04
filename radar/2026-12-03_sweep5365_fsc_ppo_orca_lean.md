# Sweep #5365 — FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation: Constructive Lean 4 Universal Reciprocal-ORCA Clearance Bound proving that if agent A applies signed normal velocity shift `dA >= halfU` and agent B applies opposing shift `dB >= halfU` with `2 * halfU >= uReq`, their joint relative separation strictly clears the collision cone `uReq <= dA + dB` (`arXiv:2612.05478`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jialin Ying, Guohua Wu, Yihuan Liao ([arXiv:2612.05478](https://arxiv.org/abs/2612.05478))
- **Contribution:** `contributions/2026-12-04_fsc-ppo-orca-lean` (#5201)
- **Verification:** Python `0/0/0` (`dab8dbe9f4ff3ca4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Reciprocal-ORCA Clearance Bound proving that if agent A applies signed normal velocity shift `dA >= halfU` and agent B applies opposing shift `dB >= halfU` with `2 * halfU >= uReq`, their joint relative separation strictly clears the collision cone `uReq <= dA + dB` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (FSC-PPO ORCA Reciprocal Velocity-Correction Safety-Clearance Guarantee) (`0/0/0`):** exact arithmetic audit (`dab8dbe9f4ff3ca4`).
