# Sweep #2629 — Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning: Constructive Lean 4 Universal concurrency-capacity monotonicity proving shorter response length (`0 < lSlm <= lCot`) supports `>=` concurrent requests under any fixed token budget `b` (`b / lCot <= b / lSlm`) (`arXiv:2612.04106`)

- **Date (UTC):** 2026-12-04T02:34:22Z
- **Original author(s):** Fuyuan Zhang, Xiaodong Zhong, Huabi Liang, Ping Lu, Guirong Xu, Hengyuan Cao ([arXiv:2612.04106](https://arxiv.org/abs/2612.04106))
- **Contribution:** `contributions/2026-12-03_slm-jobmatch-tput-lean` (#2554)
- **Verification:** Python `0/0/0` (`b08ab541c4b7b889`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal concurrency-capacity monotonicity proving shorter response length (`0 < lSlm <= lCot`) supports `>=` concurrent requests under any fixed token budget `b` (`b / lCot <= b / lSlm`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Industrial Job-Person Matching Short-Output SLM Concurrency Throughput Dominance) (`0/0/0`):** exact arithmetic audit (`b08ab541c4b7b889`).
