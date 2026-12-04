# What Should an Embodied Policy Model Remember? Learning Policy-Sufficient Memory for Non-Markovian Robotic Control: Constructive Lean 4 Universal Policy-Sufficient Compression Bound proving discarding `kRed >= 1` policy-irrelevant history tokens (`kSuff + kRed = hFull`) strictly lowers control-loop memory `kSuff < hFull ∧ hFull - kSuff = kRed`

- **Original Paper:** Junyang Shu, Yongtao Wang, [arXiv:2612.05151](https://arxiv.org/abs/2612.05151)
- **Date (UTC):** 2026-12-04T19:00:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`542a2d2c9278ff88`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_policy_suff_mem.py`](src/verify_policy_suff_mem.py), [`lean/PolicySuffMem.lean`](lean/PolicySuffMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyang Shu, Yongtao Wang ([arXiv:2612.05151](https://arxiv.org/abs/2612.05151), *What Should an Embodied Policy Model Remember? Learning Policy-Sufficient Memory for Non-Markovian Robotic Control*) study What Should an Embodied Policy Model Remember? Learning Policy-Sufficient Memory for Non-Markovian Robotic Control.

## Our Verified Contribution

1. **Universal Policy-Sufficient Compression Bound proving discarding `kRed >= 1` policy-irrelevant history tokens (`kSuff + kRed = hFull`) strictly lowers control-loop memory `kSuff < hFull ∧ hFull - kSuff = kRed` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Policy-Sufficient Memory History-Compression Bound for Non-Markovian Robotics) (Python `0/0/0`, `542a2d2c9278ff88`):** exact-Q/integer verification.
