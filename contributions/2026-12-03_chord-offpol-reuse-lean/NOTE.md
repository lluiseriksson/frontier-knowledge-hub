# CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning: Constructive Lean 4 Universal off-policy chain-reuse gain proving replaying `R` denoising chains `k >= 1` times yields `R * k - R = R * (k - 1)` extra policy updates without additional environment rollouts

- **Original Paper:** Kuanyen Liu, Ren-jyun Huang, Chong-Yan Chen, Ning-Han Liu, [arXiv:2612.02746](https://arxiv.org/abs/2612.02746)
- **Date (UTC):** 2026-12-04T02:34:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`200237e987b071d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chord_offpol_reuse.py`](src/verify_chord_offpol_reuse.py), [`lean/ChordOffpolReuse.lean`](lean/ChordOffpolReuse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kuanyen Liu, Ren-jyun Huang, Chong-Yan Chen, Ning-Han Liu ([arXiv:2612.02746](https://arxiv.org/abs/2612.02746), *CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning*) study CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning.

## Our Verified Contribution

1. **Universal off-policy chain-reuse gain proving replaying `R` denoising chains `k >= 1` times yields `R * k - R = R * (k - 1)` extra policy updates without additional environment rollouts (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CHORD Rollout-Free Denoising-Chain Off-Policy Replay Update Multiplier) (Python `0/0/0`, `200237e987b071d6`):** exact-Q/integer verification.
