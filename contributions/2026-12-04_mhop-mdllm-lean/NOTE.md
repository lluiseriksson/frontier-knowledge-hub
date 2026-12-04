# Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs: Constructive Lean 4 Universal Graph-Sampled Attention Reduction proving sampling `deg < n` multi-hop neighbors per token (`1 <= n`) strictly reduces masked-diffusion attention edges `n * deg < n * n` with exact pruned edges `n * (n - deg)`

- **Original Paper:** Harel Mendelman, Shaked Brody, Roi Ronen, Tsachi Blau, Niv Nayman, Shai Mazor, Ronen Talmon, Shahar Tsiper, Alona Golts, [arXiv:2612.06029](https://arxiv.org/abs/2612.06029)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0dbb03c4ce207fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mhop_mdllm.py`](src/verify_mhop_mdllm.py), [`lean/MhopMdllm.lean`](lean/MhopMdllm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harel Mendelman, Shaked Brody, Roi Ronen, Tsachi Blau, Niv Nayman, Shai Mazor, Ronen Talmon, Shahar Tsiper, Alona Golts ([arXiv:2612.06029](https://arxiv.org/abs/2612.06029), *Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs*) study Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs.

## Our Verified Contribution

1. **Universal Graph-Sampled Attention Reduction proving sampling `deg < n` multi-hop neighbors per token (`1 <= n`) strictly reduces masked-diffusion attention edges `n * deg < n * n` with exact pruned edges `n * (n - deg)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Hop Attention Graph Sampling Sparse-Edge Compute Savings) (Python `0/0/0`, `b0dbb03c4ce207fb`):** exact-Q/integer verification.
