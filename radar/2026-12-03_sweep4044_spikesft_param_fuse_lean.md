# Sweep #4044 — Spike-SFT: Selective Parameter Enhancement and Fusion for Efficient Spiking Neural Networks: Constructive Lean 4 Universal SNN parameter-fusion dominance proving folding `1 <= pEnh` selectively enhanced weights back into the base spiking layer strictly reduces inference parameter count relative to unfused side-branches (`pBase < pBase + pEnh`) (`arXiv:2612.01617`)

- **Date (UTC):** 2026-12-04T09:45:02Z
- **Original author(s):** Xiubo Liang, Jinxing Han, Hongyi Duan, Zhenxing Li, Yuke Li, Haoqi Zhu ([arXiv:2612.01617](https://arxiv.org/abs/2612.01617))
- **Contribution:** `contributions/2026-12-04_spikesft-param-fuse-lean` (#3944)
- **Verification:** Python `0/0/0` (`2200cd6d2ce5498a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SNN parameter-fusion dominance proving folding `1 <= pEnh` selectively enhanced weights back into the base spiking layer strictly reduces inference parameter count relative to unfused side-branches (`pBase < pBase + pEnh`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Spike-SFT Parameter-Fusion Inference Overhead Elimination) (`0/0/0`):** exact arithmetic audit (`2200cd6d2ce5498a`).
