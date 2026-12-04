# Hyperparameter Transfer For Reinforcement Learning Post-Training: Constructive Lean 4 Universal proxy-sweep savings proving tuning `1 <= K` RL hyperparameter trials on a smaller proxy model (`cSmall < cLarge`) strictly cuts search compute (`K * cSmall < K * cLarge`)

- **Original Paper:** Yihe Dong, Gage DeZoort, Mufan Li, [arXiv:2612.02728](https://arxiv.org/abs/2612.02728)
- **Date (UTC):** 2026-12-04T04:51:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b24a1358e08e5b61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rl_hp_xfer.py`](src/verify_rl_hp_xfer.py), [`lean/RlHpXfer.lean`](lean/RlHpXfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yihe Dong, Gage DeZoort, Mufan Li ([arXiv:2612.02728](https://arxiv.org/abs/2612.02728), *Hyperparameter Transfer For Reinforcement Learning Post-Training*) study Hyperparameter Transfer For Reinforcement Learning Post-Training.

## Our Verified Contribution

1. **Universal proxy-sweep savings proving tuning `1 <= K` RL hyperparameter trials on a smaller proxy model (`cSmall < cLarge`) strictly cuts search compute (`K * cSmall < K * cLarge`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RL Post-Training Small-Proxy Hyperparameter-Transfer Sweep Cost Dominance) (Python `0/0/0`, `b24a1358e08e5b61`):** exact-Q/integer verification.
