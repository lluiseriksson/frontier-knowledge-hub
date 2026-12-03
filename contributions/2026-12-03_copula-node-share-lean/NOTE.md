# Copula: Sound Sharing of Stochastic Nodes Across Runs of Agentic Systems: Constructive Lean 4 Universal Positive-Covariance Variance Duality (A/B Diff Drops, Replicate Mean Rises) & Marginal Invariance

- **Original Paper:** Bowen Sun, Haizhong Zheng, Beidi Chen, Chaowei Xiao, [arXiv:2612.00629](https://arxiv.org/abs/2612.00629)
- **Date (UTC):** 2026-12-03T17:03:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95601f6b2d4fd7fb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_copula_node_share.py`](src/verify_copula_node_share.py), [`lean/CopulaNodeShare.lean`](lean/CopulaNodeShare.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bowen Sun, Haizhong Zheng, Beidi Chen, Chaowei Xiao ([arXiv:2612.00629](https://arxiv.org/abs/2612.00629), *Copula: Sound Sharing of Stochastic Nodes Across Runs of Agentic Systems*) prove sharing stochastic samples preserves single-run marginals while lowering A/B difference variance and raising replicate-mean variance, cutting LLM/CPU cost 41%-66%.

## Our Verified Contribution

1. **Universal Positive-Covariance Variance Duality (A/B Diff Drops, Replicate Mean Rises) & Marginal Invariance (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Coupled-Sample Variance Duality Audit (Python `0/0/0`, `95601f6b2d4fd7fb`):** exact-Q/integer verification.
