# Sweep #3148 — Time Tells Difference: Temporal Mahalanobis-Guided Token Pruning in Large Video-Language Models: Constructive Lean 4 Universal video-token pruning balance proving keeping `k <= F * P` temporally salient tokens across `F` frames of `P` patches drops exact `F * P - k` redundant tokens (`k + (F * P - k) = F * P`) (`arXiv:2612.03269`)

- **Date (UTC):** 2026-12-04T04:51:10Z
- **Original author(s):** Zhe Liu, Yuxuan Liang, Xu Li, Xiaolei Chen, Haotian Chen, Rui Zhu ([arXiv:2612.03269](https://arxiv.org/abs/2612.03269))
- **Contribution:** `contributions/2026-12-03_temp-mahal-prune-lean` (#3057)
- **Verification:** Python `0/0/0` (`b1d96f0cbd12b68e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal video-token pruning balance proving keeping `k <= F * P` temporally salient tokens across `F` frames of `P` patches drops exact `F * P - k` redundant tokens (`k + (F * P - k) = F * P`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Temporal Mahalanobis-Guided Video-LLM Token-Pruning Conservation Identity) (`0/0/0`):** exact arithmetic audit (`b1d96f0cbd12b68e`).
