# Instability of Meta-Learning Intrinsic Rewards for Policy Gradient Reinforcement Learning: Constructive Lean 4 Universal intrinsic-domination bound proving whenever runaway meta-learned intrinsic reward exceeds true extrinsic task reward (`rExt < rInt`), extrinsic reward accounts for strictly less than half of shaped total (`2 * rExt < rExt + rInt`)

- **Original Paper:** Dilith Jayakody, Domenic Rosati, Janarthanan Rajendran, [arXiv:2612.00694](https://arxiv.org/abs/2612.00694)
- **Date (UTC):** 2026-12-04T12:05:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8f032600060858c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meta_intr_rew_bnd.py`](src/verify_meta_intr_rew_bnd.py), [`lean/MetaIntrRewBnd.lean`](lean/MetaIntrRewBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dilith Jayakody, Domenic Rosati, Janarthanan Rajendran ([arXiv:2612.00694](https://arxiv.org/abs/2612.00694), *Instability of Meta-Learning Intrinsic Rewards for Policy Gradient Reinforcement Learning*) study Instability of Meta-Learning Intrinsic Rewards for Policy Gradient Reinforcement Learning.

## Our Verified Contribution

1. **Universal intrinsic-domination bound proving whenever runaway meta-learned intrinsic reward exceeds true extrinsic task reward (`rExt < rInt`), extrinsic reward accounts for strictly less than half of shaped total (`2 * rExt < rExt + rInt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Meta-Learned Intrinsic-Reward Dominance Over Extrinsic Signal) (Python `0/0/0`, `d8f032600060858c`):** exact-Q/integer verification.
