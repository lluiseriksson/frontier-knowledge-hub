# Sweep #3894 — SpeedWAM: Motion-Aware Adaptive Speed Control for Robot Manipulation: Constructive Lean 4 Universal adaptive-execution speedup proving shorter per-task adaptive cycle time (`tAdapt < tFixed`) strictly lowers cumulative execution duration across `1 <= K` manipulation episodes (`K * tAdapt < K * tFixed`) (`arXiv:2612.02078`)

- **Date (UTC):** 2026-12-04T09:44:28Z
- **Original author(s):** Zihan Guan, Chaojun Ni, Zhekai Wang, Xinyu Zhou, Xiaofeng Wang, Zhenliang He ([arXiv:2612.02078](https://arxiv.org/abs/2612.02078))
- **Contribution:** `contributions/2026-12-04_speedwam-adapt-lean` (#3794)
- **Verification:** Python `0/0/0` (`ead6b6d383c10c2d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal adaptive-execution speedup proving shorter per-task adaptive cycle time (`tAdapt < tFixed`) strictly lowers cumulative execution duration across `1 <= K` manipulation episodes (`K * tAdapt < K * tFixed`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SpeedWAM Adaptive Motion-Speed Manipulation Cycle-Time Dominance) (`0/0/0`):** exact arithmetic audit (`ead6b6d383c10c2d`).
