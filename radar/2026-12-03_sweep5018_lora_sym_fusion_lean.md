# Sweep #5018 — Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion: Constructive Lean 4 Universal Rank-1 Gauge-Symmetry Identity proving that over `Int`, inserting any sign gauge `s` (`s * s = 1`) into a low-rank LoRA product leaves the fused weight update invariant `(b * s) * (s * a) = b * a` (`arXiv:2612.05001`)

- **Date (UTC):** 2026-12-04T18:59:56Z
- **Original author(s):** Zaiyi Zheng, Binchi Zhang, Liang Wu, Jundong Li ([arXiv:2612.05001](https://arxiv.org/abs/2612.05001))
- **Contribution:** `contributions/2026-12-04_lora-sym-fusion-lean` (#4872)
- **Verification:** Python `0/0/0` (`638db3dead284ed3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rank-1 Gauge-Symmetry Identity proving that over `Int`, inserting any sign gauge `s` (`s * s = 1`) into a low-rank LoRA product leaves the fused weight update invariant `(b * s) * (s * a) = b * a` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LoRA Low-Rank Factorization Multiplicative Gauge-Symmetry Invariance) (`0/0/0`):** exact arithmetic audit (`638db3dead284ed3`).
