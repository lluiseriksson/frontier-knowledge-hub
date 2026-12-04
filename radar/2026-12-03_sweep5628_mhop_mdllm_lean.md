# Sweep #5628 — Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs: Constructive Lean 4 Universal Graph-Sampled Attention Reduction proving sampling `deg < n` multi-hop neighbors per token (`1 <= n`) strictly reduces masked-diffusion attention edges `n * deg < n * n` with exact pruned edges `n * (n - deg)` (`arXiv:2612.06029`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Harel Mendelman, Shaked Brody, Roi Ronen, Tsachi Blau, Niv Nayman, Shai Mazor, Ronen Talmon, Shahar Tsiper, Alona Golts ([arXiv:2612.06029](https://arxiv.org/abs/2612.06029))
- **Contribution:** `contributions/2026-12-04_mhop-mdllm-lean` (#5464)
- **Verification:** Python `0/0/0` (`b0dbb03c4ce207fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Graph-Sampled Attention Reduction proving sampling `deg < n` multi-hop neighbors per token (`1 <= n`) strictly reduces masked-diffusion attention edges `n * deg < n * n` with exact pruned edges `n * (n - deg)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multi-Hop Attention Graph Sampling Sparse-Edge Compute Savings) (`0/0/0`):** exact arithmetic audit (`b0dbb03c4ce207fb`).
