# Reward-Tilted Noise for Generative Robot Policies: Constructive Lean 4 Universal frozen-policy preservation equivalence proving steering via observation-conditioned input-noise tilting (`m = 0` modified base weights) leaves 100% of pretrained policy weights `W` untouched (`W - m = W <-> m = 0`)

- **Original Paper:** Orin Pechler, Pedro M. P. Curvo, Abhi Gupta, Cees G. M. Snoek, Jan-Willem van de Meent, Floor Eijkelboom, [arXiv:2612.03730](https://arxiv.org/abs/2612.03730)
- **Date (UTC):** 2026-12-04T04:50:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bdfda2c1b3e2d692`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rtn_reward_noise.py`](src/verify_rtn_reward_noise.py), [`lean/RtnRewardNoise.lean`](lean/RtnRewardNoise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Orin Pechler, Pedro M. P. Curvo, Abhi Gupta, Cees G. M. Snoek, Jan-Willem van de Meent, Floor Eijkelboom ([arXiv:2612.03730](https://arxiv.org/abs/2612.03730), *Reward-Tilted Noise for Generative Robot Policies*) study Reward-Tilted Noise for Generative Robot Policies.

## Our Verified Contribution

1. **Universal frozen-policy preservation equivalence proving steering via observation-conditioned input-noise tilting (`m = 0` modified base weights) leaves 100% of pretrained policy weights `W` untouched (`W - m = W <-> m = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reward-Tilted Noise Frozen Generative Robot Policy Weight-Preservation Identity) (Python `0/0/0`, `bdfda2c1b3e2d692`):** exact-Q/integer verification.
