# Sweep #2853 — CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning: Constructive Lean 4 Universal off-policy chain-reuse gain proving replaying `R` denoising chains `k >= 1` times yields `R * k - R = R * (k - 1)` extra policy updates without additional environment rollouts (`arXiv:2612.02746`)

- **Date (UTC):** 2026-12-04T02:34:59Z
- **Original author(s):** Kuanyen Liu, Ren-jyun Huang, Chong-Yan Chen, Ning-Han Liu ([arXiv:2612.02746](https://arxiv.org/abs/2612.02746))
- **Contribution:** `contributions/2026-12-03_chord-offpol-reuse-lean` (#2778)
- **Verification:** Python `0/0/0` (`200237e987b071d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal off-policy chain-reuse gain proving replaying `R` denoising chains `k >= 1` times yields `R * k - R = R * (k - 1)` extra policy updates without additional environment rollouts (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CHORD Rollout-Free Denoising-Chain Off-Policy Replay Update Multiplier) (`0/0/0`):** exact arithmetic audit (`200237e987b071d6`).
