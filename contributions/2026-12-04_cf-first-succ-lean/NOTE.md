# Counterfactual First-Success Injection for Text-to-Image Diffusion RL: Constructive Lean 4 Universal Non-Zero Learning-Signal Rescue proving replacing `1 <= kInj <= B` failed trajectories with counterfactual first-success trajectories strictly raises positive-reward count above zero while preserving batch size `kInj + (B - kInj) = B`

- **Original Paper:** Hayeon Jeong, Jong-Seok Lee, Cho-Jui Hsieh, [arXiv:2612.05897](https://arxiv.org/abs/2612.05897)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f3dfad0b8a0b772`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cf_first_succ.py`](src/verify_cf_first_succ.py), [`lean/CfFirstSucc.lean`](lean/CfFirstSucc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hayeon Jeong, Jong-Seok Lee, Cho-Jui Hsieh ([arXiv:2612.05897](https://arxiv.org/abs/2612.05897), *Counterfactual First-Success Injection for Text-to-Image Diffusion RL*) study Counterfactual First-Success Injection for Text-to-Image Diffusion RL.

## Our Verified Contribution

1. **Universal Non-Zero Learning-Signal Rescue proving replacing `1 <= kInj <= B` failed trajectories with counterfactual first-success trajectories strictly raises positive-reward count above zero while preserving batch size `kInj + (B - kInj) = B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Counterfactual First-Success Injection Diffusion-RL Zero-Reward Rescue) (Python `0/0/0`, `0f3dfad0b8a0b772`):** exact-Q/integer verification.
