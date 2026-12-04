# Sweep #5380 — StreamViT-Prune: Causal Token Reduction Inside Vision Transformers for Efficient Streaming Video-LLMs: Constructive Lean 4 Universal Causal-ViT Pruning Savings proving dropping `nDrop >= 1` redundant streaming patch tokens (`nKeep + nDrop = nFull`) across `nLayers >= 1` remaining ViT blocks strictly lowers attention work `nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull)` (`arXiv:2612.05508`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jialong Xue, Junhao Du, Xuan Huang, Guo Lu ([arXiv:2612.05508](https://arxiv.org/abs/2612.05508))
- **Contribution:** `contributions/2026-12-04_streamvit-prune-lean` (#5216)
- **Verification:** Python `0/0/0` (`d1cf6361597e2fd8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Causal-ViT Pruning Savings proving dropping `nDrop >= 1` redundant streaming patch tokens (`nKeep + nDrop = nFull`) across `nLayers >= 1` remaining ViT blocks strictly lowers attention work `nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (StreamViT-Prune Causal Inside-ViT Token-Reduction Compute Bound) (`0/0/0`):** exact arithmetic audit (`d1cf6361597e2fd8`).
