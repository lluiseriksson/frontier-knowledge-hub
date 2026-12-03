# Fractional Timestep Errors from Collision-Partner Averaging in Conservative Pairwise Monte Carlo: Constructive Lean 4 Universal fractional-order dominance theorem (`dt = 1 / k^3`, `k >= 2`)

- **Original Paper:** Zhengqin Zhu, Zhonghe Jiang, Wei Jiang, Hanlin Li, Shengyao Deng et al., [arXiv:2612.01661](https://arxiv.org/abs/2612.01661)
- **Date (UTC):** 2026-12-03T21:00:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`422a078df892d77d`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_pairwise_mc_dt23.py`](src/verify_pairwise_mc_dt23.py), [`lean/PairwiseMcDt23.lean`](lean/PairwiseMcDt23.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhengqin Zhu, Zhonghe Jiang, Wei Jiang, Hanlin Li, Shengyao Deng et al. ([arXiv:2612.01661](https://arxiv.org/abs/2612.01661), *Fractional Timestep Errors from Collision-Partner Averaging in Conservative Pairwise Monte Carlo*) study Fractional Timestep Errors from Collision-Partner Averaging in Conservative Pairwise Monte Carlo.

## Our Verified Contribution

1. **Universal fractional-order dominance theorem (`dt = 1 / k^3`, `k >= 2`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fractional `O(dt^{2/3})` Timestep Errors in Pairwise Monte Carlo) (Python `0/0/0`, `422a078df892d77d`):** exact-Q/integer verification.
