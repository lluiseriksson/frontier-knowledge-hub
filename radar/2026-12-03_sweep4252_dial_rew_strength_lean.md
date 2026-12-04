# Sweep #4252 — DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength: Constructive Lean 4 Universal alignment-knob monotonicity proving dialing up reward strength (`l1 < l2`) on any positive alignment reward (`1 <= r`) strictly increases the composite guided objective (`b + l1 * r < b + l2 * r`) (`arXiv:2612.01075`)

- **Date (UTC):** 2026-12-04T12:05:18Z
- **Original author(s):** Masato Ishii, Akio Hayakawa, Takashi Shibuya, Yuki Mitsufuji ([arXiv:2612.01075](https://arxiv.org/abs/2612.01075))
- **Contribution:** `contributions/2026-12-04_dial-rew-strength-lean` (#4149)
- **Verification:** Python `0/0/0` (`bc4134bb6fdbf06a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal alignment-knob monotonicity proving dialing up reward strength (`l1 < l2`) on any positive alignment reward (`1 <= r`) strictly increases the composite guided objective (`b + l1 * r < b + l2 * r`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DIAL Inference-Time Adjustable Alignment-Strength Monotonicity) (`0/0/0`):** exact arithmetic audit (`bc4134bb6fdbf06a`).
