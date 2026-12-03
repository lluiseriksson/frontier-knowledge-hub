# Commitment depth and the lifetime of nearly irreversible decisions in stochastic reaction networks: Constructive Lean 4 Universal Commitment-Depth Exit-Time Strict Hierarchy (M^k < M^(k+1)) & Zero-Axiom Path Lower Bound

- **Original Paper:** Sibo Peng, Chen Deng, Yuntao Zou, [arXiv:2612.00935](https://arxiv.org/abs/2612.00935)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d89f42ba6ca5ec5`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_commit_depth_lifetime.py`](src/verify_commit_depth_lifetime.py), [`lean/CommitDepthLifetime.lean`](lean/CommitDepthLifetime.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sibo Peng, Chen Deng, Yuntao Zou ([arXiv:2612.00935](https://arxiv.org/abs/2612.00935), *Commitment depth and the lifetime of nearly irreversible decisions in stochastic reaction networks*) extend the eps^{-k} commitment-depth mean exit-time law to infinite state spaces of gene-regulatory networks and separate polynomial from exponential lifetimes.

## Our Verified Contribution

1. **Universal Commitment-Depth Exit-Time Strict Hierarchy (M^k < M^(k+1)) & Zero-Axiom Path Lower Bound (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Commitment-Depth Lifetime Scale Audit (Python `0/0/0`, `2d89f42ba6ca5ec5`):** exact-Q/integer verification.
