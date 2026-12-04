# Sweep #5138 — SLED-LoRA: Streaming LoRA Expert Discovery for Metadata-Free Continual Adaptation of Large Language Models: Constructive Lean 4 Universal Adapter-Reuse Savings proving reusing existing LoRA experts on `nReuse >= 1` tasks while spawning `nSpawn` new experts (`nReuse + nSpawn = nTasks`) strictly keeps adapter bank smaller than one-per-task growth `nSpawn < nTasks` (`arXiv:2612.05200`)

- **Date (UTC):** 2026-12-04T19:00:32Z
- **Original author(s):** Shuquan Man, Kai Tong, Xiang Tan, Kaixuan Chen, Huiping Zhuang ([arXiv:2612.05200](https://arxiv.org/abs/2612.05200))
- **Contribution:** `contributions/2026-12-04_sled-lora-stream-lean` (#4992)
- **Verification:** Python `0/0/0` (`98144329d62e5ab9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Adapter-Reuse Savings proving reusing existing LoRA experts on `nReuse >= 1` tasks while spawning `nSpawn` new experts (`nReuse + nSpawn = nTasks`) strictly keeps adapter bank smaller than one-per-task growth `nSpawn < nTasks` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SLED-LoRA Streaming Expert-Discovery Reuse-vs-Spawn Adapter-Count Bound) (`0/0/0`):** exact arithmetic audit (`98144329d62e5ab9`).
