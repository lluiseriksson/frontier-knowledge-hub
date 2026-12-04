# Sweep #5268 — Perdura: The Model Decides, the Runtime Keeps State: Constructive Lean 4 Universal Runtime-State Offloading Bound proving keeping `tState >= 1` persistent state tokens inside the deterministic runtime (`tDec + tState = tFull`) strictly cuts per-turn LLM context across `k >= 1` agent turns: `k * tDec < k * tFull` (`arXiv:2612.05288`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Haoyu Wang, Zhen Wang, Zhiyu Yang, Hanqing Wang, Kaichen Huang, Shuo Wang, Bo An ([arXiv:2612.05288](https://arxiv.org/abs/2612.05288))
- **Contribution:** `contributions/2026-12-04_perdura-rt-state-lean` (#5104)
- **Verification:** Python `0/0/0` (`b269e1321cb58293`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Runtime-State Offloading Bound proving keeping `tState >= 1` persistent state tokens inside the deterministic runtime (`tDec + tState = tFull`) strictly cuts per-turn LLM context across `k >= 1` agent turns: `k * tDec < k * tFull` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Perdura Runtime-Managed State Offloading Prompt-Token Savings Bound) (`0/0/0`):** exact arithmetic audit (`b269e1321cb58293`).
