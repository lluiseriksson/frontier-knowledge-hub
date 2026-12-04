# Sweep #3922 — Can Policy Structure Compensate for Simplified Training Environments in Autonomous Driving?: Constructive Lean 4 Universal simulator-throughput bound proving cheaper simplified-environment rollouts (`tSimp < tHigh`) strictly accelerate training across `1 <= E` driving episodes (`E * tSimp < E * tHigh`) (`arXiv:2612.02001`)

- **Date (UTC):** 2026-12-04T09:44:34Z
- **Original author(s):** Simon Idoko, Arun Kumar Singh ([arXiv:2612.02001](https://arxiv.org/abs/2612.02001))
- **Contribution:** `contributions/2026-12-04_ad-policy-struct-lean` (#3822)
- **Verification:** Python `0/0/0` (`d4d5be64f41dbaee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal simulator-throughput bound proving cheaper simplified-environment rollouts (`tSimp < tHigh`) strictly accelerate training across `1 <= E` driving episodes (`E * tSimp < E * tHigh`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Autonomous-Driving Simplified-Simulator Training-Throughput Dominance) (`0/0/0`):** exact arithmetic audit (`d4d5be64f41dbaee`).
