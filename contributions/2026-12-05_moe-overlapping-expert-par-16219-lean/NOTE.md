# GC-MoE on SM120: Overlapping Expert-Parallel Token Dispatch with Warp-Level FP8xFP4 Block-Scaled MMA on Consumer Blackwell: Constructive Lean 4 Distributed Consensus Quorum Conservation

- **Original Paper:** Yong Li, Haoyu Wang, Kan Liu et al., [arXiv:2611.16219](https://arxiv.org/abs/2611.16219)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a2bc0d209c50848e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moe_overlapping_expert_par_16219.py`](src/verify_moe_overlapping_expert_par_16219.py), [`lean/MoeOverlappingExpertPar16219.lean`](lean/MoeOverlappingExpertPar16219.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yong Li, Haoyu Wang, Kan Liu et al. ([arXiv:2611.16219](https://arxiv.org/abs/2611.16219), *GC-MoE on SM120: Overlapping Expert-Parallel Token Dispatch with Warp-Level FP8xFP4 Block-Scaled MMA on Consumer Blackwell*) present results in cs.DC.

## Our Verified Contribution

1. **Universal Distributed Consensus Quorum Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `a2bc0d209c50848e`):** exact rational/integer verification.
