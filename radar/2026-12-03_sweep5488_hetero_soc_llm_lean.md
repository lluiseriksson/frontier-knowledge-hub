# Sweep #5488 — Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls: Constructive Lean 4 Universal 3-Engine Parallel Speedup Envelope proving concurrent CPU/GPU/NPU execution (`1 <= tC, tG, tN`) satisfies strict makespan reduction `max tC (max tG tN) < tC + tG + tN` and Graham bound `tC + tG + tN <= 3 * max tC (max tG tN)` (`arXiv:2612.05714`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Hanzhang Ma, Qianjun Zheng, Bohua Zou, Debayan Roy, Sudeep Kanav, Binqi Sun, Lin Wang, Yutao Liu ([arXiv:2612.05714](https://arxiv.org/abs/2612.05714))
- **Contribution:** `contributions/2026-12-04_hetero-soc-llm-lean` (#5324)
- **Verification:** Python `0/0/0` (`0f5f94b41ba42283`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3-Engine Parallel Speedup Envelope proving concurrent CPU/GPU/NPU execution (`1 <= tC, tG, tN`) satisfies strict makespan reduction `max tC (max tG tN) < tC + tG + tN` and Graham bound `tC + tG + tN <= 3 * max tC (max tG tN)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Heterogeneous Edge-SoC Parallel Operator Makespan Envelope) (`0/0/0`):** exact arithmetic audit (`0f5f94b41ba42283`).
