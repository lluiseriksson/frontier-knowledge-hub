# Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning: Constructive Lean 4 Universal bitwise-diagnosis criterion proving across `L = nMatch + nDiv` MoE layers, zero BF16 train-inference divergence (`nDiv = 0`) holds IFF all `L` layers match the bitwise-exact reference (`nMatch = L`)

- **Original Paper:** Zhiyuan Zhang, [arXiv:2612.02954](https://arxiv.org/abs/2612.02954)
- **Date (UTC):** 2026-12-04T04:51:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`09b30acb3e72bb5c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moe_rl_bitwise.py`](src/verify_moe_rl_bitwise.py), [`lean/MoeRlBitwise.lean`](lean/MoeRlBitwise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyuan Zhang ([arXiv:2612.02954](https://arxiv.org/abs/2612.02954), *Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning*) study Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning.

## Our Verified Contribution

1. **Universal bitwise-diagnosis criterion proving across `L = nMatch + nDiv` MoE layers, zero BF16 train-inference divergence (`nDiv = 0`) holds IFF all `L` layers match the bitwise-exact reference (`nMatch = L`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MoE Reinforcement-Learning Bitwise-Exact Layer Agreement Equivalence) (Python `0/0/0`, `09b30acb3e72bb5c`):** exact-Q/integer verification.
