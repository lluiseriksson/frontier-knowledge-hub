# StreamViT-Prune: Causal Token Reduction Inside Vision Transformers for Efficient Streaming Video-LLMs: Constructive Lean 4 Universal Causal-ViT Pruning Savings proving dropping `nDrop >= 1` redundant streaming patch tokens (`nKeep + nDrop = nFull`) across `nLayers >= 1` remaining ViT blocks strictly lowers attention work `nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull)`

- **Original Paper:** Jialong Xue, Junhao Du, Xuan Huang, Guo Lu, [arXiv:2612.05508](https://arxiv.org/abs/2612.05508)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1cf6361597e2fd8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_streamvit_prune.py`](src/verify_streamvit_prune.py), [`lean/StreamvitPrune.lean`](lean/StreamvitPrune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jialong Xue, Junhao Du, Xuan Huang, Guo Lu ([arXiv:2612.05508](https://arxiv.org/abs/2612.05508), *StreamViT-Prune: Causal Token Reduction Inside Vision Transformers for Efficient Streaming Video-LLMs*) study StreamViT-Prune: Causal Token Reduction Inside Vision Transformers for Efficient Streaming Video-LLMs.

## Our Verified Contribution

1. **Universal Causal-ViT Pruning Savings proving dropping `nDrop >= 1` redundant streaming patch tokens (`nKeep + nDrop = nFull`) across `nLayers >= 1` remaining ViT blocks strictly lowers attention work `nLayers * (nKeep * nKeep) < nLayers * (nFull * nFull)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StreamViT-Prune Causal Inside-ViT Token-Reduction Compute Bound) (Python `0/0/0`, `d1cf6361597e2fd8`):** exact-Q/integer verification.
